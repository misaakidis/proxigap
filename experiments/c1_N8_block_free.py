#!/usr/bin/env python3
"""N_m(z) for block-free m-subsets of mu_n — the (N) ladder at j = m/4.

    N_m(z) := #{ M subset mu_n : |M| = m,
                 M contains no full mu_{d0}-coset,
                 (p_1(M), p_2(M)) = z in F_p^2 }

with w = 2 so d0 = 4. This is THE_RESIDUE.md section 3's block-free stratum, i.e. the
form (R) was sharpened to, and the rung j = 2 (m = 8) is the first one past the
closed m = 4 case.

Two facts shape the method.

  * At FIXED m the bound N_m <= C(n,m) makes "poly(n)" trivially true. The content
    is the EXPONENT, so the honest statistic is max/mean against a Poisson-max null,
    not the raw max.

  * The full histogram costs C(n,m) subsets -- fine at n = 16, 32, hopeless at
    n = 64 (C(64,8) = 4.4e9). But N_m at a SINGLE z is cheap by meet-in-the-middle:
    split mu_n BY BLOCKS so block-freeness stays decomposable per half, build a
    syndrome table for one half, and look up the complement from the other. Cost is
    sum_k (|A_k| + |B_{m-k}|), a sum and not a product.

m = 4 is computed as a control: it must reproduce the banked
N_sp(n,4,p) <= (n-3)/12 (Nsp_prime_dependence.md:17). If it does not, nothing
else here counts.

Usage:
    python3 experiments/c1_N8_block_free.py --full   --n 16 32 --m 4 8
    python3 experiments/c1_N8_block_free.py --atzero --n 64    --m 8
"""

import argparse
import math
import sys
from itertools import combinations

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from c1_interval_vs_mu_ladder import primitive_root, sieve, window_primes  # noqa: E402


D0 = 4          # least power of two exceeding w = 2


def mu_elements(n, p):
    g = primitive_root(p)
    w = pow(g, (p - 1) // n, p)
    x = np.empty(n, dtype=np.int64)
    cur = 1
    for t in range(n):
        x[t] = cur
        cur = cur * w % p
    return x


def blocks(n):
    """The mu_{d0}-cosets, in index space: {b, b+n/4, b+n/2, b+3n/4}."""
    q = n // D0
    return [tuple(b + j * q for j in range(D0)) for b in range(q)]


# ------------------------------------------------- full histogram (n <= 32)

_COMB_CACHE = {}


def block_free_subsets(n, m):
    """Index array of every block-free m-subset of range(n). Cached per (n,m):
    the combinatorics does not depend on p, so it is built once and reused
    across the whole prime window."""
    key = (n, m)
    if key in _COMB_CACHE:
        return _COMB_CACHE[key]
    bmasks = [sum(1 << i for i in blk) for blk in blocks(n)]
    keep = []
    for c in combinations(range(n), m):
        msk = 0
        for i in c:
            msk |= 1 << i
        if any(msk & bm == bm for bm in bmasks):
            continue                      # contains a full mu_4-coset
        keep.append(c)
    arr = np.array(keep, dtype=np.int16)
    _COMB_CACHE.clear()
    _COMB_CACHE[key] = arr
    return arr


def histogram_stats(n, m, p, idx):
    x = mu_elements(n, p)
    x2 = x * x % p
    s1 = x[idx].sum(axis=1) % p
    s2 = x2[idx].sum(axis=1) % p
    codes = s1 * p + s2
    codes.sort()
    newg = np.r_[True, codes[1:] != codes[:-1]]
    gid = np.cumsum(newg) - 1
    h = np.bincount(gid)
    zero_gid = gid[np.searchsorted(codes, 0)] if codes[0] == 0 else -1
    at0 = int(h[zero_gid]) if zero_gid >= 0 else 0
    mx = int(h.max())
    argmax_is_zero = bool(zero_gid >= 0 and h[zero_gid] == mx)
    return {"max": mx, "at0": at0, "total": int(idx.shape[0]),
            "occupied": int(h.size), "argmax_is_zero": argmax_is_zero}


def run_full(ns, ms):
    print("=" * 96)
    print("FULL HISTOGRAM — every block-free m-subset, every prime in the window")
    print("=" * 96)
    print("mean = (#block-free m-subsets)/p^2 ; poisson-max = the max of p^2 iid")
    print("Poisson(mean) draws, i.e. what pure counting predicts with no arithmetic.")
    print()
    for m in ms:
        print(f"--- m = {m}  (j = m/4 = {m/4:g}) ---")
        print(f"{'n':>4} {'p':>7} {'#free':>12} {'mean':>9} {'max':>6} "
              f"{'pois-max':>9} {'max/pois':>9} {'N_m(0)':>8} {'max@0':>6}"
              + ("  (n-3)/12" if m == 4 else ""))
        for n in ns:
            primes = sieve(4 * n * n + 10)
            ps = window_primes(n, primes)
            idx = block_free_subsets(n, m)
            rows = []
            for p in ps:
                r = histogram_stats(n, m, p, idx)
                mean = r["total"] / p ** 2
                pm = poisson_max(mean, p * p)
                rows.append((p, r, mean, pm))
            for p, r, mean, pm in rows:
                extra = f"  {(n-3)/12:9.3f}" if m == 4 else ""
                print(f"{n:>4} {p:>7} {r['total']:>12} {mean:>9.4f} "
                      f"{r['max']:>6} {pm:>9.2f} {r['max']/pm:>9.3f} "
                      f"{r['at0']:>8} {str(r['argmax_is_zero']):>6}{extra}")
            mx = max(r["max"] for _, r, _, _ in rows)
            m0 = max(r["at0"] for _, r, _, _ in rows)
            nz = sum(1 for _, r, _, _ in rows if r["argmax_is_zero"])
            ratio = max(r["max"] / pm for _, r, _, pm in rows)
            print(f"   -> n={n}: sup_p max = {mx}, sup_p N_m(0) = {m0}, "
                  f"max at z=0 in {nz}/{len(rows)} primes, "
                  f"worst max/poisson-max = {ratio:.3f}")
            if m == 4:
                # N_sp is the count of sporadic ORBITS at z=0: G(0) = Lambda_0 + n*N_sp
                # holds at m=4 (THE_RESIDUE.md:188), and our block-free N_4(0) IS
                # G(0) - Lambda_0 since Lambda_0 at m=4 is exactly the n/4 full blocks.
                nsp = m0 / n
                ok = nsp <= (n - 3) / 12
                print(f"   -> CONTROL m=4: N_sp = sup_p N_4(0)/n = {m0}/{n} = "
                      f"{nsp:.4f} vs banked (n-3)/12 = {(n-3)/12:.3f}  ->  "
                      f"{'CONSISTENT' if ok else '*** VIOLATED ***'}")
                print(f"      (max_z N_4(z) = {mx} is a FIBRE max over all z and is "
                      f"NOT the object (n-3)/12 bounds)")
                print(f"      window density rho = n^3/24p^2 = "
                      f"{n**3/(24*min(ps)**2):.5f}..{n**3/(24*max(ps)**2):.5f} "
                      f"-> N_sp ~ 0 expected in-window; the real test is small p")
            print()
            sys.stdout.flush()


def run_control_smallp(n, m=4, pmax=None):
    """The banked m=4 bound bites at SMALL p, where rho = n^3/24p^2 is not tiny.
    In-window (p > n^2) it predicts N_sp ~ 0, so the window is a vacuous test.
    Run p = 1 mod n below the window and check N_sp = N_4(0)/n <= (n-3)/12."""
    pmax = pmax or n * n
    primes = sieve(pmax + 10)
    ps = [int(q) for q in primes if q > n and (q - 1) % n == 0]
    if not ps:
        print(f"   (no primes = 1 mod {n} below {pmax})")
        return
    idx = block_free_subsets(n, m)
    print(f"--- CONTROL: m=4, n={n}, {len(ps)} primes BELOW the window "
          f"(p <= {pmax}) ---")
    print(f"{'p':>7} {'rho':>9} {'N_4(0)':>8} {'N_sp':>8} {'(n-3)/12':>9} {'ok':>5}")
    worst = 0.0
    for p in ps:
        r = histogram_stats(n, m, p, idx)
        nsp = r["at0"] / n
        rho = n ** 3 / (24 * p * p)
        worst = max(worst, nsp)
        print(f"{p:>7} {rho:>9.4f} {r['at0']:>8} {nsp:>8.3f} "
              f"{(n-3)/12:>9.3f} {str(nsp <= (n-3)/12):>5}")
    print(f"   -> sup N_sp = {worst:.3f} vs bound {(n-3)/12:.3f}  ->  "
          f"{'CONSISTENT' if worst <= (n-3)/12 else '*** VIOLATED ***'}")
    print()


def poisson_max(lam, bins):
    """Expected maximum of `bins` iid Poisson(lam) draws, by inverting the CDF.
    The null with no arithmetic in it."""
    if lam <= 0:
        return 1.0
    k, logp, cdf = 0, -lam, 0.0
    target = 1.0 - 1.0 / bins
    while k < 10000:
        cdf += math.exp(logp)
        if cdf >= target:
            return max(k, 1)
        k += 1
        logp += math.log(lam) - math.log(k)
    return float(k)


# ------------------------------------------- meet-in-the-middle at one z

_HALF_CACHE = {}


def half_index(n, m, half_blocks, tag):
    """Index arrays of the block-free k-subsets of one half, for k = 0..m.

    Cached: the combinatorics is independent of p, so it is built once and
    reused across the whole prime window. This is what makes the full window
    affordable at n = 64 -- without it, regenerating ~1.5e7 combinations per
    prime dominates everything.
    """
    key = (n, m, tag)
    if key in _HALF_CACHE:
        return _HALF_CACHE[key]
    elems = [i for blk in half_blocks for i in blk]
    bmasks = [sum(1 << i for i in blk) for blk in half_blocks]
    out = {}
    for k in range(0, m + 1):
        if k > len(elems):
            out[k] = np.empty((0, k), dtype=np.int16)
            continue
        keep = []
        for c in combinations(elems, k):
            msk = 0
            for i in c:
                msk |= 1 << i
            if any(msk & bm == bm for bm in bmasks):
                continue
            keep.append(c)
        out[k] = (np.array(keep, dtype=np.int16) if keep
                  else np.empty((0, k), dtype=np.int16))
    _HALF_CACHE[key] = out
    return out


def half_codes(n, m, p, idxs, x, x2):
    """Syndrome codes s1*p+s2 for each cached k-subset table, sorted."""
    out = {}
    for k, idx in idxs.items():
        if idx.shape[0] == 0:
            out[k] = np.empty(0, dtype=np.int64)
            continue
        if k == 0:
            out[k] = np.zeros(1, dtype=np.int64)
            continue
        s1 = x[idx].sum(axis=1) % p
        s2 = x2[idx].sum(axis=1) % p
        c = s1 * p + s2
        c.sort()
        out[k] = c
    return out


def n_at_zero(n, m, p):
    """N_m(0) exactly, by block-split meet-in-the-middle.

    Splitting BY BLOCKS keeps block-freeness a per-half condition, so a
    block-free m-subset is exactly a block-free k-subset of one half together
    with a block-free (m-k)-subset of the other. We need syn(a) + syn(b) = 0,
    i.e. b's syndrome is the negation of a's -- one sorted lookup per element of
    the smaller table, so the cost is a SUM over k of table sizes, not a product.
    """
    blks = blocks(n)
    h = len(blks) // 2
    x = mu_elements(n, p)
    x2 = x * x % p
    A = half_codes(n, m, p, half_index(n, m, blks[:h], "A"), x, x2)
    B = half_codes(n, m, p, half_index(n, m, blks[h:], "B"), x, x2)
    total = 0
    for k in range(0, m + 1):
        a, b = A[k], B[m - k]
        if a.size == 0 or b.size == 0:
            continue
        # negate a's syndrome: (s1,s2) -> (-s1,-s2) mod p
        s1, s2 = a // p, a % p
        neg = ((-s1) % p) * p + ((-s2) % p)
        neg.sort()
        lo = np.searchsorted(b, neg, side="left")
        hi = np.searchsorted(b, neg, side="right")
        total += int((hi - lo).sum())
    return total


def run_atzero(ns, ms):
    print("=" * 96)
    print("N_m(0) BY MEET-IN-THE-MIDDLE — exact, full windows, no histogram")
    print("=" * 96)
    for m in ms:
        for n in ns:
            primes = sieve(4 * n * n + 10)
            ps = window_primes(n, primes)
            tot_free = None
            print(f"--- m = {m}, n = {n}, {len(ps)} primes in window ---")
            print(f"{'p':>8} {'N_m(0)':>9} {'mean':>10} {'N(0)/mean':>10}")
            vals = []
            for p in ps:
                v = n_at_zero(n, m, p)
                if tot_free is None:
                    tot_free = count_block_free(n, m)
                mean = tot_free / p ** 2
                vals.append((p, v, mean))
                print(f"{p:>8} {v:>9} {mean:>10.3f} {v/mean:>10.3f}")
                sys.stdout.flush()
            mx = max(v for _, v, _ in vals)
            print(f"   -> n={n}, m={m}: sup_p N_m(0) = {mx}, "
                  f"#block-free = {tot_free}, "
                  f"worst N(0)/mean = {max(v/mn for _, v, mn in vals):.3f}")
            print()


def count_block_free(n, m):
    """|{block-free m-subsets}| by inclusion-exclusion over which blocks are full."""
    q = n // D0
    tot = 0
    for t in range(0, min(q, m // D0) + 1):
        if m - D0 * t > n - D0 * t:
            continue
        tot += (-1) ** t * math.comb(q, t) * math.comb(n - D0 * t, m - D0 * t)
    return tot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--atzero", action="store_true")
    ap.add_argument("--control", action="store_true")
    ap.add_argument("--n", type=int, nargs="+", default=[16, 32])
    ap.add_argument("--m", type=int, nargs="+", default=[4, 8])
    args = ap.parse_args()
    if args.control:
        for n in args.n:
            run_control_smallp(n)
    if args.full:
        run_full(args.n, args.m)
    if args.atzero:
        run_atzero(args.n, args.m)


if __name__ == "__main__":
    main()
