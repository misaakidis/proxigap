#!/usr/bin/env python3
"""R135 (task #200) -- the Johnson-scheme round.

Adjudicates notes/lit_dark_kneser_directions.md.  AUDIT-199 is the previous round
and is INCORPORATED, not re-derived.

  1. THE KNESER IDENTIFICATION, tested rather than accepted.  Is the harith pair
     space the edge set of K(n,t)?  K(n,t) is the DISJOINTNESS relation, i.e. the
     SINGLE relation i = t of the Johnson scheme J(n,t).  The equal-syndrome pair
     relation is supported on i in [w+1, min(t, n-t)] (AUDIT-199's constant-weight
     code fact).  MEASURED: where do fibre pairs actually sit?
  2. THE LOVASZ NUMBER: chi(K(n,t)) = n - 2t + 2 = 2q + 2 at the prize -- verified,
     and placed under the totals/split triage.
  3. THE ONE CANDIDATE LEVERAGE ROUTE the naming offers, TESTED:
     Lambda_max <= chi(K(n,m)) * A(n, 2(w+1), m ; a_m = 0)
     -- pigeonhole over the 2q+2 intersecting colour classes, with the Delsarte LP
     re-run under the extra constraint a_m = 0.  Does it ever beat plain Delsarte?
  4. THE FOLD IS THE MAP BETWEEN THE TWO SCHEMES: on the Q-vacuum it is a bijection
     onto the (t/2)-subsets of Z/(n/2), i.e. onto the vertex set of R124's Johnson
     graph J(n/2, t/2), whose vertex count is R132's C(n/2, t/2).  Verified.
"""
import json, math, os, sys
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))


def C(a, b):
    if a < 0 or b < 0 or b > a:
        return 0
    return math.comb(a, b)


# ---------------------------------------------------------------- 1
print("=" * 78)
print("1. IS THE harith PAIR SPACE THE EDGE SET OF K(n,t)?  MEASURED.")
print("=" * 78)
print("  K(n,t): vertices = t-subsets, edges = DISJOINT pairs.  Disjoint means")
print("  |M \\ M'| = t exactly, which is the SINGLE relation i = t (the maximum)")
print("  of the Johnson scheme J(n,t).  AUDIT-199 established that fibre pairs")
print("  satisfy |M \\ M'| >= w+1, so they occupy relations [w+1, min(t, n-t)].")
print("  The question is whether they concentrate at i = t.  Exhaustive census:")
print()


def prim_root(p):
    f, t, d = set(), p - 1, 2
    while d * d <= t:
        while t % d == 0:
            f.add(d); t //= d
        d += 1
    if t > 1:
        f.add(t)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def fibre_relation_census(n, t, w, p):
    z = pow(prim_root(p), (p - 1) // n, p)
    dom = [pow(z, k, p) for k in range(n)]
    by_syn = {}
    for M in combinations(range(n), t):
        key = tuple(sum(pow(dom[x], j, p) for x in M) % p for j in range(1, w + 1))
        by_syn.setdefault(key, []).append(set(M))
    rel = Counter()
    lam = 0
    for members in by_syn.values():
        lam = max(lam, len(members))
        for A, B in combinations(members, 2):
            rel[t - len(A & B)] += 1
    return rel, lam, len(by_syn)


for (n, t, w, p) in ((16, 4, 2, 97), (16, 6, 2, 97), (16, 8, 3, 97),
                     (16, 8, 2, 193), (12, 4, 2, 97)):
    if 2 * t > n:
        continue
    rel, lam, nf = fibre_relation_census(n, t, w, p)
    tot = sum(rel.values())
    top = rel.get(t, 0)
    print(f"  n={n:3d} t={t} w={w} p={p:4d}: Lambda_max={lam:4d}, fibre pairs={tot:6d}")
    print(f"      relation histogram i -> count: {dict(sorted(rel.items()))}")
    print(f"      DISJOINT (i = t, i.e. Kneser edges): {top} of {tot} "
          f"= {100*top/max(tot,1):.2f}%")
print()
print("  VERDICT ON THE NAMING: K(n,t) is the DISJOINTNESS relation of J(n,t),")
print("  the single EXTREME relation.  The equal-syndrome pair relation is a")
print("  DIFFERENT subgraph of the same scheme, supported on [w+1, min(t,n-t)],")
print("  of which i = t is only the top.  'The harith pair space IS the edge set")
print("  of K(n,t)' is therefore NOT correct as stated.")
print()
print("  WHAT IS CORRECT, and it is the corpus's own object (MILE.PTE /")
print("  MILE.PTE.RIGID): every colliding pair decomposes UNIQUELY as a DISJOINT")
print("  PTE pair of size a plus a common part.  THE DISJOINT PTE PAIRS OF SIZE a")
print("  ARE EXACTLY THE KNESER EDGES OF K(n,a) THAT SURVIVE THE SYNDROME")
print("  CONDITION -- and a is the SYMMETRIC-DIFFERENCE HALF, not the weight t.")
print("  So the Kneser family K(n,a), a = w+1 .. floor(n/2), is the right home,")
print("  and the corpus has been computing inside it since MILE.PTE.CENSUS.")

# ---------------------------------------------------------------- 2
print()
print("=" * 78)
print("2. THE LOVASZ NUMBER AT THE PRIZE")
print("=" * 78)
n, t, q = 2 ** 20, 520192, 4096
print(f"  n = 2^20 = {n},  t = {t},  q = {q}")
print(f"  n - 2t     = {n - 2*t}   and 2q = {2*q}   equal: {n-2*t == 2*q}")
print(f"  chi(K(n,t)) = n - 2t + 2 = {n - 2*t + 2}   and 2q + 2 = {2*q + 2}   "
      f"equal: {n-2*t+2 == 2*q+2}")
print(f"  t = n/2 - q : {t == n//2 - q}   (the banked rate-1/2 identity)")
print("  So chi = 2q + 2 is EXACTLY the banked identity n - 2t = 2q, plus 2.")
print("  It is an INVARIANT OF THE WHOLE GRAPH -- a function of (n,t) alone,")
print("  with NO p, NO characters, NO arithmetic.  TOTAL-type by construction.")

# ---------------------------------------------------------------- 3
print()
print("=" * 78)
print("3. THE ONE CANDIDATE LEVERAGE ROUTE, TESTED ON THE AUDITED CELLS")
print("=" * 78)
print("  Lovasz's colouring partitions the t-subsets into chi = n-2m+2 classes,")
print("  each INTERSECTING (no two disjoint sets share a colour).  A fibre of")
print("  size L meets some class in >= L/chi members, and that sub-family is a")
print("  constant-weight code with the extra constraint a_m = 0 (no disjoint")
print("  pairs).  Hence   Lambda_max <= chi(K(n,m)) * A(n, 2(w+1), m ; a_m = 0).")
print("  DOES IT EVER BEAT PLAIN DELSARTE?  Re-run the LP with a_imax pinned to 0")
print("  where imax = m (the disjointness relation), and compare.")
print()


def scheme(n, m):
    imax = min(m, n - m)
    v = [C(m, i) * C(n - m, i) for i in range(imax + 1)]
    mu = [C(n, k) - (C(n, k - 1) if k >= 1 else 0) for k in range(imax + 1)]

    def eb(k, i):
        return sum((-1) ** j * C(i, j) * C(m - i, k - j) * C(n - m - i, k - j)
                   for j in range(k + 1))
    Q = {(k, i): F(mu[k] * eb(i, k), v[i])
         for k in range(imax + 1) for i in range(imax + 1)}
    return imax, v, mu, Q


def delsarte(n, m, d, forbid=()):
    imax, v, mu, Q = scheme(n, m)
    if d > imax:
        return 1.0
    idx = [i for i in range(d, imax + 1) if i not in forbid]
    if not idx:
        return 1.0
    ks = list(range(1, imax + 1))
    A_ub = np.array([[-float(Q[(k, i)]) for i in idx] for k in ks])
    b_ub = np.array([float(mu[k]) for k in ks])
    r = linprog(c=[-1.0] * len(idx), A_ub=A_ub, b_ub=b_ub,
                bounds=[(0, None)] * len(idx), method="highs")
    return 1.0 + (-r.fun if r.success else float("inf"))


src = json.load(open(os.path.join(HERE, "delsarte_dual_certificates.json")))
wins = tested = 0
rows = []
for r in src:
    n_, m_, w_, d_ = r["n"], r["m"], r["w"], r["d"]
    if 2 * m_ > n_:
        continue                                  # K(n,m) has no edges
    chi = n_ - 2 * m_ + 2
    imax = min(m_, n_ - m_)
    plain = delsarte(n_, m_, d_)
    restricted = delsarte(n_, m_, d_, forbid=(imax,))
    kneser = chi * restricted
    tested += 1
    if kneser < plain - 1e-9:
        wins += 1
    rows.append((n_, m_, w_, chi, plain, restricted, kneser, r["lam"]))
print(f"  {'n':>4} {'m':>3} {'w':>3} {'chi':>5} {'plain LP':>12} "
      f"{'LP|a_m=0':>12} {'chi * that':>14} {'truth':>7}")
for row in rows[:6] + rows[-10:]:
    n_, m_, w_, chi, pl, re_, kn, lam = row
    print(f"  {n_:>4} {m_:>3} {w_:>3} {chi:>5} {pl:>12.4g} {re_:>12.4g} "
          f"{kn:>14.4g} {lam:>7}")
print(f"\n  cells tested (2m <= n): {tested}")
print(f"  cells where the KNESER-COLOURING bound beats plain Delsarte: {wins}")
ratios = sorted(kn / pl for (_, _, _, _, pl, _, kn, _) in rows)
print(f"  ratio (Kneser bound / plain Delsarte): min {ratios[0]:.2f}, "
      f"median {ratios[len(ratios)//2]:.2f}, max {ratios[-1]:.2f}")
print("  => THE COLOURING COSTS A FACTOR chi AND BUYS ONE RELATION.  At the")
print("     prize that trade is chi = 8194 against forbidding relation t alone,")
print("     out of t - w relations.  THE NAMING HAS NO LEVERAGE.")

# ---------------------------------------------------------------- 4
print()
print("=" * 78)
print("4. THE FOLD IS THE MAP BETWEEN THE TWO SCHEMES")
print("=" * 78)
print("  R132: the Q-vacuum is the sigma-INVARIANT t-subsets, counted C(n/2,t/2).")
print("  R124: the vacuum manifold's connectivity under pair swaps is the JOHNSON")
print("  GRAPH J(n/2, t/2).  CLAIM: those are the same statement, because the")
print("  FOLD restricted to the vacuum is a BIJECTION onto the (t/2)-subsets of")
print("  Z/(n/2) -- i.e. onto the VERTEX SET of J(n/2, t/2).  Verified:")
for (n_, t_) in ((8, 4), (16, 8), (16, 6), (16, 4), (32, 12)):
    h = n_ // 2
    vac = [M for M in combinations(range(n_), t_)
           if all(((x + h) % n_) in set(M) for x in M)]
    imgs = {tuple(sorted({x % h for x in M})) for M in vac}
    halves = set(combinations(range(h), t_ // 2)) if t_ % 2 == 0 else set()
    print(f"    n={n_:3d} t={t_:3d}: |Q-vacuum| = {len(vac):5d} = C({h},{t_//2}) = "
          f"{C(h, t_//2):5d}   fold image = ALL ({t_//2})-subsets of Z/{h}: "
          f"{imgs == halves}  (injective: {len(imgs) == len(vac)})")
print("  => ONE STRUCTURE, TWO SCHEMES, AND THE FOLD IS THE MAP.  J(n,t) holds")
print("     the pair space and the Delsarte machinery; J(n/2,t/2) holds the")
print("     vacuum manifold; and the fold carries the second out of the first.")
print("     THE TWO ARE NOT ONE SCHEME -- they are two members of one family,")
print("     related by the corpus's own central operator.")

# ---------------------------------------------------------------- 5
print()
print("=" * 78)
print("5. THE BORSUK-ULAM PRECONDITION TEST -- AND THE ONE HYPOTHESIS WE VIOLATE")
print("=" * 78)
print("  Lovasz's proof needs: a SPHERE S^d, CONTINUOUS maps, and the FREE")
print("  antipodal Z/2 action x -> -x.  Our antipode is sigma: translation by")
print("  n/2 on Z/n, acting on t-subsets by M -> M + n/2.  Finite, no topology,")
print("  no continuity -- and, decisively, NOT FREE:")
for (n_, t_) in ((8, 4), (16, 8), (16, 6), (16, 4), (16, 5), (32, 12)):
    fixed = [M for M in combinations(range(n_), t_)
             if {(x + n_ // 2) % n_ for x in M} == set(M)]
    pred = C(n_ // 2, t_ // 2) if t_ % 2 == 0 else 0
    print(f"    n={n_:3d} t={t_:3d}: sigma-FIXED t-subsets = {len(fixed):5d}  "
          f"= C(n/2,t/2) = {pred:5d}  ({len(fixed)==pred})  "
          f"free action: {len(fixed)==0}")
print("  THE FIXED SET OF OUR ANTIPODE IS EXACTLY THE Q-VACUUM (R132), of size")
print("  C(n/2, t/2) -- so the single hypothesis Borsuk-Ulam most needs, FREENESS,")
print("  is the one the crystal most conspicuously violates, and the violation is")
print("  a BANKED OBJECT.  At the prize t = 520192 is even, so the fixed set has")
print("  C(2^19, 260096) elements, about 2^524255.  The action is maximally")
print("  non-free.  THE TOPOLOGICAL PROOF DOES NOT TRANSPORT; ONLY THE NUMBER DOES.")

# ---------------------------------------------------------------- 6
print()
print("=" * 78)
print("6. SCOPING: THE LEVERAGE TEST NEEDS ONLY THE ELEMENTARY HALF OF LOVASZ")
print("=" * 78)
print("  chi <= n-2t+2 is an EXPLICIT COLOURING and needs no topology:")
print("    colour A by  c(A) = min( min(A), n-2t+2 ).")
print("    If c(A) = c(B) = j < n-2t+2 then min A = min B = j, so j in A cap B.")
print("    If c(A) = c(B) = r := n-2t+2 then A, B are contained in {r,...,n},")
print("    which has n-r+1 = 2t-1 < 2t elements, so A and B must meet.")
print("  Either way no colour class contains a disjoint pair.  VERIFIED:")
for (n_, t_) in ((8, 3), (10, 4), (12, 4), (14, 5), (16, 6)):
    r = n_ - 2 * t_ + 2
    col = {}
    for A in combinations(range(1, n_ + 1), t_):
        col.setdefault(min(min(A), r), []).append(set(A))
    bad = sum(1 for cls in col.values() for X, Y in combinations(cls, 2)
              if not (X & Y))
    print(f"    n={n_:3d} t={t_:2d}: chi_upper = {r:3d}, classes used = "
          f"{len(col):3d}, disjoint pairs inside a class = {bad}")
print("  SO THE ROUND'S NEGATIVE (no leverage) DOES NOT REST ON THE UNSCANNED")
print("  LOVASZ THEOREM: it uses only the elementary upper bound.  Lovasz's")
print("  contribution is the matching LOWER bound -- the Borsuk-Ulam half -- and")
print("  that half is exactly the one whose transport is killed in section 5.")
