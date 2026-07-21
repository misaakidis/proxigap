#!/usr/bin/env python3
"""ADVERSARIAL AUDIT numerics for the norm-per-rung sharpening
(notes/norm_per_rung_and_orbit_slices.md sec 2), independent implementation.

Written by the audit agent 2026-07-21. Independent of experiments/norm_rung_check.py:
the norm N_{Q(zeta_n)/Q}(f_D(zeta_n)) is computed here as Res(Phi_n, f_D) via sympy
(exact integer resultant), not via hand-rolled multiplication in Z[x]/(Phi_n).

Sections:
  A. Convention checks on real block-free same-fibre pairs (the ~1400-pair cells):
     (i) window vanishing mod p, (ii) dichotomy Phi_n | f_D  XOR  N != 0 with
     p^ceil(w/2) | N, (iii) |N| <= (2k)^(n/4).
  B. MITM consistency cell n=16, w=4, p=1153 (above the sharpened threshold for ALL
     k <= 16, below the sec-8 threshold): ZERO block-free collisions required; every
     collision difference must be constant on classes mod B=2 (mu_8-coset exchange).
     A nonzero block-free collision kills the theorem.
  C. Exact rung-max threshold engine + floor-slack absorption sweep:
     claim 'exact when w = 2^a or 3*2^a'; claim 'absorbed when k <= w^2/8';
     empirical absorption boundary vs the audit's analytic w^3/54.
  D. Phase tables three ways: deployed fields, challenge box (k_RS <= 2^40,
     |F| < 2^256, rho in {1/2,1/4,1/8,1/16}), endpoint gamma = 1/log2 n.
"""
import itertools, math, sys
from collections import defaultdict
from fractions import Fraction

import sympy
from sympy import symbols, Poly, resultant, ZZ

X = symbols('x')

# ---------------------------------------------------------------- shared helpers

def find_generator(p, n):
    """element of order exactly n in F_p^x (n a 2-power, n | p-1)."""
    assert (p - 1) % n == 0
    for g in range(2, p):
        if pow(g, n, p) == 1 and pow(g, n // 2, p) != 1:
            return g
    raise ValueError

def d0_of(w):
    d0 = 1
    while d0 <= w:
        d0 *= 2
    return d0

def fD_of(M, Mp):
    f = {}
    for e in M:
        f[e] = f.get(e, 0) + 1
    for e in Mp:
        f[e] = f.get(e, 0) - 1
    return {e: a for e, a in f.items() if a}

def norm_via_resultant(fD, n):
    """N_{Q(zeta_n)/Q}(f_D(zeta_n)) = Res(Phi_n, f_D), Phi_n = x^{n/2}+1 (monic)."""
    phi = Poly(X**(n // 2) + 1, X, domain=ZZ)
    fpoly = Poly(sum(a * X**e for e, a in fD.items()), X, domain=ZZ)
    return int(resultant(phi, fpoly))

def antipodal_symmetric(fD, n):
    half = n // 2
    return all(fD.get(e, 0) == fD.get((e + half) % n, 0) for e in range(half))

# ---------------------------------------------------------------- A. conventions

def section_A():
    print("=" * 78)
    print("A. convention checks (independent: norm = Res(Phi_n, f_D) via sympy)")
    print("=" * 78)
    total = {"pairs": 0, "exact": 0, "div_ok": 0, "div_fail": 0, "bound_ok": 0,
             "bound_fail": 0, "win_fail": 0, "dichotomy_fail": 0}
    cells = [(16, 17, 4, 3), (16, 17, 5, 3), (16, 17, 6, 3), (16, 17, 6, 4),
             (16, 97, 6, 3), (16, 97, 6, 4),
             (32, 97, 6, 3), (32, 193, 6, 3)]
    for (n, p, m, w) in cells:
        g = find_generator(p, n)
        elems = [pow(g, i, p) for i in range(n)]
        d0 = d0_of(w); B = n // d0
        fibres = defaultdict(list)
        # precompute power tables elems[i]^j mod p
        pw = [[pow(elems[i], j, p) for j in range(w + 1)] for i in range(n)]
        for M in itertools.combinations(range(n), m):
            syn = tuple(sum(pw[i][j] for i in M) % p for j in range(1, w + 1))
            fibres[syn].append(M)

        def block_free(M):
            s = set(M)
            return not any(all((r + t * B) in s for t in range(d0)) for r in range(B))

        cap = 400
        cp = ce = cd = cb = 0
        max_ratio = 0.0
        for syn, members in fibres.items():
            bf = [M for M in members if block_free(M)]
            for M, Mp in itertools.combinations(bf, 2):
                if cp >= cap:
                    break
                fD = fD_of(M, Mp)
                if not fD:
                    continue
                cp += 1
                # (i) window vanishing mod p
                for j in range(1, w + 1):
                    if sum(a * pw[e][j] for e, a in fD.items()) % p != 0:
                        total["win_fail"] += 1
                        print(f"  !! WINDOW FAILURE n={n} p={p} m={m} w={w} pair={M},{Mp}")
                k = len(fD)
                sym = antipodal_symmetric(fD, n)
                N = norm_via_resultant(fD, n)
                # dichotomy: N == 0  <=>  Phi_n | f_D  <=>  antipodal symmetry
                if (N == 0) != sym:
                    total["dichotomy_fail"] += 1
                    print(f"  !! DICHOTOMY FAILURE (N==0 vs symmetry mismatch) N={N} sym={sym}")
                if sym:
                    ce += 1
                    continue
                harvest = (w + 1) // 2
                if N % (p ** harvest) == 0:
                    cd += 1
                else:
                    total["div_fail"] += 1
                    print(f"  !! DIVISIBILITY FAILURE n={n} p={p} m={m} w={w}: "
                          f"N={N}, p^{harvest}={p**harvest}")
                bound = (2 * k) ** (n // 4)
                if abs(N) <= bound:
                    cb += 1
                    max_ratio = max(max_ratio, math.log(abs(N)) / math.log(bound))
                else:
                    total["bound_fail"] += 1
                    print(f"  !! AM-GM FAILURE: |N|={abs(N)} > (2k)^(n/4)={bound}")
            if cp >= cap:
                break
        print(f"n={n:3d} p={p:4d} m={m} w={w} (d0={d0}, B={B}): pairs={cp}, "
              f"exact-sym={ce}, p^ceil(w/2)|N ok={cd}, |N|<=bound ok={cb}, "
              f"max log|N|/log bound={max_ratio:.3f}")
        total["pairs"] += cp; total["exact"] += ce
        total["div_ok"] += cd; total["bound_ok"] += cb
    print(f"TOTALS: {total}")
    return total

# ---------------------------------------------------------------- B. MITM cell

def section_B():
    print("=" * 78)
    print("B. MITM consistency cell: n=16, w=4, p=1153, ALL m (full 2^16 enumeration)")
    print("   sharpened exact-rung threshold at k=16 is 2^10=1024 < 1153;")
    print("   sec-8 rung-0 threshold at k=16 is 2^24 -- only the sharpening covers this p")
    print("=" * 78)
    n, w, p = 16, 4, 1153
    g = find_generator(p, n)
    elems = [pow(g, i, p) for i in range(n)]
    d0 = d0_of(w); B = n // d0          # d0=8, B=2
    vec = [tuple(pow(elems[i], j, p) for j in range(1, w + 1)) for i in range(n)]
    # incremental syndrome over all masks
    syn = [None] * (1 << n)
    syn[0] = (0, 0, 0, 0)
    fibres = defaultdict(list)
    for mask in range(1, 1 << n):
        low = mask & (-mask)
        i = low.bit_length() - 1
        s = syn[mask ^ low]
        v = vec[i]
        syn[mask] = tuple((s[t] + v[t]) % p for t in range(w))
        fibres[(bin(mask).count('1'), syn[mask])].append(mask)

    coset_masks = [sum(1 << (c + t * B) for t in range(d0)) for c in range(B)]

    def block_free_mask(mask):
        return not any((mask & cm) == cm for cm in coset_masks)

    n_multi = n_pairs = n_bf_pairs = n_nonconst = 0
    spectrum = defaultdict(int)
    for key, members in fibres.items():
        spectrum[len(members)] += 1
        if len(members) < 2:
            continue
        n_multi += 1
        for a, b in itertools.combinations(members, 2):
            n_pairs += 1
            if block_free_mask(a) and block_free_mask(b):
                n_bf_pairs += 1
                print(f"  !! BLOCK-FREE COLLISION at m={key[0]} z={key[1]}: "
                      f"masks {a:#06x},{b:#06x}  -- THEOREM KILLED")
            # f_D constant on classes mod B (B=2): within each parity class the
            # difference 1_a - 1_b must be constant
            fD = {}
            for e in range(n):
                fD[e] = ((a >> e) & 1) - ((b >> e) & 1)
            for c in range(B):
                vals = {fD[e] for e in range(c, n, B)}
                if len(vals) != 1:
                    n_nonconst += 1
                    print(f"  !! NON-COSET-EXCHANGE COLLISION at m={key[0]}: "
                          f"masks {a:#06x},{b:#06x}  -- THEOREM KILLED")
                    break
    print(f"fibre-size spectrum (size: count) = {dict(sorted(spectrum.items()))}")
    print(f"multi-fibres={n_multi}, same-fibre pairs={n_pairs}, "
          f"BLOCK-FREE collisions={n_bf_pairs}, non-coset-exchange={n_nonconst}")
    print("VERDICT B:", "PASS (zero block-free, all coset exchanges)"
          if n_bf_pairs == 0 and n_nonconst == 0 else "FAIL")
    return n_bf_pairs, n_nonconst

# ------------------------------------------------- C. threshold engine + sweep

def rung_requirements(n, w, K):
    """exact per-rung bit requirements A_r for pairs with k <= K (uniformized:
    k_r = K/2^r, monotone in k so this dominates every k <= K); rungs with
    K/2^r < 2 are unreachable for every k <= K (k_r even >= 2 needed to proceed)."""
    out = []
    r = 0
    while (w >> r) >= 1:
        wr = w >> r
        Kr = K / 2**r
        if Kr < 2:
            break
        nr = n / 2**r
        A = nr * (1 + math.log2(Kr)) / (4 * ((wr + 1) // 2))
        out.append((r, wr, A))
        r += 1
    return out

def T_exact(n, w, K):
    return max(A for (_, _, A) in rung_requirements(n, w, K))

def U_headline(n, w, K):
    return (n / (2 * w)) * (1 + math.log2(K))

def section_C():
    print("=" * 78)
    print("C. threshold engine: exactness and floor-slack absorption")
    print("=" * 78)
    # (a) exact when w = 2^a or 3*2^a  (max attained at rung 0, equals headline)
    bad = 0
    for a in range(1, 14):
        for w in (2**a, 3 * 2**a):
            for K in (4, 16, 256, 4096, 2**16, 2**20):
                n = 2**26  # n only scales everything; fixed large
                if K < 2 or w >= n:
                    continue
                T, U = T_exact(n, w, K), U_headline(n, w, K)
                if T > U * (1 + 1e-12):
                    bad += 1
                    print(f"  !! EXACTNESS FAIL w={w} K={K}: T={T:.4f} > U={U:.4f}")
    print(f"(a) w = 2^a and 3*2^a: headline exact (T == rung-0 == U): "
          f"{'PASS' if bad == 0 else 'FAIL'}")

    # (b) absorption claim: k <= w^2/8  ==>  T <= U.  Also empirical boundary.
    viol_w2, viol_w3 = [], []
    n = 2**26
    for w in range(2, 4097):
        Ks = set(range(2, min(1025, w**3), 2)) | {2**j for j in range(1, 21)}
        for K in sorted(Ks):
            T, U = T_exact(n, w, K), U_headline(n, w, K)
            ok = T <= U * (1 + 1e-12)
            if not ok and K <= w * w / 8:
                viol_w2.append((w, K, T / U))
            if not ok and K <= w**3 / 54:
                viol_w3.append((w, K, T / U))
    print(f"(b) claim 'k <= w^2/8 absorbs floor slack': "
          f"{'PASS (no violation, w<=4096)' if not viol_w2 else 'FAIL ' + str(viol_w2[:10])}")
    print(f"    audit analytic 'k <= w^3/54 absorbs':   "
          f"{'PASS (no violation, w<=4096)' if not viol_w3 else 'FAIL ' + str(viol_w3[:10])}")
    # empirical absorption boundary for a few w: largest 2-power K with T <= U
    print("    empirical boundary (largest 2-power K with T<=U) vs w^2/8 vs w^3/54")
    print("    at worst-slack window shapes (w just below 3*2^r -- NOT 2-powers):")
    for w in (11, 23, 44, 47, 92, 95, 191, 383, 767, 1535, 3071):
        kmax = None
        for j in range(1, 40):
            K = 2**j
            if T_exact(n, w, K) <= U_headline(n, w, K) * (1 + 1e-12):
                kmax = K
            else:
                break
        print(f"      w={w:5d}: K_max={kmax}, w^2/8={w*w/8:.0f}, w^3/54={w**3/54:.0f}")

    # (c) unconditional slack bound: T <= (3/2) U always? (audit derivation)
    worst = 0.0; wworst = None
    for w in range(2, 4097):
        for K in (2, 8, 64, 1024, 2**16, 2**20):
            r = T_exact(n, w, K) / U_headline(n, w, K)
            if r > worst:
                worst, wworst = r, (w, K)
    print(f"(c) max T/U over sweep = {worst:.4f} at (w,K)={wworst} "
          f"(audit bound: < 3/2) {'PASS' if worst < 1.5 else 'FAIL'}")

    # (d) the note's consistency-cell threshold: n=16, w=4, K=12 and K=16
    for K in (12, 16):
        reqs = rung_requirements(16, 4, K)
        T = max(A for *_, A in reqs)
        print(f"(d) n=16 w=4 K={K}: per-rung bits {[f'r{r}:{A:.2f}' for r, _, A in reqs]}"
              f" -> p > 2^{T:.2f} = {2**T:.0f}")
    return viol_w2

# ---------------------------------------------------------------- D. phase tables

def min_gamma_covered(n, log2p, K_of_w=None):
    """smallest w (hence gamma = w/n) with T_exact < log2p; binary search."""
    if K_of_w is None:
        K_of_w = lambda w: n
    lo, hi = 1, n - 1
    if T_exact(n, lo, K_of_w(lo)) < log2p:
        return lo
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if T_exact(n, mid, K_of_w(mid)) < log2p:
            hi = mid
        else:
            lo = mid
    return hi

def section_D():
    print("=" * 78)
    print("D. phase tables (exact rung max, not just headline)")
    print("=" * 78)
    fields = {"BabyBear 15*2^27+1": 15 * 2**27 + 1,
              "KoalaBear 2^31-2^24+1": 2**31 - 2**24 + 1,
              "Goldilocks 2^64-2^32+1": 2**64 - 2**32 + 1}
    twoadic = {"BabyBear 15*2^27+1": 27, "KoalaBear 2^31-2^24+1": 24,
               "Goldilocks 2^64-2^32+1": 32}
    print("-- deployed fields, K = n (fully m-uniform); Johnson gap sqrt(rho)-rho "
          "at rho=1/2 is 0.2071 --")
    for name, p in fields.items():
        lp = math.log2(p)
        for v in (10, 12, 16, 20, 24):
            if v > twoadic[name]:
                continue
            n = 2**v
            w = min_gamma_covered(n, lp)
            gam = w / n
            strip = f"({gam:.4f}, 0.2071)" if gam < 0.2071 else "EMPTY (rho=1/2)"
            print(f"  {name:24s} n=2^{v:<3d} gamma* = {gam:.4f}   strip {strip}")

    print("-- challenge box: k_RS = 2^40, |F| < 2^256, K = min(2m, n), m = rho*n + w --")
    print("   (also the ep*-budget constraint log2 p >= 128 + log2(n * C(B, B//2)))")
    for rho_inv in (2, 4, 8, 16):
        rho = 1 / rho_inv
        n = 2**40 * rho_inv
        K_of_w = lambda w: min(2 * (n // rho_inv + w), n)
        w_star = min_gamma_covered(n, 256, K_of_w)
        gam = w_star / n
        john = math.sqrt(rho) - rho
        # budget line at gamma*: B = n/d0
        B = n // d0_of(w_star)
        budget = 128 + math.log2(n) + math.log2(math.comb(B, B // 2))
        # margins at a mid-strip gamma
        gmid = (gam + john) / 2
        wmid = int(gmid * n)
        Tmid = T_exact(n, wmid, K_of_w(wmid))
        Bmid = n // d0_of(wmid)
        budg_mid = 128 + math.log2(n) + math.log2(math.comb(Bmid, Bmid // 2))
        need_mid = max(Tmid, budg_mid)
        print(f"  rho=1/{rho_inv:<2d} n=2^{int(math.log2(n))}: gamma* = {gam:.4f}, "
              f"Johnson gap = {john:.4f}, strip ({gam:.4f}, {john:.4f})"
              f"{' NONEMPTY' if gam < john else ' EMPTY'}")
        print(f"      at mid-strip gamma={gmid:.3f}: phase needs {Tmid:.1f} bits, "
              f"ep*-budget needs {budg_mid:.1f} bits -> log2 p in "
              f"({need_mid:.1f}, 256): margin {256 - need_mid:.1f} bits")

    print("-- endpoint gamma = 1/log2 n (the (R*) scale): threshold vs the 256-bit box --")
    for v in (16, 20, 22, 24, 32, 41, 44):
        n = 2**v
        w = max(1, n // v)  # gamma = 1/log2 n
        T = T_exact(n, w, n)
        print(f"  n=2^{v:<3d} gamma=1/{v}: threshold {T:7.1f} bits "
              f"{'INSIDE' if T < 256 else 'OUTSIDE'} the 2^256 box"
              + ("   (k_RS=rho*n <= 2^40 ok)" if v <= 44 else ""))

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "A"):
        section_A()
    if which in ("all", "B"):
        section_B()
    if which in ("all", "C"):
        section_C()
    if which in ("all", "D"):
        section_D()
