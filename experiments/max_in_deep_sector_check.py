#!/usr/bin/env python3
"""
max_in_deep_sector_check.py -- CHARGE 2: the MAX-IN-DEEP-SECTOR conjecture.

norm_per_rung_and_orbit_slices.md sec 3 (checkable in existing fibre tables):

  Conjecture:  Lambda_max(z) = max_z #{M : |M|=m, E_w(M)=z}  is attained on the
  zero/short sectors at every measured cell.

If it holds everywhere, (R*) reduces to the z=0 sector, where the recursion is
one-sided (members are their own accidents, f_M in {0,1}, ||f_M||^2 = m) and the
threshold improves to (1/(2 gamma))(1 + log2 2m) with no pair argument, plus free
n-quantisation from rotation.  If it fails at any cell, that cell is a first-class
finding.

Method: build the FULL dense fibre table G(z) (all C(n,m) members, not just
block-free) via block-aligned meet-in-the-middle + bincount; find argmax_z G(z)
and classify its mu_n-dilation sector (zero / short / bulk); tabulate against the
z=0 value (the condensate Lambda_0 + z=0 gas) and the per-sector maxima.

Self-contained. Usage: python3 experiments/max_in_deep_sector_check.py
"""
import itertools, math, json
from math import comb, log2, gcd

import numpy as np
from sympy import isprime

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")


def smallest_primes_1_mod_n(n, count):
    out, k = [], 1
    while len(out) < count:
        p = k * n + 1
        if isprime(p):
            out.append(p)
        k += 1
    return out


def subgroup_gen(p, n):
    e = (p - 1) // n
    x = 2
    while True:
        h = pow(x, e, p)
        if pow(h, n // 2, p) != 1:
            return h
        x += 1


def mu_list(p, n):
    h = subgroup_gen(p, n)
    S, x = [1], h
    while x != 1:
        S.append(x); x = x * h % p
    assert len(S) == n
    return S


def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def power_table(p, n, w, S):
    return np.array([[pow(int(x), j, p) for x in S] for j in range(1, w + 1)],
                    dtype=np.int64)


def sector_of(zflat, p, w, n):
    """Decode flat index -> z tuple -> mu_n dilation sector."""
    z = []
    x = zflat
    for _ in range(w):
        z.append(x % p); x //= p
    z = z[::-1]                       # z[0]=z_1 ... z[w-1]=z_w
    g = 0
    for j, zj in enumerate(z, start=1):
        if zj != 0:
            g = gcd(g, j)
    if g == 0:
        return "zero"
    return "short" if gcd(n, g) > 1 else "bulk"


def full_fibre_table(n, p, w, m):
    """Dense G(z) of size p^w over ALL m-subsets, via block-aligned MITM.
    Blocks = residue classes mod B; halves aligned so blocks sit in one half
    (lets us also report the z=0 condensate cleanly)."""
    S = mu_list(p, n)
    d0 = d0_of(w)
    B = n // d0
    pw = power_table(p, n, w, S)
    half0 = [e for e in range(n) if (e % B) < B // 2]
    half1 = [e for e in range(n) if (e % B) >= B // 2]
    cells = p ** w

    def side_keys(half, j):
        if j == 0:
            return np.zeros(1, dtype=np.int64)
        idx = np.array(list(itertools.combinations(half, j)), dtype=np.int64)
        key = np.zeros(len(idx), dtype=np.int64)
        for jj in range(w):
            key = key * p + pw[jj][idx].sum(axis=1) % p
        return key

    G = np.zeros(cells, dtype=np.int64)
    hn0, hn1 = len(half0), len(half1)
    for j in range(0, m + 1):
        if j > hn0 or m - j > hn1:
            continue
        KA = side_keys(half0, j)
        KB = side_keys(half1, m - j)
        if len(KA) == 0 or len(KB) == 0:
            continue
        # combine: z = (zA + zB) mod p componentwise. Do per-component add.
        # decode KA, KB into component arrays once.
        def comps(K):
            cs = []
            x = K.copy()
            for _ in range(w):
                cs.append(x % p); x //= p
            return cs[::-1]     # cs[0]=z_1
        cA = comps(KA); cB = comps(KB)
        chunk = max(1, 4_000_000 // max(1, len(KB)))
        for lo in range(0, len(KA), chunk):
            hi = min(len(KA), lo + chunk)
            idx = None
            for jj in range(w):
                s = (cA[jj][lo:hi][:, None] + cB[jj][None, :]) % p
                idx = s if idx is None else idx * p + s
            np.add.at(G, idx.ravel(), 1)
    assert int(G.sum()) == comb(n, m), (int(G.sum()), comb(n, m))
    return G, B, d0


def analyse(n, p, w, m):
    G, B, d0 = full_fibre_table(n, p, w, m)
    cells = p ** w
    # sector labels for all cells is expensive; instead find candidates.
    argmax = int(G.argmax())
    lam_max = int(G[argmax])
    sec_argmax = sector_of(argmax, p, w, n)
    g0 = int(G[0])
    lam0 = comb(B, m // d0) if m % d0 == 0 else 0
    # per-sector maxima: short cells = only even-index coords nonzero.
    # Build masks cheaply for small w by enumerating short indices.
    # zero:
    max_zero = g0
    # short: z with all ODD-index coords = 0 (nonzero only at even j)
    even_idx = [j for j in range(1, w + 1) if j % 2 == 0]
    odd_idx = [j for j in range(1, w + 1) if j % 2 == 1]
    # enumerate short flat indices: set odd coords 0, even coords range 0..p-1,
    # exclude all-zero.
    max_short = 0
    argmax_short = None
    if even_idx:
        # coord position weight: z_j has weight p^{w-j}
        def flat_from_z(zvec):
            f = 0
            for j in range(1, w + 1):
                f = f * p + zvec[j - 1]
            return f
        for combo in itertools.product(range(p), repeat=len(even_idx)):
            if all(c == 0 for c in combo):
                continue
            zvec = [0] * w
            for pos, j in enumerate(even_idx):
                zvec[j - 1] = combo[pos]
            f = flat_from_z(zvec)
            v = int(G[f])
            if v > max_short:
                max_short = v; argmax_short = tuple(zvec)
    # bulk max = global max excluding zero+short cells
    # (compute by masking: but building full sector mask is O(cells). For the
    # sizes here cells <= ~1.7e7, acceptable.)
    Gv = G.copy()
    Gv[0] = -1
    if even_idx:
        # zero out short cells
        for combo in itertools.product(range(p), repeat=len(even_idx)):
            if all(c == 0 for c in combo):
                continue
            zvec = [0] * w
            for pos, j in enumerate(even_idx):
                zvec[j - 1] = combo[pos]
            f = 0
            for j in range(1, w + 1):
                f = f * p + zvec[j - 1]
            Gv[f] = -1
    bulk_argmax = int(Gv.argmax())
    max_bulk = int(Gv[bulk_argmax])
    conj_holds = sec_argmax in ("zero", "short")
    return {"n": n, "p": p, "w": w, "m": m, "B": B, "d0": d0,
            "Lambda_max": lam_max, "argmax_sector": sec_argmax,
            "G0_zero": g0, "lambda0": lam0,
            "max_zero": max_zero, "max_short": max_short, "max_bulk": max_bulk,
            "conj_holds": conj_holds}


def main():
    cells = []
    # n=16 full bands, exhaustive, gas alive at p_min=17
    b16 = smallest_primes_1_mod_n(16, 8)
    for m in (4, 6, 8):
        for p in b16:
            cells.append((16, p, 3, m))
    # n=32 w=3, gas-alive primes
    for m in (6, 8):
        for p in (97, 193, 257, 577):
            cells.append((32, p, 3, m))
    # n=32 w=3 m=16 via MITM, p where gas alive
    for p in (97, 193):
        cells.append((32, p, 3, 16))
    # n=32 w=5 m=8 (deeper window)
    for p in (97, 193, 257):
        cells.append((32, p, 5, 8))

    results = []
    print("=" * 108)
    print("CHARGE 2: MAX-IN-DEEP-SECTOR.  Lambda_max(z) and its sector; "
          "does argmax live in zero/short?")
    print("=" * 108)
    print(f"{'n':>3} {'p':>6} {'w':>2} {'m':>3} {'B':>3} | {'Lam_max':>8} "
          f"{'sector':>6} | {'zero(G0)':>9} {'Lam0':>6} {'max_short':>9} "
          f"{'max_bulk':>9} | {'CONJ':>5}")
    for (n, p, w, m) in cells:
        try:
            r = analyse(n, p, w, m)
        except MemoryError:
            print(f"{n:>3} {p:>6} {w:>2} {m:>3}  -- skip (memory)")
            continue
        results.append(r)
        print(f"{r['n']:>3} {r['p']:>6} {r['w']:>2} {r['m']:>3} {r['B']:>3} | "
              f"{r['Lambda_max']:>8} {r['argmax_sector']:>6} | "
              f"{r['G0_zero']:>9} {r['lambda0']:>6} {r['max_short']:>9} "
              f"{r['max_bulk']:>9} | {'OK' if r['conj_holds'] else '**FAIL**':>5}")
    nfail = sum(1 for r in results if not r["conj_holds"])
    print(f"\nCELLS: {len(results)}   conjecture FAILURES: {nfail}")
    if nfail:
        for r in results:
            if not r["conj_holds"]:
                print(f"  FAIL: n={r['n']} p={r['p']} w={r['w']} m={r['m']}: "
                      f"argmax in {r['argmax_sector']} (Lam_max={r['Lambda_max']}) "
                      f"> zero={r['G0_zero']} short={r['max_short']}")
    with open(f"{SCRATCH}/max_in_deep_sector.json", "w") as fh:
        json.dump(results, fh, indent=1, default=str)
    print(f"written {SCRATCH}/max_in_deep_sector.json")


if __name__ == "__main__":
    main()
