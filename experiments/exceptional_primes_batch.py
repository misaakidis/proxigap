#!/usr/bin/env python3
"""EXCEPTIONAL PRIMES: four exact measurements against notes/ORCH_exceptional_primes_analysis.md.

THE FRAME (from the analysis note).  For m a power of two, mu_{2m} inside F_p with
p = 1 mod 2m, fix x of exact order 2m and put

    L_p = { v in Z^m : sum_i v_i x^i = 0 mod p },        det = p, dim m,
    X_p = #( L_p  intersect  {-1,0,1}^m  minus 0 ).

The REDUCED INSTANCE is the comb reduction one octave down: subsets S of mu_{2m} with
|S| = m+1 and prescribed sum.  The 2m labels split into m antipodal pairs; a subset is
described by a CLASS vector c in {-1,0,1}^m (c_i = +-1 when pair i is singly occupied with
that sign, 0 when the pair is full or empty), and

    sigma(c) = sum_i c_i x^i ,      f_c = C(m - t, (m+1-t)/2)  for t = wt(c) ODD, else 0.

Identity checked in --verify: sum over odd t of C(m,t) 2^t f_t = C(2m, m+1) exactly, and
the class decomposition reproduces the brute-force subset-sum histogram.

WHAT IS MEASURED
  (a) --formula   the class-level inflation formula the lambda normalisation audit rests on
  (b) --moments   factorial moments of X_p vs lambda = (3^m - 1)/p, and vs m
  (c) --anatomy   rank / closure saturation / support structure at the worst primes
  (d) --models    the three generative models against the measured factorial moments

Exact integer arithmetic throughout; no sampling, no fitting.
"""

import argparse
import itertools
import sys
from collections import Counter
from fractions import Fraction
from math import comb, exp, log, lgamma

import numpy as np

# ----------------------------------------------------------------- arithmetic


def is_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for q in small:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        y = pow(a, d, n)
        if y in (1, n - 1):
            continue
        for _ in range(s - 1):
            y = y * y % n
            if y == n - 1:
                break
        else:
            return False
    return True


def order_elem(p, order):
    """An element of EXACT multiplicative order `order` mod p.

    BUG FIXED 2026-08-10: the old test was pow(x, order//2) != 1, which is
    sufficient ONLY when order is a power of two.  For order = 40 an element
    of order 8 passes it (8 does not divide 20), and the Fourier-frame maxp
    sweep at 2m = 24, 40 produced spurious near-cap 'outliers' from exactly
    this degeneracy.  The correct test: x^(order/q) != 1 for every prime q
    dividing order."""
    qs = set()
    o = order
    q = 2
    while q * q <= o:
        while o % q == 0:
            qs.add(q)
            o //= q
        q += 1
    if o > 1:
        qs.add(o)
    for g in range(2, 2000):
        x = pow(g, (p - 1) // order, p)
        if all(pow(x, order // q, p) != 1 for q in qs):
            return x
    raise RuntimeError(f"no element of order {order} mod {p}")


def primes_1_mod(order, lo, hi, want):
    """`want` primes = 1 mod `order` at or above lo, stopping at hi."""
    out = []
    start = lo + ((1 - lo) % order)
    for p in range(start, hi, order):
        if is_prime(p):
            out.append(p)
            if len(out) >= want:
                break
    return out


def f_class(m, t):
    """Multiplicity of a class of weight t in the (2m, m+1, 1) reduced instance."""
    if t % 2 == 0 or t > m:
        return 0
    return comb(m - t, (m + 1 - t) // 2)


# ----------------------------------------------------------------- enumeration


def half_sums(mult, p):
    """All 3^len(mult) signed sums mod p, as a numpy int64 array, in odometer order
    (last coordinate varies fastest, matching itertools.product((-1,0,1), ...))."""
    cur = np.zeros(1, dtype=np.int64)
    for mi in mult:
        col = np.array([-mi % p, 0, mi % p], dtype=np.int64)
        cur = (cur[:, None] + col[None, :]).ravel() % p
    return cur


def ternary_solutions(m, mult, p, target):
    """Every v in {-1,0,1}^m with sum v_i mult_i = target (mod p).  Meet in the middle,
    returns a list of tuples.  Cost 2*3^{m/2} sums plus one pass per hit."""
    h = m // 2
    A = half_sums(mult[:h], p)
    B = half_sums(mult[h:], p)
    tern_h = list(itertools.product((-1, 0, 1), repeat=h))
    tern_t = list(itertools.product((-1, 0, 1), repeat=m - h))
    byB = {}
    for idx, s in enumerate(B):
        byB.setdefault(int(s), []).append(idx)
    out = []
    for ia, sa in enumerate(A):
        need = (target - int(sa)) % p
        for ib in byB.get(need, ()):
            out.append(tern_h[ia] + tern_t[ib])
    return out


def count_ternary(m, mult, p, target=0):
    """Just the count, via sorted merge (no vectors materialised).  Used for the
    moment sweep, where m can be 32 and 3^m is astronomically large."""
    h = m // 2
    A = np.sort(half_sums(mult[:h], p))
    need = np.sort((target - half_sums(mult[h:], p)) % p)
    va, ca = np.unique(A, return_counts=True)
    vb, cb = np.unique(need, return_counts=True)
    idx = np.searchsorted(vb, va)
    idx[idx >= vb.size] = 0
    hit = vb[idx] == va
    return int((ca[hit].astype(object) * cb[idx[hit]].astype(object)).sum())


# ----------------------------------------------------------------- verification


def verify():
    """The class decomposition is the load-bearing object; check it by brute force."""
    print("=" * 78)
    print("VERIFICATION — the class decomposition against brute-force subset sums")
    print("=" * 78)
    ok = True
    for m in (4, 8):
        s2, msub = 2 * m, m + 1
        tot = sum(comb(m, t) * 2 ** t * f_class(m, t) for t in range(1, m + 1, 2))
        idok = (tot == comb(s2, msub))
        print(f"\n  m={m} (mu_{s2}, |S|={msub}): sum_t C(m,t)2^t f_t = {tot:,} "
              f"vs C({s2},{msub}) = {comb(s2,msub):,} -> {idok}")
        ok &= idok
        for p in primes_1_mod(s2, 200, 5000, 2):
            x = order_elem(p, s2)
            labels = [pow(x, i, p) for i in range(s2)]
            brute = Counter()
            for S in itertools.combinations(range(s2), msub):
                brute[sum(labels[i] for i in S) % p] += 1
            mult = [pow(x, i, p) for i in range(m)]
            viaclass = Counter()
            for c in itertools.product((-1, 0, 1), repeat=m):
                t = sum(1 for v in c if v)
                f = f_class(m, t)
                if f:
                    viaclass[sum(ci * mi for ci, mi in zip(c, mult)) % p] += f
            same = (brute == viaclass)
            print(f"    p={p}: brute-force histogram over C({s2},{msub}) = "
                  f"{comb(s2,msub):,} subsets == class decomposition : {same} "
                  f"(distinct sums {len(brute)}, max fibre {max(brute.values())})")
            ok &= same
    # the MITM enumerator against a direct scan
    print("\n  meet-in-the-middle enumerator vs direct 3^m scan:")
    for (m, order, p) in ((8, 16, 337), (8, 16, 577), (8, 16, 881), (8, 16, 1009)):
        x = order_elem(p, order)
        mult = [pow(x, i, p) for i in range(m)]
        direct = sorted(v for v in itertools.product((-1, 0, 1), repeat=m)
                        if sum(vi * mi for vi, mi in zip(v, mult)) % p == 0 and any(v))
        mitm = sorted(v for v in ternary_solutions(m, mult, p, 0) if any(v))
        agree = (direct == mitm)
        print(f"    m={m} p={p}: direct {len(direct)} vectors, MITM {len(mitm)}, "
              f"identical: {agree}")
        ok &= agree
        cnt = count_ternary(m, mult, p, 0) - 1
        print(f"      count_ternary (sorted merge) = {cnt} -> {cnt == len(direct)}")
        ok &= (cnt == len(direct))
    print(f"\n  VERIFICATION {'PASSED' if ok else 'FAILED'}")
    return ok


# ----------------------------------------------------------------- (a) formula


def full_fibre_histogram(m, mult, p):
    """EXACT sum of f_c over every ternary class c, bucketed by syndrome.  Meet in the
    middle with the weight carried through: 3^m class vectors accumulated into a length-p
    array by one bincount.  This is the true mod-p fibre profile of the (2m, m+1, 1)
    reduced instance, with no model in it."""
    h = m // 2
    s1 = half_sums(mult[:h], p)
    s2 = half_sums(mult[h:], p)
    w1 = np.array([sum(1 for z in v if z)
                   for v in itertools.product((-1, 0, 1), repeat=h)], dtype=np.int64)
    w2 = np.array([sum(1 for z in v if z)
                   for v in itertools.product((-1, 0, 1), repeat=m - h)], dtype=np.int64)
    ftab = np.array([f_class(m, t) for t in range(m + 1)], dtype=np.float64)
    wt = ftab[(w1[:, None] + w2[None, :]).ravel()]
    nz = np.flatnonzero(wt)                      # even-weight classes have f = 0
    idx = ((s1[:, None] + s2[None, :]).ravel()[nz]) % p
    hist = np.bincount(idx, weights=wt[nz], minlength=p)
    assert abs(hist.sum() - comb(2 * m, m + 1)) < 0.5, "class weights do not sum to C(2m,m+1)"
    return hist


def formula(m=16, lo=2_000_000, hi=2_600_000, want=20):
    """(a) Does the measured mod-p fibre at the extremal class equal
    f_{c0} + sum over TERNARY relations v of f_{c0+v}?"""
    order, msub = 2 * m, m + 1
    print("=" * 78)
    print(f"(a) CLASS-LEVEL INFLATION FORMULA at m={m} (mu_{order}, |S|={msub})")
    print("=" * 78)
    print(f"  extremal class c0 = e_0 (t=1), f_c0 = C({m-1},{(msub-1)//2}) = "
          f"{f_class(m,1):,}")
    print(f"  formula under test:  FIBRE(sigma(c0)) =?= sum over ternary v in L_p "
          f"with c0+v ternary of f_(c0+v)      [v = 0 included]")
    print()
    hdr = (f"{'p':>9} {'lambda':>7} {'X_p':>5} {'FORMULA':>12} {'TRUE FIBRE':>12} "
           f"{'match':>6} {'missed':>7} {'miss wt':>18} {'GLOBAL MAX':>12}")
    print(hdr)
    print("-" * len(hdr))
    primes = primes_1_mod(order, lo, hi, want)
    allmatch = True
    rows = []
    for p in primes:
        x = order_elem(p, order)
        mult = [pow(x, i, p) for i in range(m)]
        c0 = tuple([1] + [0] * (m - 1))
        sigma0 = mult[0] % p

        rels = [v for v in ternary_solutions(m, mult, p, 0) if any(v)]
        X = len(rels)

        # the formula: sum over ternary relations v with c0+v ternary
        form = f_class(m, 1)
        for v in rels:
            cv = tuple(a + b for a, b in zip(c0, v))
            if all(abs(z) <= 1 for z in cv):
                form += f_class(m, sum(1 for z in cv if z))

        # the truth: every ternary class with the same syndrome
        cls = ternary_solutions(m, mult, p, sigma0)
        true = sum(f_class(m, sum(1 for z in c if z)) for c in cls)

        # what the formula misses: classes c' whose difference from c0 is NOT ternary
        missed, misswt = 0, Counter()
        for c in cls:
            d = tuple(a - b for a, b in zip(c, c0))
            if not all(abs(z) <= 1 for z in d):
                fv = f_class(m, sum(1 for z in c if z))
                if fv:
                    missed += fv
                    misswt[sum(1 for z in c if z)] += 1
        match = (form == true)
        allmatch &= match
        lam = (3 ** m - 1) / p
        hist = full_fibre_histogram(m, mult, p)
        gmax = int(hist.max())
        assert abs(hist[sigma0] - true) < 0.5, "histogram disagrees with the direct fibre"
        print(f"{p:>9} {lam:>7.2f} {X:>5} {form:>12,} {true:>12,} "
              f"{str(match):>6} {missed:>7,} {str(dict(misswt)):>18} {gmax:>12,}")
        rows.append((p, lam, X, form, true, missed, gmax))
    print()
    nmatch = sum(1 for r in rows if r[3] == r[4])
    print(f"  VERDICT: formula exact at {nmatch}/{len(rows)} primes.")
    char0 = f_class(m, 1)
    infl = [r[6] / char0 for r in rows]
    zeroX = [r for r in rows if r[2] == 0]
    print(f"  char-0 maximum fibre = {char0:,}; measured GLOBAL max over all p "
          f"syndromes ranges {min(r[6] for r in rows):,}-{max(r[6] for r in rows):,}, "
          f"i.e. inflation {min(infl):.4f}-{max(infl):.4f}x")
    print(f"  primes with X_p = 0 (NO ternary relation at all): {len(zeroX)}/{len(rows)}; "
          f"at those the fibre at sigma(c0) is still inflated by "
          f"{min(r[4]-char0 for r in zeroX)}-{max(r[4]-char0 for r in zeroX)} "
          f"and the global max is still {min(r[6] for r in zeroX):,}-"
          f"{max(r[6] for r in zeroX):,}")
    if not allmatch:
        tot_t = sum(r[4] for r in rows)
        tot_f = sum(r[3] for r in rows)
        tot_m = sum(r[5] for r in rows)
        print(f"  *** THE FORMULA IS NOT EXACT.  Summed over these primes it gives "
              f"{tot_f:,} against a true fibre of {tot_h_or(tot_t):,}, short by "
              f"{tot_m:,} ({100.0*tot_m/tot_t:.3f}% of the truth).")
        print(f"  *** MECHANISM: the classes it misses are those whose difference from "
              f"c0 has a coordinate of ABSOLUTE VALUE 2.  Two ternary classes with the "
              f"same syndrome differ by a QUINARY vector in L_p, not a ternary one; "
              f"restricting the sum to ternary relations drops every pair that flips a "
              f"coordinate from +1 to -1.")
    return rows


def tot_h_or(v):
    return v


# ----------------------------------------------------------------- (b)/(d) moments


def falling(x, k):
    t = 1
    for i in range(k):
        t *= (x - i)
    return t


def pois_pmf(lam, nmax):
    out, term = [], exp(-lam)
    for n in range(nmax + 1):
        out.append(term)
        term = term * lam / (n + 1)
    return out


def _blocked(lam, block, kmax):
    """X = block * Z with Z ~ Poisson(lam/block): exact factorial moments."""
    nu = lam / block
    nmax = int(nu + 12 * (nu ** 0.5) + 40)
    pz = pois_pmf(nu, nmax)
    return [sum(pz[z] * falling(block * z, k) for z in range(nmax + 1))
            for k in range(1, kmax + 1)]


def model_moments(lam, kmax=5, m=16):
    """Four generative models, all normalised to the same mean E[X] = lam.

      A  naive Poisson:        X ~ Poisson(lam)
      B  +/- pairs:            X = 2Y,      Y ~ Poisson(lam/2)
      C  closure-saturated:    X = 3^R - 1, R ~ Poisson(nu), e^{2nu} - 1 = lam
      D  ROTATION ORBITS:      X = 2m*Z,    Z ~ Poisson(lam/2m)

    D is not in the analysis note and is the one the data picks.  Its basis is a
    THEOREM, not a model: if v is a ternary relation then so is its twisted cyclic
    shift (w_{i+1} = v_i, w_0 = -v_{m-1}), because x^m = -1; that shift generates a
    group of order 2m acting freely in every case measured, so X_p is a multiple of
    2m and the "clustering" is orbit multiplicity, not genuine dependence."""
    A = [lam ** k for k in range(1, kmax + 1)]
    B = _blocked(lam, 2, kmax)
    nu = log(1 + lam) / 2.0
    nmax2 = int(nu + 12 * (nu ** 0.5) + 40)
    pn = pois_pmf(nu, nmax2)
    C = [sum(pn[r] * falling(3 ** r - 1, k) for r in range(nmax2 + 1))
         for k in range(1, kmax + 1)]
    D = _blocked(lam, 2 * m, kmax)
    return A, B, C, D


def moments(m, order, plist, label, kmax=5, show_models=True):
    Xs, lams = [], []
    for p in plist:
        x = order_elem(p, order)
        mult = [pow(x, i, p) for i in range(m)]
        Xs.append(count_ternary(m, mult, p, 0) - 1)
        lams.append((3 ** m - 1) / p)
    N = len(plist)
    mean_lam = sum(lams) / N
    print(f"\n  {label}: m={m}, {N} primes, lambda in "
          f"[{min(lams):.3g}, {max(lams):.3g}] (mean {mean_lam:.3g})")
    print(f"    X_p: mean {sum(Xs)/N:.3f}, max {max(Xs)}, "
          f"all even: {all(X % 2 == 0 for X in Xs)}, "
          f"zero at {sum(1 for X in Xs if X == 0)}/{N} primes")
    if show_models:
        div = 2 * m
        print(f"    orbit structure: X_p divisible by 2m = {div} at "
              f"{sum(1 for X in Xs if X % div == 0)}/{N} primes; "
              f"orbit counts Z = X/{div}: max {max(Xs)//div}, "
              f"mean {sum(Xs)/N/div:.4f} (lambda/2m = {mean_lam/div:.4f})")
        print(f"    {'k':>2} {'measured sum X^(k)':>22} {'A naive':>14} {'r':>6} "
              f"{'B +/- pair':>14} {'r':>6} {'C closure':>14} {'r':>6} "
              f"{'D orbit 2m':>16} {'r':>6}")
        for k in range(1, kmax + 1):
            meas = sum(falling(X, k) for X in Xs)
            pa = pb = pc = pd = 0.0
            for lam in lams:
                A, B, C, D = model_moments(lam, kmax, m)
                pa += A[k - 1]
                pb += B[k - 1]
                pc += C[k - 1]
                pd += D[k - 1]
            print(f"    {k:>2} {meas:>22,} {pa:>14,.1f} {meas/pa if pa else 0:>6.2f} "
                  f"{pb:>14,.1f} {meas/pb if pb else 0:>6.2f} "
                  f"{pc:>14,.1f} {meas/pc if pc else 0:>6.2f} "
                  f"{pd:>16,.1f} {meas/pd if pd else 0:>6.2f}")
    return Xs, lams


# ----------------------------------------------------------------- (c) anatomy


def rank_exact(vecs, m):
    """Exact rank over Q by fraction-free elimination."""
    rows = [[Fraction(z) for z in v] for v in vecs]
    r, c = 0, 0
    while r < len(rows) and c < m:
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            c += 1
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        rows[r] = [z / pv for z in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
        c += 1
    return r


def anatomy(m=16, lo=2_000_000, hi=2_600_000, top=10):
    order = 2 * m
    print("=" * 78)
    print(f"(c) WORST-PRIME ANATOMY at m={m} (mu_{order}) over p in [{lo:,}, {hi:,}]")
    print("=" * 78)
    plist = [p for p in range(lo + ((1 - lo) % order), hi, order) if is_prime(p)]
    print(f"  scanning {len(plist)} primes for X_p ...", flush=True)
    Xs = []
    for p in plist:
        x = order_elem(p, order)
        mult = [pow(x, i, p) for i in range(m)]
        Xs.append(count_ternary(m, mult, p, 0) - 1)
    idx = sorted(range(len(plist)), key=lambda i: -Xs[i])[:top]
    print(f"  X_p: mean {sum(Xs)/len(Xs):.3f}, max {max(Xs)}, "
          f"all even: {all(X % 2 == 0 for X in Xs)}")
    print()
    hdr = (f"{'p':>9} {'X':>5} {'orbits':>7} {'rank r':>7} {'X/(3^r-1)':>10} "
           f"{'X/2^r':>8} {'supp min':>9} {'supp mean':>10} {'wt floor':>9} "
           f"{'sum tern%':>10} {'closure%':>9} {'disjoint%':>10}")
    print(hdr)
    print("-" * len(hdr))
    print(f"  [wt floor = p^(2/m): the AM-GM height bound |N(alpha)| <= wt^(m/2) makes")
    print(f"   p | N(alpha) impossible below it, so relations CANNOT be sparse]")
    for i in idx:
        p = plist[i]
        x = order_elem(p, order)
        mult = [pow(x, j, p) for j in range(m)]
        vecs = [v for v in ternary_solutions(m, mult, p, 0) if any(v)]
        X = len(vecs)
        r = rank_exact(vecs, m)
        vs = set(vecs)
        closures = disj = npairs = 0
        for a in range(X):
            for b in range(a + 1, X):
                npairs += 1
                w = tuple(u + t for u, t in zip(vecs[a], vecs[b]))
                if any(w) and all(abs(z) <= 1 for z in w) and w in vs:
                    closures += 1
                if not any(u and t for u, t in zip(vecs[a], vecs[b])):
                    disj += 1
        supps = [sum(1 for z in v if z) for v in vecs]
        supp = sum(supps) / X
        # how often is the SUM of two relations even ternary (before asking if it is in L_p)?
        sumtern = 0
        for a in range(X):
            for b in range(a + 1, X):
                w = tuple(u + t for u, t in zip(vecs[a], vecs[b]))
                if any(w) and all(abs(z) <= 1 for z in w):
                    sumtern += 1
        floor = p ** (2.0 / m)
        print(f"{p:>9} {X:>5} {X//(2*m):>7} {r:>7} "
              f"{X/(3**r-1):>10.6f} {X/2**r:>8.4f} {min(supps):>9} {supp:>10.2f} "
              f"{floor:>9.2f} {100*sumtern/npairs if npairs else 0:>10.2f} "
              f"{100*closures/npairs if npairs else 0:>9.2f} "
              f"{100*disj/npairs if npairs else 0:>10.2f}")
    print()
    print("  READING: closure-saturated means X ~ 3^r - 1 (ratio ~ 1).  X ~ 2^r means")
    print("  the set is the +/-1 span of r disjoint generators with NO ternary sums")
    print("  surviving.  Scattered means neither.")
    print()
    print("  The AM-GM height bound, exactly: for v ternary and nonzero, sum_u |sigma_u(a)|^2")
    print("  = m * sum_i v_i^2 = m * wt(v) over the m embeddings, so |N(a)| <= wt(v)^(m/2).")
    print("  A relation needs p | N(a) with N(a) nonzero, hence wt(v) >= p^(2/m) AND")
    print("  p <= m^(m/2).  At m=8 the cap is 8^4 = 4096 < 3^8 - 1 = 6560, so m=8 is")
    print("  HEIGHT-limited (no relation can exist above p = 4096); at m=16 the cap is")
    print("  16^8 = 4.29e9 >> 3^16 - 1 = 4.30e7, so m=16 is COUNT-limited.  The crossover")
    print("  is m = 9 (3^m vs m^(m/2)).  The prize m=128 is count-limited by 2^245.")


def height():
    """The AM-GM height cap, stated and then checked exhaustively at m = 8.

    sum_u |sigma_u(alpha)|^2 = m * sum_i v_i^2 = m*wt(v) over the m embeddings (for 2m a
    power of two the cross terms cancel), so by AM-GM |N(alpha)| <= wt(v)^(m/2).  A
    relation needs p | N(alpha) with N(alpha) nonzero, hence wt(v) >= p^(2/m) and
    p <= m^(m/2).  When m^(m/2) < 3^m - 1 the HEIGHT binds before the COUNT does."""
    print("=" * 78)
    print("THE ARCHIMEDEAN HEIGHT CAP  |N(alpha)| <= wt(v)^(m/2)")
    print("=" * 78)
    print(f"  {'m':>4} {'ternary count 3^m-1':>22} {'height cap m^(m/2)':>22} {'regime':>16}")
    for m in (4, 8, 9, 10, 16, 32, 64, 128):
        cnt, cap = 3 ** m - 1, m ** (m // 2)
        print(f"  {m:>4} {float(cnt):>22.4g} {float(cap):>22.4g} "
              f"{'HEIGHT-limited' if cap < cnt else 'count-limited':>16}")
    print("  crossover at m = 9;  the prize (m = 128) is count-limited by 2^245.")
    print()
    print("  EXHAUSTIVE CHECK at m = 8: every prime = 1 mod 16 below the cap 4096.")
    hits, tot = [], 0
    for p_ in range(17, 4200, 16):
        if not is_prime(p_):
            continue
        tot += 1
        x = order_elem(p_, 16)
        mult = [pow(x, i, p_) for i in range(8)]
        n = count_ternary(8, mult, p_, 0) - 1
        if n:
            hits.append((p_, n, p_ ** 0.25))
    print(f"    scanned {tot} primes; X_p > 0 at {len(hits)} of them:")
    for (p_, n, fl) in hits:
        print(f"      p={p_:>5}  X={n:>4}  orbits={n//16:>3}  height floor p^(2/m)={fl:.2f}")
    print(f"    largest prime with any ternary relation: {hits[-1][0]}; "
          f"none above it, and none possible above 4096.")
    print(f"    => the m=8 sweep over [2000, 60000] is identically zero, and that is a")
    print(f"       THEOREM about heights, not an observation about repulsion.")


# ----------------------------------------------------------------- driver


def main():
    ap = argparse.ArgumentParser()
    for f in ("verify", "formula", "moments", "anatomy", "big", "height", "all"):
        ap.add_argument(f"--{f}", action="store_true")
    a = ap.parse_args()
    if a.verify or a.all:
        if not verify():
            sys.exit(1)
        print()
    if a.height or a.all:
        height()
        print()
    if a.formula or a.all:
        formula()
        print()
    if a.moments or a.all:
        print("=" * 78)
        print("(b)/(d) FACTORIAL MOMENTS vs lambda and vs m, against three models")
        print("=" * 78)
        moments(8, 16, primes_1_mod(16, 2_000, 60_000, 10 ** 9), "m=8, lambda sweep")
        for lam, lo in ((0.5, 86_093_440), (2.0, 21_523_360),
                        (18.0, 2_000_000), (50.0, 860_934)):
            pl = primes_1_mod(32, lo, lo * 2 + 1000, 40)
            moments(16, 32, pl, f"m=16, lambda ~ {lam}")
        print()
    if a.anatomy or a.all:
        anatomy()
        print()
    if a.big:
        print("=" * 78)
        print("(b) m = 32 (mu_64) by meet-in-the-middle, 3^16 = 43,046,721 sums per half")
        print("=" * 78)
        print("  Two regimes.  lambda ~ 2 is the briefed one, but at m = 32 the orbit rate")
        print("  is lambda/2m = 1/32, so ~30 primes buy under one orbit and the moments are")
        print("  pure noise -- reported anyway, as a null.  lambda ~ 64 puts the orbit rate")
        print("  at 1 per prime, which is where the model can actually be tested.")
        base2 = (3 ** 32 - 1) // 2
        base64 = (3 ** 32 - 1) // 64
        pl = primes_1_mod(64, base2, base2 + 600_000, 20)
        moments(32, 64, pl, "m=32, lambda ~ 2 (briefed; orbit rate 1/32)")
        pl = primes_1_mod(64, base64, base64 + 600_000, 30)
        moments(32, 64, pl, "m=32, lambda ~ 64 (orbit rate ~ 1)")
        print()


if __name__ == "__main__":
    main()
