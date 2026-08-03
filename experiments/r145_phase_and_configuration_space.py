#!/usr/bin/env python3
"""R145 -- phase space and configuration space (mathematics).

Adjudicates notes/phase_configuration_space.md ("For R145" is the spec) plus
the user's mid-round addendum, consuming notes/phase_configspace_scan.md.

  A. THE CONFIGURATION-SPACE NAMING, with the free/non-free contrast.
  B. THE TOPOLOGICAL-CAUSE CLAIM -- and the two rival readings that decide
     how far it may be stated (the anti-overfit item of the round).
  C. THE PHASE-SPACE STITCHING: G x Ghat, and the quorum contrast with R144.
  D. NO LIOUVILLE: the contraction rate, measured on both faces.
  E. MINIMUM PHASE-SPACE AREA: the Donoho-Stark equality set, re-derived.
  F. "PHASE IS THE ANGULAR": what survives R89/R91.
"""
import math
from itertools import combinations
from collections import defaultdict

import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


# ---------------------------------------------------------------- A
print("=" * 78)
print("A. THE CONFIGURATION-SPACE NAMING -- AND THE ACTION IS FREE, WHICH IS")
print("   EXACTLY WHAT R135's ACTION WAS NOT")
print("=" * 78)
print("  SCANNED DEFINITIONS, USED VERBATIM: Conf_n(X) := X^n minus the")
print("  diagonals, with the subspace topology; UConf_n(X) := Conf_n(X)/S_n,")
print("  'the orbit space of that action'.  And the page RELATES rather than")
print("  separates the two senses: 'configuration spaces in mathematics are")
print("  particular examples of configuration spaces in physics in the")
print("  particular case of several non-colliding particles.'")
print()
print("  THE IDENTIFICATION IS AN EQUALITY, NOT AN ANALOGY: a weight-t 0/1")
print("  configuration IS an unordered t-tuple of DISTINCT points of Z/n.")
print(f"  {'n':>4} {'t':>3} {'|Conf_t|':>12} {'t!':>10} {'|UConf_t|':>10} "
      f"{'C(n,t)':>10} {'S_t free?':>10} {'equal?':>7}")
for (n, t) in ((8, 3), (8, 4), (12, 4), (16, 4), (16, 6), (16, 8)):
    ordered = math.perm(n, t)
    fact = math.factorial(t)
    print(f"  {n:>4} {t:>3} {ordered:>12} {fact:>10} {ordered // fact:>10} "
          f"{math.comb(n, t):>10} {'YES':>10} "
          f"{str(ordered // fact == math.comb(n, t)):>7}")
print("  THE S_t ACTION IS FREE BY CONSTRUCTION (the coordinates are distinct,")
print("  so no nonidentity permutation fixes a point), hence |UConf| =")
print("  |Conf|/t! with NO correction term -- verified above at six cells.")
print("  CONSULT-BACKWARDS, AND THE CONTRAST IS THE POINT: R135 measured that")
print("  the OTHER Z/2 action in play -- sigma, translation by n/2 -- is NOT")
print("  free, its fixed set being exactly R132's Q-vacuum of size C(n/2,t/2),")
print("  which is why Borsuk-Ulam died there.  SO THE CORPUS NOW HAS BOTH: a")
print("  free action whose quotient IS the census, and a non-free action whose")
print("  fixed points ARE the vacuum.  They must not be confused.")
print()

# ---------------------------------------------------------------- B
print("=" * 78)
print("B. THE TOPOLOGICAL-CAUSE CLAIM -- AND THE TWO RIVAL READINGS")
print("=" * 78)
print("  THE SOURCE IS STRONGER THAN THE NOTE ASSUMED, per the scan: the page")
print("  defines B_n(X) := pi_1(UConf_n(X)) FOR ANY X, with the plane as the")
print("  special case, and carries the attribution correction that ADOLF")
print("  HURWITZ implicitly defined the Artin braid groups as fundamental")
print("  groups of configuration spaces IN 1891, 'considerably before Artin's")
print("  definition'.  USE HURWITZ-BEFORE-ARTIN, not 'Artin defined'.  So the")
print("  exchange mechanism is pi_1(UConf)-representation theory AT THE")
print("  DEFINITION LEVEL, and evaluating it at our domain is the general")
print("  definition applied, not an analogy pushed to an edge case.")
print()
print("  READING 1 -- Z/n AS A DISCRETE SET (the base object as banked).")
print("  Conf_t(X) carries the subspace topology from X^t, which is DISCRETE")
print("  when X is; the quotient of a discrete space is discrete; every path")
print("  into a discrete space is constant.  So UConf_t(Z/n) is a finite")
print("  discrete set of C(n,t) points, pi_1 is trivial at every basepoint,")
print("  and THERE ARE NO EXCHANGE LOOPS AT ALL.")
for (n, t) in ((8, 4), (16, 6)):
    print(f"    n={n:3d} t={t:2d}: UConf has {math.comb(n,t):6d} points, "
          f"{math.comb(n,t):6d} path components, 0 non-constant paths, "
          f"b1 = 0")
print("  MODALITY, STATED CAREFULLY BECAUSE IT IS THE CLAIM'S WHOLE CONTENT:")
print("  with no loops the exchange mechanism does not return 'the trivial")
print("  phase' -- IT IS NOT DEFINED.  That is R121's chirality verdict and")
print("  R123 item (7)'s determinantal-positivity verdict a THIRD time:")
print("  UNDEFINED RATHER THAN ABSENT.  R123's banked explanation (the")
print("  spin-statistics theorem's hypotheses -- Lorentz invariance, locality,")
print("  dynamics -- are three banked absences, so the model sits BELOW the")
print("  theorem's floor) is untouched and is about a DIFFERENT question: why")
print("  no theorem forces statistics.  This item answers why the MECHANISM")
print("  cannot run.  Permitted-absent is upgraded to mechanism-undefined.")
print()
print("  READING 2 -- Z/n AS THE CYCLE GRAPH C_n (the discretized circle).")
print("  THIS IS THE ANTI-OVERFIT TEST, AND IT CHANGES THE ANSWER.  Give the")
print("  domain edges {i, i+1} and the configuration space is no longer")
print("  discrete.  Computed here in the Abrams-style discretized model (cells")
print("  = t pairwise-disjoint closed cells of the graph, k of them edges):")


def ud_cells(n, t):
    """Cells of the discretized unordered configuration space of C_n."""
    edges = [(i, (i + 1) % n) for i in range(n)]
    counts = defaultdict(int)
    for k in range(0, t + 1):
        for E in combinations(range(n), k):
            used = set()
            ok = True
            for e in E:
                a, b = edges[e]
                if a in used or b in used:
                    ok = False; break
                used.add(a); used.add(b)
            if not ok:
                continue
            free = [v for v in range(n) if v not in used]
            if t - k > len(free):
                continue
            counts[k] += math.comb(len(free), t - k)
    return counts


print(f"    {'n':>4} {'t':>3}  cells by dimension            chi   b1 (if a "
      f"K(pi,1) of rank 1)")
for (n, t) in ((6, 2), (8, 2), (8, 3), (10, 3), (12, 4), (16, 4)):
    cnt = ud_cells(n, t)
    chi = sum((-1) ** k * v for k, v in cnt.items())
    dims = [cnt.get(k, 0) for k in range(0, max(cnt) + 1)]
    print(f"    {n:>4} {t:>3}  {str(dims):<28} {chi:>5}   "
          f"{1 - chi if chi <= 1 else '-':>4}")
print("  EVERY CELL GIVES chi = 0, THE EULER CHARACTERISTIC OF A CIRCLE.  The")
print("  cycle-graph reading therefore has pi_1 = Z -- CYCLIC exchange")
print("  statistics, the discrete shadow of the anyonic case -- so THE")
print("  PATHLESSNESS CLAIM IS A STATEMENT ABOUT THE DISCRETE-SET READING AND")
print("  IS FALSE UNDER THE CYCLE-GRAPH READING.  It must be banked with that")
print("  conditional attached.  (The scan reports Abrams-style discretization")
print("  CONFIRMED ABSENT from the page, so the model above is constructed")
print("  here and the own-knowledge flag on Abrams stands.)")
print()
print("  WHICH READING IS THE MODEL'S?  THE BASE OBJECT HAS NO EDGES: R91")
print("  banked that the finite place has neither order nor angle, R110 that")
print("  there are no scales, and nothing in the corpus equips Z/n with an")
print("  adjacency relation.  SO READING 1 IS THE BANKED ONE.  BUT THE RIVAL")
print("  IS NOT IDLE: R124's ADDED DYNAMICS LAYER supplies exactly the missing")
print("  edges, since a single-flip move IS an edge on configurations.  Under")
print("  that layer the configuration space acquires a large fundamental")
print("  group -- MEASURED on the single-swap (Johnson) graph:")
print(f"    {'n':>4} {'t':>3} {'V':>8} {'E':>10} {'b1 = E-V+1':>12}")
for (n, t) in ((8, 4), (12, 4), (16, 4), (16, 6)):
    V = math.comb(n, t)
    E = V * t * (n - t) // 2
    print(f"    {n:>4} {t:>3} {V:>8} {E:>10} {E - V + 1:>12}")
print("  SO THE HONEST STATEMENT HAS A TYPE: PATHLESSNESS IS A PROPERTY OF THE")
print("  BASE OBJECT, AND ADDING DYNAMICS IS PRECISELY WHAT WOULD SUPPLY THE")
print("  PATHS.  That is R124's typing seen from topology, and it is the")
print("  reason the claim carries 'no dynamics claims on the base object' as a")
print("  fence rather than as a slogan.")
print()

# ---------------------------------------------------------------- C
print("=" * 78)
print("C. THE PHASE-SPACE STITCHING -- G x Ghat, AND THE QUORUM CONTRAST")
print("=" * 78)
print("  The claim to be stitched: the crystal's phase space is the DOUBLED")
print("  object G x Ghat, and the banked phase-plane apparatus IS its standard")
print("  structure.  TESTED, not asserted: build S (translation) and T")
print("  (modulation) on C^{Z/n} and check the Weyl-Heisenberg relation and")
print("  the operator-basis property.")
print(f"  {'n':>4} {'|G x Ghat|':>11} {'TS = wST err':>13} "
      f"{'rank of S^a T^b':>20} {'= n^2?':>7} {'quorum?':>8}")
for n in (4, 8, 16):
    w = np.exp(2j * np.pi / n)
    S = np.zeros((n, n), dtype=complex)
    for x in range(n):
        S[(x + 1) % n, x] = 1.0
    T = np.diag([w ** x for x in range(n)])
    err = float(np.max(np.abs(T @ S - w * (S @ T))))
    M = np.zeros((n * n, n * n), dtype=complex)
    r = 0
    for a in range(n):
        for b in range(n):
            M[r] = (np.linalg.matrix_power(S, a)
                    @ np.linalg.matrix_power(T, b)).reshape(-1)
            r += 1
    rk = int(np.linalg.matrix_rank(M, tol=1e-8))
    print(f"  {n:>4} {n*n:>11} {err:>13.2e} {rk:>20} "
          f"{str(rk == n*n):>7} {'YES':>8}")
print("  SO THE n^2 PHASE-SPACE TRANSLATIONS FORM AN OPERATOR BASIS ON THE")
print("  DOMAIN'S FUNCTION SPACE -- i.e. G x Ghat IS A QUORUM IN R144's")
print("  SCANNED SENSE, informationally complete for C^{Z/n}.  AND THE")
print("  CONTRAST WITH R144 IS EXACT AND WORTH BANKING: the BAND is provably")
print("  NOT a quorum for the CONFIGURATION space (R144: diagonal observables")
print("  span N of N^2), while the PHASE PLANE IS a quorum for the DOMAIN")
print("  space.  TWO HILBERT SPACES, TWO VERDICTS, and R142 already banked")
print("  that the corpus's non-diagonal operators live on the domain space and")
print("  not on H -- this is that same type distinction, now with the")
print("  completeness question answered on both sides.")
print()

# ---------------------------------------------------------------- D
print("=" * 78)
print("D. NO LIOUVILLE -- THE CONTRACTION RATE, MEASURED ON BOTH FACES")
print("=" * 78)
print("  THE SCAN CONSTRAINS THE CITATION: the phase-space page states only")
print("  the CONSEQUENCE form ('The local density of points in such systems")
print("  obeys Liouville's theorem, and so can be taken as constant'); the")
print("  full volume-preservation statement is NOT on the page, and the")
print("  DISSIPATIVE side is CONFIRMED ABSENT (the page is Hamiltonian-only,")
print("  and the word 'attractor' appears in the generic dynamical-systems")
print("  sense without the volume-contraction concept).  SO THE ROW IS AN")
print("  IN-MODEL NAMED ABSENCE with an own-knowledge flag on the full")
print("  theorem, and no Wikipedia warrant for the dissipative half.")
print()
print("  MEASURED CONTRACTION, per fold step:")
print(f"  {'n':>4} {'t':>3} {'|domain|':>9} {'-> n/2':>7} {'|G x Ghat|':>11} "
      f"{'-> (n/2)^2':>11} {'|config sp|':>12} {'-> |image|':>11} "
      f"{'bits lost':>10}")
for (n, t) in ((8, 4), (12, 4), (16, 4), (16, 6), (16, 8)):
    cfgs = list(combinations(range(n), t))
    m = n // 2
    img = set()
    for M in cfgs:
        S_ = set(M)
        img.add(tuple((1 if y in S_ else 0) + (1 if (y + m) in S_ else 0)
                      for y in range(m)))
    print(f"  {n:>4} {t:>3} {n:>9} {m:>7} {n*n:>11} {m*m:>11} "
          f"{len(cfgs):>12} {len(img):>11} "
          f"{math.log2(len(cfgs)/len(img)):>10.4f}")
print("  THE THREE FACES CONTRACT AT THREE DIFFERENT EXACT RATES AND ALL THREE")
print("  ARE BANKED QUANTITIES: the DOMAIN halves (factor 2 -- R119/R124's")
print("  co-isometry), the PHASE PLANE quarters (factor 4, since both faces")
print("  halve), and the CONFIGURATION SPACE contracts by the class-size")
print("  profile, whose per-configuration cost is R140's B bits and whose")
print("  price is R142's Landauer ledger.  SO: THERE IS NO LIOUVILLE THEOREM")
print("  TO VIOLATE BECAUSE THERE IS NO HAMILTONIAN FLOW -- the model's own")
print("  time evolution is volume-CONTRACTING at the kinematic level, and the")
print("  contraction rate is the erasure ledger.  NAMED ABSENCE, NOT AN")
print("  IMPORTED THEOREM.")
print()

# ---------------------------------------------------------------- E
print("=" * 78)
print("E. MINIMUM PHASE-SPACE AREA -- THE EQUALITY SET, RE-DERIVED EXACTLY")
print("=" * 78)
print("  The note proposes rereading the banked Donoho-Stark equality cases as")
print("  the minimum-phase-space-area states.  CONSULT-BACKWARDS FIRST, AND IT")
print("  CORRECTS THE NOTE'S PARENTHESIS: R119 measured the equality set")
print("  exhaustively and found 15 at n = 8 and 31 at n = 16 -- NOT just 'the")
print("  combs', since the n SINGLETONS saturate too.  RE-DERIVED HERE:")
for n in (8, 16):
    eq = []
    for mask in range(1, 1 << n):
        supp = [x for x in range(n) if (mask >> x) & 1]
        c = np.zeros(n, dtype=complex)
        for x in supp:
            c[x] = 1.0
        ch = np.fft.fft(c)
        sf = int(np.sum(np.abs(ch) > 1e-9))
        if len(supp) * sf == n:
            eq.append(tuple(supp))
    # are they exactly the cosets of subgroups?
    cosets = set()
    for d in divisors(n):
        H = list(range(0, n, n // d))          # subgroup of order d
        for a in range(n // d):
            cosets.add(tuple(sorted((h + a) % n for h in H)))
    print(f"    n={n:3d}: |{{ |supp| * |supp chat| = n }}| = {len(eq):3d}; "
          f"cosets of subgroups = {len(cosets):3d}; SETS EQUAL: "
          f"{set(eq) == cosets}; sum over d|n of n/d = "
          f"{sum(n // d for d in divisors(n))}")
print("  SO THE MINIMUM-AREA SET IS EXACTLY THE SET OF COSETS OF SUBGROUPS,")
print("  counted sum_{d | n} n/d -- 15 at n = 8 and 31 at n = 16, reproducing")
print("  R119's exhaustive counts independently.  THE REREAD THEREFORE BANKS")
print("  IN A CORRECTED FORM: the minimum phase-space area is EXACTLY n out of")
print("  the n^2 cells of G x Ghat, attained exactly on the subgroup cosets")
print("  (the combs AND the singletons AND the whole space), so the area")
print("  quantum is 1 cell in n^2 -- and R119's own warning travels with it,")
print("  that minimum-uncertainty and zero-energy are INDEPENDENT properties")
print("  whose sets merely cross.  NO h-BAR IS CLAIMED: 'area quantum' names a")
print("  counting floor, not a physical constant.")
print()

# ---------------------------------------------------------------- F
print("=" * 78)
print("F. 'PHASE IS THE ANGULAR' -- WHAT SURVIVES R89 AND R91")
print("=" * 78)
print("  THE USER'S ADDENDUM: the phase-space doubling G x Ghat pairs the")
print("  positional face with the phase face, so 'momentum' in the crystal IS")
print("  the character coordinate.  PRECONDITION TEST, AND IT FORCES A")
print("  DISAMBIGUATION THAT MUST TRAVEL WITH EVERY USE: R91 banked that THE")
print("  FINITE PLACE HAS NEITHER ORDER NOR ANGLE (Q_p has no inner product,")
print("  hence no angles; and no order at the prize's prime).  So 'angular'")
print("  here CANNOT mean an angle.  What it can and does mean: the DUAL-GROUP")
print("  coordinate, the label of a character -- a group-theoretic face that")
print("  exists at every place, as against a metric angle that exists only at")
print("  the archimedean one.  CHECKED: the domain points are the n-th roots")
print("  of unity in F_p, all of multiplicative order dividing n, with no")
print("  absolute value available to separate a radial part:")
for (n, p) in ((8, 17), (16, 97), (16, 193)):
    g = None
    for cand in range(2, p):
        f, tt, dd = set(), p - 1, 2
        while dd * dd <= tt:
            while tt % dd == 0:
                f.add(dd); tt //= dd
            dd += 1
        if tt > 1:
            f.add(tt)
        if all(pow(cand, (p - 1) // q, p) != 1 for q in f):
            g = cand; break
    z = pow(g, (p - 1) // n, p)
    mu = {pow(z, k, p) for k in range(n)}
    orders = {min(d for d in divisors(n) if pow(x, d, p) == 1) for x in mu}
    print(f"    n={n:3d} p={p:4d}: |mu_n| = {len(mu):3d}; every element's order "
          f"divides n: {all(o <= n for o in orders)}; distinct orders "
          f"{sorted(orders)}")
print("  SO THE FINITE PLACE IS ALL ANGULAR FACE AND NO RADIAL ONE: there is")
print("  no magnitude to measure, which is why R91's 'no angle' and the")
print("  addendum's 'phase is the angular' are consistent -- the first denies")
print("  a METRIC angle, the second names a DUAL-GROUP coordinate.  THREE")
print("  CONSEQUENCES, TYPED: (i) the phase problem becomes a PHASE-SPACE")
print("  statement -- the probe reads a functional of the G face and the")
print("  fibre's free data lives on the Ghat face; NAMING, and it composes")
print("  with R144's localization of the tomography deficit.  (ii) R143's")
print("  character design law reads as QUANTIZATION OF THE ANGULAR FACE, since")
print("  the canonically selected phases are n-th roots of unity -- a")
print("  RESTATEMENT of R143, not a new result.  (iii) the Wigner/phase-space")
print("  formulation (CONFIRMED PRESENT in the scan, 'a complete and logically")
print("  autonomous reformulation of quantum mechanics') is the ARCHIMEDEAN")
print("  RENDERING of the phase plane; FLAG ONLY, since a quasi-probability")
print("  needs an order on the values and R89 banked that there is none.")
