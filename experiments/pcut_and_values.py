#!/usr/bin/env python3
"""B1 P-CUT and B2 VALUES -- notes/exactly_the_cut_walls_lever.md section 5.

B1  the identity's bookkeeping at q = 2, then sporadic level-0 valuations at larger
    windows.  PRE-REGISTERED: the valuation equals the number of ODD rows in the window
    (q/2 for even q), with zero spread.
B2  the out-of-window odd-row value distribution for sporadic pairs, against the
    unconditioned null and against a conditional null.

Pairs, classifier and the level norm are PORTED from experiments/r159_level_valuation_
signature.py (validated: 168 block / 4520 sporadic at n=16, t=6, q=2, p=97).  Counting law
active: lens on family B, no route claim, no interpretation beyond the tables.

  python3 pcut_and_values.py > pcut_and_values_out.txt
"""

import math
import random
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations

# ------------------------------------------------------------------ ported from R159


def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d)
            t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def period(delta, n):
    for d in sorted(x for x in range(1, n + 1) if n % x == 0):
        if all(delta[(x + d) % n] == delta[x] for x in range(n)):
            return d
    return n


def norm_level(a):
    """N_{Q(zeta_m)/Q}(sum a_y zeta^y), m = len(a) a 2-power, exact."""
    m = len(a)
    if m == 1:
        return a[0]
    d = m // 2
    red = [0] * d
    for y, coef in enumerate(a):
        red[y % d] += coef * (-1 if (y // d) % 2 else 1)
    Mx = [[0] * d for _ in range(d)]
    for j in range(d):
        for i in range(d):
            k = i + j
            Mx[k % d][j] += red[i] * (-1 if (k // d) % 2 else 1)
    A = [[Fraction(x) for x in row] for row in Mx]
    det = Fraction(1)
    for col in range(d):
        piv = next((r for r in range(col, d) if A[r][col] != 0), None)
        if piv is None:
            return 0
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        det *= A[col][col]
        inv = A[col][col]
        for r in range(col + 1, d):
            if A[r][col]:
                f = A[r][col] / inv
                for cc in range(col, d):
                    A[r][cc] -= f * A[col][cc]
    assert det.denominator == 1
    return int(det)


def vp(x, p):
    if x == 0:
        return None
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def rows(delta, n, z, p, idx):
    return [sum(delta[x] * pow(z, (r * x) % n, p) for x in range(n)) % p for r in idx]


def colliding_pairs(n, t, q, p):
    """R159's protocol: all pairs inside a fibre of the q-row syndrome."""
    z = pow(prim_root(p), (p - 1) // n, p)
    fib = defaultdict(list)
    for M in combinations(range(n), t):
        fib[tuple(sum(pow(z, (j * x) % n, p) for x in M) % p for j in range(1, q + 1))].append(M)
    for mem in fib.values():
        for i in range(len(mem)):
            for j in range(i + 1, len(mem)):
                A, B = set(mem[i]), set(mem[j])
                delta = [(1 if x in A else 0) - (1 if x in B else 0) for x in range(n)]
                yield ("BLOCK" if period(delta, n) < n else "SPORADIC"), delta


def colliding_differences(n, smax, q, p):
    """Disjoint (A,B), |A|=|B|=s<=smax, matching q-row syndromes."""
    z = pow(prim_root(p), (p - 1) // n, p)
    for s in range(1, smax + 1):
        buckets = defaultdict(list)
        for A in combinations(range(n), s):
            buckets[tuple(sum(pow(z, (j * x) % n, p) for x in A) % p
                          for j in range(1, q + 1))].append(A)
        for mem in buckets.values():
            for i in range(len(mem)):
                sa = set(mem[i])
                for j in range(i + 1, len(mem)):
                    sb = set(mem[j])
                    if sa & sb:
                        continue
                    delta = [(1 if x in sa else 0) - (1 if x in sb else 0) for x in range(n)]
                    yield ("BLOCK" if period(delta, n) < n else "SPORADIC"), delta


def banner(s):
    print("=" * 78)
    print(s)
    print("=" * 78)


CHI_BINS = 16
CHI_CRIT_15 = 24.996


def chisq_uniform(values, p, bins=CHI_BINS):
    """Chi-square of values against uniform on F_p^* (0 is excluded and counted separately)."""
    nz = [v for v in values if v]
    if not nz:
        return 0, 0.0, len(values)
    cnt = [0] * bins
    for v in nz:
        cnt[min(((v - 1) * bins) // (p - 1), bins - 1)] += 1
    e = len(nz) / bins
    return len(nz), sum((c - e) ** 2 / e for c in cnt), len(values) - len(nz)


# ================================================================= A. bookkeeping

banner("A.  THE IDENTITY'S BOOKKEEPING, CHECKED AT q = 2 BEFORE ANYTHING ELSE")
print("  The identity: v_p(N_0) = sum over ODD rows r of v_p(g(zeta^r)), since")
print("  N_0 = Res(Phi_n, A_0) = prod over r in (Z/n)* of A_0(zeta^r) and (Z/n)* is exactly")
print("  the odd residues.  Computed two ways per pair and compared:")
print("    LHS  v_p of the exact integer norm (R159's determinant on Z[x]/(x^{n/2}+1));")
print("    RHS  the number of odd rows whose F_p value vanishes -- which equals the sum of")
print("         per-row orders ONLY IF every vanishing row is first order.  Equality of the")
print("         two columns over the whole census is therefore the first-order test.")
for (n, t, q, p) in ((16, 6, 2, 97), (16, 8, 2, 97), (16, 6, 2, 193)):
    z = pow(prim_root(p), (p - 1) // n, p)
    odd = [r for r in range(1, n, 2)]
    agree = disagree = 0
    hist = Counter()
    zero_norm = 0
    for kind, delta in colliding_pairs(n, t, q, p):
        if kind != "SPORADIC":
            continue
        N0 = norm_level(delta)
        if N0 == 0:
            zero_norm += 1
            continue
        lhs = vp(N0, p)
        rhs = sum(1 for v in rows(delta, n, z, p, odd) if v == 0)
        hist[(lhs, rhs)] += 1
        agree += lhs == rhs
        disagree += lhs != rhs
    print(f"    n={n} t={t} q={q} p={p}: sporadic pairs {agree + disagree} "
          f"(+{zero_norm} with norm 0); (v_p(N_0), #vanishing odd rows) = "
          f"{dict(sorted(hist.items()))}")
    print(f"      -> identity holds for {agree}, fails for {disagree}"
          f"{'  [FIRST ORDER CONFIRMED]' if disagree == 0 else '  [MISMATCH]'}")
print()

# ===================================================================== B1. P-CUT

banner("B1.  P-CUT -- sporadic level-0 valuation against the window")
print("  PRE-REGISTERED PREDICTION (from the identity, before running): the valuation")
print("  equals the NUMBER OF ODD ROWS IN THE WINDOW, i.e. ceil(q/2) -- q/2 for even q --")
print("  with zero spread.  Below it would mean the window's odd rows are not independent")
print("  conditions; above it would mean surplus or higher-order vanishing.")
print()
print("  FEASIBILITY, STATED HONESTLY.  An exhaustive census needs #differences >> p^q.")
print("  At n = 16 the disjoint differences number ~2.6e6 and the smallest admissible prime")
print("  is p = 17 (16 | p-1), so p^q is 289, 4913, 83521, 1.4e6, 2.4e7 for q = 2..6:")
print("  q <= 5 is exhaustively testable, q = 6 is already marginal and q = 8 (p^8 = 7e9)")
print("  is OUT OF REACH by census at any admissible cell (n = 32 forces p >= 97, giving")
print("  p^8 = 7.8e15).  So the commissioned q = 8 point is NOT delivered; instead the")
print("  prediction is tested at q = 2, 3, 4, 5, which varies the odd-row count 1, 2, 2, 3")
print("  and is the same law under a stronger test than q = 4 alone.")
print()
n, p = 16, 17
z = pow(prim_root(p), (p - 1) // n, p)
odd = [r for r in range(1, n, 2)]
print(f"  cell n = {n}, p = {p} (admissible: {n} | {p - 1}); exhaustive over disjoint")
print(f"  differences with |A| = |B| = s, all s.")
print(f"  {'q':>3} {'odd rows in window':>19} {'sporadic':>9} {'block':>6} "
      f"{'valuation histogram':>34} {'verdict':>9}")
pcut = []
diag = defaultdict(Counter)
surplus = Counter()
for q in (2, 3, 4, 5):
    in_odd = [r for r in range(1, q + 1) if r % 2 == 1]
    hist = Counter()
    nb = 0
    zero_norm = 0
    for kind, delta in colliding_differences(n, n // 2, q, p):
        if kind == "BLOCK":
            nb += 1
            continue
        N0 = norm_level(delta)
        if N0 == 0:
            zero_norm += 1
            continue
        val = vp(N0, p)
        hist[val] += 1
        nvan = sum(1 for v in rows(delta, n, z, p, odd) if v == 0)
        diag[q][(val, nvan)] += 1
        surplus[q] += nvan - len(in_odd)
    ns = sum(hist.values())
    ok = set(hist) == {len(in_odd)} if hist else None
    pcut.append((q, len(in_odd), ns, nb, dict(sorted(hist.items())), ok, zero_norm))
    print(f"  {q:>3} {len(in_odd):>19} {ns:>9} {nb:>6} "
          f"{str(dict(sorted(hist.items()))):>34} "
          f"{'HIT' if ok else ('MISS' if hist else 'no data'):>9}")
print()
print("  THE DIAGNOSTIC: (v_p(N_0), number of odd rows that actually vanish) per window --")
print("  if these two always agree, the identity holds and any spread is SURPLUS VANISHING,")
print("  not a failure of the bookkeeping:")
for q in (2, 3, 4, 5):
    if diag[q]:
        bad = sum(c for (a, b), c in diag[q].items() if a != b)
        print(f"    q = {q}: {dict(sorted(diag[q].items()))}   mismatches {bad}; "
              f"total surplus vanishing rows {surplus[q]}")
print()
print("  (norm-0 sporadic differences excluded from the histogram: "
      f"{[c[6] for c in pcut]} at q = 2,3,4,5 -- a zero norm means char-0 vanishing, which")
print("   is the block condition on the norm side and carries no p-valuation.)")
print()

# ==================================================================== B2. VALUES

banner("B2.  VALUES -- the out-of-window odd rows")
print("  For each sporadic pair, the values g(zeta^r) in F_p at odd rows OUTSIDE the")
print("  window (r odd, r > q).  Uniformity statistic: chi-square over 16 equal bins of")
print("  F_p^*, 15 d.o.f., 95% critical value 24.996.  Zero values are counted separately")
print("  as SURPLUS VANISHING (R177 measured none).")
print()
print("  ON THE CONDITIONAL NULL, STATED HONESTLY.  The conditional null asked for is")
print("  'random pairs conditioned on in-window vanishing'.  At these cells that set IS")
print("  the enumerated population: block + sporadic is exactly the set of differences with")
print("  in-window vanishing, and the census is exhaustive.  So a rejection-sampled")
print("  conditional null cannot discriminate -- it samples the very population being")
print("  measured.  The cost is also reported below (acceptance rate p^-q).  The two")
print("  references that DO discriminate are (i) the unconditioned matched null and")
print("  (ii) exact uniformity on F_p^*, and both are reported.")
print()
CELLS = [("full pairs", 16, 6, 2, 97, None), ("full pairs", 16, 8, 2, 97, None),
         ("differences s<=5", 32, 8, 2, 193, 5)]
for label, n, t, q, p, smax in CELLS:
    z = pow(prim_root(p), (p - 1) // n, p)
    out_odd = [r for r in range(1, n, 2) if r > q]
    src = (colliding_pairs(n, t, q, p) if smax is None
           else colliding_differences(n, smax, q, p))
    vals, npairs, nblock, sizes = [], 0, 0, Counter()
    seen, dvals = set(), []
    for kind, delta in src:
        if kind == "BLOCK":
            nblock += 1
            continue
        npairs += 1
        sizes[sum(1 for x in delta if x > 0)] += 1
        rr = rows(delta, n, z, p, out_odd)
        vals += rr
        key = tuple(delta)
        if key not in seen:
            seen.add(key)
            dvals += rr
    m, chi, zeros = chisq_uniform(vals, p)
    dm, dchi, dzeros = chisq_uniform(dvals, p)
    print(f"  CELL n={n} t={t} q={q} p={p} ({label}): {npairs} sporadic, {nblock} block")
    print(f"    out-of-window odd rows per pair: {len(out_odd)}; values collected {len(vals)}")
    print(f"    SURPLUS VANISHING (value 0 outside the window): {zeros} of {len(vals)}"
          f"{'  [none -- reproduces R177]' if zeros == 0 else ''}")
    print(f"    chi-square vs uniform, ALL pair instances ({len(vals)} values): {chi:.2f}")
    print(f"      -- CONFOUNDED: the census repeats differences (only {len(seen)} distinct "
          f"differences among {npairs} pairs), so these values are not independent.")
    print(f"    chi-square vs uniform, DISTINCT differences ({dm} values from {len(seen)}): "
          f"{dchi:.2f} on 15 d.o.f. (95% critical 24.996) -> "
          f"{'consistent with uniform' if dchi < CHI_CRIT_15 else 'deviates'}"
          f"   [surplus zeros among them: {dzeros}]")
    print(f"      (even here the {len(out_odd)} values of one difference are not mutually "
          f"independent, so the statistic is descriptive, not a calibrated test.)")
    # unconditioned matched null
    rng = random.Random(0xB2 ^ n ^ t ^ p)
    pool = [s_ for s_, c in sizes.items() for _ in range(c)]
    nvals = []
    for _ in range(min(4000, 4000)):
        s_ = rng.choice(pool)
        pts = rng.sample(range(n), 2 * s_)
        delta = [0] * n
        for x in pts[:s_]:
            delta[x] = 1
        for x in pts[s_:]:
            delta[x] = -1
        nvals += rows(delta, n, z, p, out_odd)
    nm, nchi, nzeros = chisq_uniform(nvals, p)
    print(f"    unconditioned matched null ({nm} values): chi-square {nchi:.2f}, "
          f"zeros {nzeros}")
    # conditional null: rejection sampling, cost reported
    trials, hits = 200000, 0
    for _ in range(trials):
        s_ = rng.choice(pool)
        pts = rng.sample(range(n), 2 * s_)
        delta = [0] * n
        for x in pts[:s_]:
            delta[x] = 1
        for x in pts[s_:]:
            delta[x] = -1
        if all(v == 0 for v in rows(delta, n, z, p, range(1, q + 1))):
            hits += 1
    print(f"    conditional null by rejection: {hits} accepted in {trials} trials "
          f"(acceptance {hits / trials:.2e}, expected ~p^-q = {p ** -q:.2e}); accepted")
    print(f"      samples are members of the enumerated population above, so this null "
          f"coincides with the measurement by construction.")
    print()

banner("SUMMARY")
print("  A. first-order bookkeeping: see the agree/fail columns above.")
print("  B1 P-CUT verdict per window:")
for q, k, ns, nb, hist, ok, zn in pcut:
    print(f"     q = {q}: predicted valuation {k} (odd rows in window), measured {hist} "
          f"over {ns} sporadic differences -> {'HIT' if ok else 'MISS'}")
print("  B2: surplus vanishing and uniformity as tabulated; no interpretation.")
print("  Counting law: lens on family B; R184 adjudicates.")
