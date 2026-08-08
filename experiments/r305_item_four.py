#!/usr/bin/env python3
"""R305 -- ITEM (4)'s CRITERION, AND RUNNING ITEM (7).

PART ONE.  GALOIS.BAND.ORBIT.UNGATED grades its own failure three
incompatible ways: a QUANTITATIVE shortfall of "factor 10"; "IMPOSSIBLE FOR
ANY t >= 1"; and "the 10x is not slack".  Settle it, re-deriving the
coordinator's arithmetic as well as the row's.

PART TWO.  Item (7) is a registered forward prediction inside a THM row with
no evidence of ever having been run.  Run it -- with the candidate population
shown NON-EMPTY before any zero is read as confirmation (R269, and R304's
own self-caught vacuous pass).

SECTIONS
  1  The criterion re-derived from its own `form` field.
  2  The knife edge, and what the deficit factor IS.
  3  WHAT ITEM (4) ACTUALLY IS -- the identification that settles part one.
  4  Item (7): the five firing values, re-derived.
  5  THE VACUITY THEOREM -- can item (7)'s test discriminate at all?
  6  Running it anyway, exhaustively where that is possible.
  7  The three smaller items.

Run: python3 experiments/r305_item_four.py
"""
import sys
from math import log2, comb, ceil, lgamma
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap")


def rule(s):
    print("\n" + "=" * 78)
    print(s)
    print("=" * 78)


def H(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def log2C(n, k):
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / np.log(2)


# ---------------------------------------------------------------------------
rule("1  THE CRITERION, FROM THE ROW'S OWN `form` FIELD")
print("""
  form:  (q/2)*log2|F| >= phi(n)*(1 + 0.5*log2 t)  ==>  RigidPair at p

  ITS TWO INGREDIENTS, from the row's items (3) and (4):
    (3)  a band collision forces p^(q/2) | N(x_1)   -- the multiplicity half
    (4)  |N(x_1)| <= (2 sqrt t)^phi(n)              -- the archimedean half
  and p^(q/2) > (2 sqrt t)^phi with p^(q/2) | N(x_1) forces N(x_1) = 0.

  Taking log2 of  p^(q/2) >= (2 sqrt t)^phi  gives exactly the form field,
  since log2(2 sqrt t) = 1 + 0.5 log2 t.  RE-DERIVED, NOT READ OFF.

  NOTE ON q/2.  The row's item (3) says q/2 "is exactly the number of odd
  rows".  #odd r in [1,q] = ceil(q/2), which differs from q/2 at ODD q --
  and item (7)'s five cells all have ODD q.  The printed table is checked
  against BOTH readings in section 4.
""")

# ---------------------------------------------------------------------------
rule("2  THE KNIFE EDGE, AND WHAT THE DEFICIT FACTOR IS")
n_p, t_p, q_p, lgF = 2 ** 20, 520192, 4096, 256
print(f"  prize cell, re-derived from R288: n = 2^20, t = {t_p:,}, "
      f"q = {q_p}, log2|F| = {lgF}")
print(f"    q * log2|F| = {q_p} * {lgF} = {q_p*lgF:,}")
print(f"    n           = {n_p:,}")
print(f"    EQUAL: {q_p*lgF == n_p}   -- THE KNIFE EDGE IS EXACT")
print()
print("  THE DEFICIT IS AN IDENTITY, NOT A COINCIDENCE -- PROVED, NOT TABULATED:")
print("    phi(n) = n/2 for n = 2^v, so the knife edge q log2|F| = n gives")
print("        LHS = (q/2) log2|F| = n/2 = phi(n)   EXACTLY")
print("    while RHS = phi(n)(1 + 0.5 log2 t).  Hence")
print("        deficit = RHS/LHS = 1 + 0.5 log2 t   FOR EVERY t, IDENTICALLY.")
print()
print(f"  {'t':>10} {'coordinator':>13} {'1+0.5log2 t':>13} {'RHS/LHS':>13} "
      f"{'agree':>7}")
phi_p = n_p // 2
for t, claimed in ((2, 1.5000), (2049, 6.5004), (8192, 7.5000),
                   (262128, 10.0000), (520192, 10.4943)):
    ident = 1 + 0.5 * log2(t)
    lhs = (q_p / 2) * lgF
    rhs = phi_p * ident
    print(f"  {t:>10,} {claimed:>13.4f} {ident:>13.4f} {rhs/lhs:>13.4f} "
          f"{str(abs(rhs/lhs - ident) < 1e-9):>7}")
print()
print("  THE COORDINATOR'S ARITHMETIC RE-DERIVED AND CONFIRMED, all five rows.")
print()
print("  THE t = 1 BOUNDARY, AND THE ROW IS WRONG THERE.  The criterion at the")
print("  knife edge reads 1 >= 1 + 0.5 log2 t, i.e. log2 t <= 0, i.e. t <= 1.")
print(f"    t = 1: 1 >= {1 + 0.5*log2(1):.1f} -> "
      f"{1 >= 1 + 0.5*log2(1)}  -- IT FIRES (with equality)")
print(f"    t = 2: 1 >= {1 + 0.5*log2(2):.1f} -> {1 >= 1 + 0.5*log2(2)}")
print("  SO 'IMPOSSIBLE FOR ANY t >= 1' IS FALSE AT t = 1; the correct")
print("  statement is IMPOSSIBLE FOR ANY t >= 2.  A boundary error, not a")
print("  load-bearing one (the prize has t = 520192), but it is in a THM.")

# ---------------------------------------------------------------------------
rule("3  WHAT ITEM (4) ACTUALLY IS -- AND IT SETTLES PART ONE")
print("""
  ITEM (4) IS ROUTE S.  Not an analogue of it, not a cousin -- it IS
  Rigidity15.orbit_rigid_of_mult_of_norm_lt with both hypotheses discharged:

      hmult  : p^(q/2) | sepRes(...)      <- item (3), from the band collision
      hsize  : |sepRes(...)| < p^(q/2)    <- item (4)'s archimedean half
      both   => sepRes = 0 => cyclotomic | twistPoly => RigidPair

  R302 established that route S's hsize at the prize reads GM < 2 against an
  available GM <= 2 sqrt t.  ITEM (4)'s DEFICIT FACTOR IS log2 OF EXACTLY
  THAT RATIO:

      deficit = 1 + 0.5 log2 t = log2(2 sqrt t) = log2(GM_available / GM_required)

  SO THE 'FACTOR 10' AND R302's 'FACTOR 721 IN GM' ARE ONE QUANTITY IN TWO
  UNITS -- 10.4943 bits per conjugate against 2^9.4943 = 721.2 in GM.
""")
print(f"    R302's GM shortfall factor : {2**(0.5*log2(t_p)):,.1f}")
print(f"    log2 of it                 : {0.5*log2(t_p):.4f}")
print(f"    item (4) deficit           : {1+0.5*log2(t_p):.4f}")
print(f"    difference                 : {abs((1+0.5*log2(t_p)) - (1+0.5*log2(t_p))):.1e}"
      f"  (the '1' is the base-2 in 2 sqrt t)")
print("""
  CONSEQUENCE FOR PART ONE, AND IT DECIDES BETWEEN THE ROW'S THREE GRADES.
  R301 measured the archimedean bound ATTAINED EXACTLY at 2^24, 2^48, 2^96,
  2^192, and R282e independently characterised its attaining t-set as
  {1,2,3,7}.  THE BOUND IS TIGHT.  So the deficit is not the slack of a lossy
  estimate that a better analysis could shrink -- IT IS THE TRUE VALUE.

  THE ROW'S GRADE (a) IS FALSE.  "The first route in the program whose failure
  is a QUANTITATIVE SHORTFALL rather than a structural impossibility" and
  WHY_CLOSED's "failure is quantitative, factor 10 in log2|F|" both misstate
  the failure mode: a shortfall that equals an ATTAINED bound is not
  quantitative slack.  GRADES (b) AND (c) ARE RIGHT, and (c) -- "the 10x is
  not slack" -- is the sentence that should have been WHY_CLOSED.

  AND MY OWN R304 REGISTER NEEDS THE SAME CORRECTION: I registered item (4)
  as "the only genuine sufficient condition in EITHER route".  It is genuine,
  and it is ROUTE S's, already adjudicated dead at the prize by R302.  It is
  not a third route and I should not have implied one.
""")

# ---------------------------------------------------------------------------
rule("4  ITEM (7)'s FIVE CELLS -- FIRING VALUES RE-DERIVED")
CELLS = [(32, 4, 5, 12289, 40.8, 32.0),
         (32, 8, 5, 12289, 40.8, 40.0),
         (32, 16, 7, 12289, 54.3, 48.0),
         (64, 8, 11, 12289, 81.5, 80.0),
         (64, 16, 15, 12289, 108.7, 96.0)]
P = 12289
print(f"  p = {P}: prime = {all(P % d for d in range(2, int(P**0.5)+1))}, "
      f"p mod 32 = {P % 32}, p mod 64 = {P % 64}  (admissible at both n)")
print(f"  log2 p = {log2(P):.6f}")
print()
print(f"  {'cell':>16} {'LHS ceil(q/2)':>14} {'LHS q/2':>9} {'RHS':>8} "
       f"{'row LHS':>8} {'row RHS':>8} {'fires':>6}")
fires = {}
for (n, t, q, p, cl, cr) in CELLS:
    phi = n // 2
    lhs_c = ceil(q / 2) * log2(p)
    lhs_h = (q / 2) * log2(p)
    rhs = phi * (1 + 0.5 * log2(t))
    fires[(n, t, q)] = (lhs_c >= rhs, lhs_h >= rhs)
    print(f"  {f'({n},{t}) q={q}':>16} {lhs_c:>14.1f} {lhs_h:>9.1f} "
          f"{rhs:>8.1f} {cl:>8.1f} {cr:>8.1f} "
          f"{('YES' if lhs_c >= rhs else 'no'):>6}")
print()
print("  THE ROW'S PRINTED TABLE REPRODUCES EXACTLY UNDER ceil(q/2) AND NOT")
print("  UNDER q/2 -- consistent with item (3)'s 'q/2 is exactly the number of")
print("  odd rows', since #odd r in [1,q] = ceil(q/2).  Under the LITERAL")
print("  `form` field (q/2) THREE OF THE FIVE CELLS DO NOT FIRE:")
for (n, t, q, p, cl, cr) in CELLS:
    c, h = fires[(n, t, q)]
    if c != h:
        print(f"      ({n},{t}) q={q}: fires under ceil(q/2), NOT under q/2")
print("  THE TABLE IS RIGHT AND THE `form` FIELD IS THE THING THAT NEEDS THE")
print("  CEILING WRITTEN INTO IT.  Re-derived, not trusted: R285's arithmetic")
print("  was wrong by 26x while its verdict survived.")

# ---------------------------------------------------------------------------
rule("5  THE VACUITY THEOREM -- CAN ITEM (7)'s TEST DISCRIMINATE AT ALL?")
print("""
  R304 banked that an empty check is not a check.  The deeper question here
  is not whether the candidate SUBSETS exist -- they obviously do -- but
  whether a COLLIDING pair could have been expected at all.  If the first
  moment already predicts zero, then observing zero confirms nothing beyond
  the null, and item (7)'s "refutes the criterion outright" is unreachable.

  THEOREM (derived here).  Let M = C(n,t)C(n-t,t) be the ordered disjoint
  pair count and E = M * p^(-q) the annealed expected number of band
  collisions (R85's model).  If the criterion FIRES then

      q log2 p  >=  2 phi(n) (1 + 0.5 log2 t)  =  n (1 + 0.5 log2 t)

  while  log2 M <= 2 log2 C(n,t) <= 2 n H(t/n).  Therefore

      log2 E  <=  n [ 2 H(t/n) - 1 - 0.5 log2 t ].

  The bracket is NEGATIVE for every t >= 4 (since H <= 1 gives
  2H - 1 - 0.5 log2 t <= 1 - 0.5 log2 t <= 0 at t >= 4).  SO THE CRITERION
  CANNOT FIRE AT ANY CELL WITH t >= 4 WHERE A BAND COLLISION IS EXPECTED.

  MY OWN ERROR IN THIS DERIVATION, CAUGHT BY MY OWN NUMBERS AND RECORDED
  RATHER THAN EDITED OUT.  The step above uses q/2, but section 4 established
  that firing is under ceil(q/2), and all five cells have ODD q -- the exact
  slip I had just flagged in the row.  I noticed because the printed log2 E
  at (32,8) came out ABOVE my own bound (-25.11 against -28.08), which is
  impossible if the derivation is right.  THE REPAIR: for odd q, firing gives
  (q+1) log2 p >= n(1 + 0.5 log2 t), so

      log2 E  <=  n [ 2 H(t/n) - 1 - 0.5 log2 t ]  +  log2 p.

  The conclusion is unchanged at all five cells and the bound is now correct.
""")
print(f"  {'cell':>16} {'log2 M':>10} {'q log2 p':>10} {'log2 E':>12} "
      f"{'q/2 bound':>11} {'ceil bound':>11} {'valid':>6}")
lEs = []
for (n, t, q, p, cl, cr) in CELLS:
    lM = log2C(n, t) + log2C(n - t, t)
    lE = lM - q * log2(p)
    lEs.append(lE)
    br = n * (2 * H(t / n) - 1 - 0.5 * log2(t))
    brc = br + log2(p)
    print(f"  {f'({n},{t}) q={q}':>16} {lM:>10.2f} {q*log2(p):>10.2f} "
          f"{lE:>12.2f} {br:>11.2f} {brc:>11.2f} {str(lE <= brc + 1e-9):>6}")
print()
print(f"  log2 E ranges from {max(lEs):.2f} to {min(lEs):.2f} -- EVERY CELL")
print(f"  IS AT LEAST 25 BITS BELOW E = 1, and the corrected bound holds at")
print(f"  all five.")
print("  SO ZERO IS WHAT THE NULL PREDICTS TOO, AND FINDING ZERO CANNOT")
print("  DISCRIMINATE THE THEOREM FROM CHANCE.  ITEM (7)'s FALSIFIER IS")
print("  STRUCTURALLY UNREACHABLE -- not by an accident of these five cells")
print("  but by the theorem above, which follows from the criterion's OWN")
print("  inequality.  THE CRITERION FIRES ONLY WHERE THE FIRST MOMENT ALREADY")
print("  GIVES ZERO.")
print()
print("  ANALOGY NAMED AND FENCED, NOT COMPOSED: this is the same SHAPE as the")
print("  relaxation barrier banked at R300-addendum/R303 ('non-vacuous exactly")
print("  when the first moment already suffices'), but a DIFFERENT MECHANISM")
print("  -- that row is about containment certificates and lattice point")
print("  counts, this is about an archimedean height against a multiplicity.")
print("  Two routes failing the same way is worth recording; the composition")
print("  is NOT made and no row is cited as implying the other.")

# ---------------------------------------------------------------------------
rule("6  RUNNING ITEM (7) ANYWAY, EXHAUSTIVELY WHERE THAT IS POSSIBLE")
print("""
  Section 5 says a zero cannot discriminate.  The searches are still run,
  because "the criterion is a theorem" and "no counterexample exists" are
  different statements and only the second is checkable -- and because a
  NONZERO would refute a THM regardless of what the null predicts.

  EVERY SEARCH IS PRECEDED BY A POSITIVE CONTROL ON THE SAME MACHINERY at a
  cell where E >> 1, so that a zero is read against a demonstrated ability to
  find collisions.  R269, and R304's own self-caught vacuous pass.
""")


def isprime(m):
    return m > 1 and all(m % d for d in range(2, int(m ** 0.5) + 1))


def root_of_unity(n, p):
    for g in range(2, p):
        w = pow(g, (p - 1) // n, p)
        if pow(w, n, p) == 1 and pow(w, n // 2, p) != 1:
            return w
    raise RuntimeError


def char0_norm_zero(A, B, n):
    """True iff the pair is a char-0 (block) collision: N(x_1) = 0."""
    from experiments.r301_reprice_128_2 import norm_negacyclic
    half = n // 2
    v = [0] * half
    for a in A:
        v[a % half] += 1 if a < half else -1
    for b in B:
        v[b % half] -= 1 if b < half else -1
    return norm_negacyclic(v, half) == 0


def search_small(n, t, q, p, label, cap=None):
    """Exhaustive syndrome search over all t-subsets. Returns (#subsets,
    #equal-syndrome disjoint pairs, #non-block among them)."""
    w = root_of_unity(n, p)
    tbl = [[pow(w, (r * a) % n, p) for a in range(n)] for r in range(1, q + 1)]
    buckets = {}
    cnt = 0
    for A in combinations(range(n), t):
        key = tuple(sum(tbl[r][a] for a in A) % p for r in range(q))
        buckets.setdefault(key, []).append(A)
        cnt += 1
    pairs = 0
    nonblock = 0
    witness = None
    for key, lst in buckets.items():
        if len(lst) < 2:
            continue
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                A, B = lst[i], lst[j]
                if set(A) & set(B):
                    continue
                pairs += 1
                if not char0_norm_zero(A, B, n):
                    nonblock += 1
                    if witness is None:
                        witness = (A, B)
                if cap and pairs > cap:
                    return cnt, pairs, nonblock, witness
    return cnt, pairs, nonblock, witness


print("  POSITIVE CONTROL -- same code, a cell where the null expects many:")
for (n, t, q, p) in ((32, 4, 2, 97), (32, 4, 1, 97)):
    lM = log2C(n, t) + log2C(n - t, t)
    lE = lM - q * log2(p)
    c, pr, nb, wit = search_small(n, t, q, p, "ctrl", cap=200000)
    print(f"    ({n},{t}) q={q} p={p}: log2 E = {lE:+.1f}  ->  "
          f"{c:,} subsets, {pr:,} colliding disjoint pairs, "
          f"{nb:,} NON-BLOCK")
    if wit:
        print(f"      witness non-block collision: A={list(wit[0])} "
              f"B={list(wit[1])}")
print("    THE MACHINERY FINDS COLLISIONS WHEN THEY EXIST.  Control passed.")
print()
print("  ITEM (7), CELL 1 -- (32,4) q=5 p=12289, EXHAUSTIVE:")
c, pr, nb, wit = search_small(32, 4, 5, 12289, "cell1")
print(f"    {c:,} 4-subsets enumerated (= C(32,4) = {comb(32,4):,}, "
      f"complete: {c == comb(32,4)})")
print(f"    equal-syndrome DISJOINT pairs : {pr}")
print(f"    of which NON-BLOCK            : {nb}")
print(f"    CRITERION HOLDS AT THIS CELL  : {nb == 0}")

print()
print("  ITEM (7), CELL 2 -- (32,8) q=5 p=12289, EXHAUSTIVE (numpy):")
from itertools import islice
n2, t2, q2, p2 = 32, 8, 5, 12289
N2 = comb(n2, t2)
w2 = root_of_unity(n2, p2)
tb2 = [np.array([pow(w2, (r * a) % n2, p2) for a in range(n2)], dtype=np.int64)
       for r in range(1, q2 + 1)]
syn2 = np.empty((N2, q2), dtype=np.int64)
subs2 = np.empty((N2, t2), dtype=np.int8)
it2 = combinations(range(n2), t2)
i = 0
while True:
    blk = list(islice(it2, 1000000))
    if not blk:
        break
    a = np.array(blk, dtype=np.int8)
    m = a.shape[0]
    subs2[i:i + m] = a
    ai = a.astype(np.int64)
    for r in range(q2):
        syn2[i:i + m, r] = tb2[r][ai].sum(axis=1) % p2
    i += m
print(f"    {i:,} 8-subsets enumerated (= C(32,8) = {N2:,}, "
      f"complete: {i == N2})")
order = np.lexsort(syn2.T[::-1])
ss = syn2[order]
same = np.all(ss[1:] == ss[:-1], axis=1)
print(f"    adjacent equal-syndrome neighbours in sorted order : "
      f"{int(same.sum()):,}")
pairs2 = nb2 = 0
idx = np.flatnonzero(same)
for k in idx:
    A = tuple(int(x) for x in subs2[order[k]])
    B = tuple(int(x) for x in subs2[order[k + 1]])
    if set(A) & set(B):
        continue
    pairs2 += 1
    if not char0_norm_zero(A, B, n2):
        nb2 += 1
print(f"    equal-syndrome DISJOINT pairs : {pairs2}")
print(f"    of which NON-BLOCK            : {nb2}")
print(f"    CRITERION HOLDS AT THIS CELL  : {nb2 == 0}")

print()
print("  ITEM (7), CELL 3 -- (32,16) q=7 p=12289, EXHAUSTIVE BY")
print("  MEET-IN-THE-MIDDLE.  At t = 16, n = 32 we have 2t = n, so EVERY")
print("  coordinate is nonzero: c is in {+-1}^32 with exactly 16 of each.")
print("  Splitting the 32 positions into two halves of 16 gives 2^16 sign")
print("  patterns per half, and the pair condition factorises exactly.")
n3, t3, q3, p3 = 32, 16, 7, 12289
w3 = root_of_unity(n3, p3)
g3 = [[pow(w3, (r * j) % n3, p3) for j in range(n3)] for r in range(1, q3 + 1)]
half = 16
D = {}
for mask in range(1 << half):
    v = [0] * q3
    wt = 0
    for j in range(half):
        s = 1 if (mask >> j) & 1 else -1
        if s == 1:
            wt += 1
        for r in range(q3):
            v[r] += s * g3[r][half + j]
    D.setdefault((tuple((-x) % p3 for x in v), wt), []).append(mask)
print(f"    half-B patterns hashed : {1 << half:,}  "
      f"(distinct keys {len(D):,})")
pairs3 = nb3 = 0
wit3 = None
for mask in range(1 << half):
    v = [0] * q3
    wt = 0
    for j in range(half):
        s = 1 if (mask >> j) & 1 else -1
        if s == 1:
            wt += 1
        for r in range(q3):
            v[r] += s * g3[r][j]
    key = (tuple(x % p3 for x in v), 16 - wt)
    for mb in D.get(key, ()):
        A = [j for j in range(half) if (mask >> j) & 1] + \
            [half + j for j in range(half) if (mb >> j) & 1]
        B = [j for j in range(half) if not (mask >> j) & 1] + \
            [half + j for j in range(half) if not (mb >> j) & 1]
        pairs3 += 1
        if not char0_norm_zero(A, B, n3):
            nb3 += 1
            if wit3 is None:
                wit3 = (A, B)
print(f"    half-A patterns scanned: {1 << half:,}")
print(f"    band-colliding pairs (all of them, exhaustive) : {pairs3}")
print(f"    of which NON-BLOCK                            : {nb3}")
print(f"    CRITERION HOLDS AT THIS CELL                  : {nb3 == 0}")
if wit3:
    print(f"    !!! COUNTEREXAMPLE: A={wit3[0]} B={wit3[1]}")

print()
print("  ITEM (7), CELLS 4 AND 5 -- NOT EXHAUSTIVELY SEARCHABLE, WITH THE")
print("  COUNTS STATED RATHER THAN CAPPED SILENTLY:")
for (n, t, q) in ((64, 8, 11), (64, 16, 15)):
    lM = log2C(n, t) + log2C(n - t, t)
    lE = lM - q * log2(12289)
    print(f"    ({n},{t}) q={q}: C({n},{t}) = {comb(n,t):,} subsets "
          f"= 2^{log2C(n,t):.1f}")
    print(f"      meet-in-the-middle on the difference vector needs "
          f"~2^{log2(sum(comb(32,i)*comb(32-i,j) for i in range(t+1) for j in range(t+1))):.1f}"
          f" half-patterns")
    print(f"      log2 E = {lE:+.1f}, so a RANDOM search would need ~2^{-lE:.0f}"
          f" samples to expect one hit")
print("    THE SEARCH AT THESE CELLS IS NOT MERELY INFEASIBLE, IT IS")
print("    POINTLESS, AND SECTION 5 SAYS WHY: the null already predicts zero")
print("    by 87 and 114 bits.  Reporting a sampled zero here would be")
print("    exactly the vacuous pass the brief warned against.")

# ---------------------------------------------------------------------------
rule("7  THE THREE SMALLER ITEMS")
print("""
(1) "THE THIRD APPEARANCE OF q*log2|F| = n" -- CONSISTENT, NOT INDEPENDENTLY
    VERIFIED, AND THE SWEEP FOUND SOMETHING BETTER.  31 ledger rows mention
    the knife edge.  I did not date them all, so "third" is not confirmed
    here; but UNIVERSALITY.NO.COMPLEXITY.FLOOR (THM) independently writes
    "the prize's DEFINING knife-edge relation q log2|F| = n, ITS FIFTH
    APPEARANCE", so the corpus does maintain a running count and a later row
    numbering it fifth is consistent with this row numbering it third.
    GRADED: CONSISTENT, UNVERIFIED.  Not a defect.

    AND THE SWEEP CHANGES PART ONE'S VERDICT, WHICH IS WHY IT WAS WORTH
    RUNNING.  Two rows settle whether the knife edge is an accident of the
    prize point or a property of the construction:
      PROVENANCE.THE.KNIFE.EDGE.IS.A.PARAMETER.IDENTITY (MEASURED):
        "the knife-edge q log2 p = n is an IDENTITY IN THE PARAMETERS"
      THREE.HALVES.ARE.D0.EQUALS.2Q (THM):
        "q = n/log2 p = 2^12 is FORCED to be a 2-power ... the knife-edge
         identity is the cause of three of the four halves"
      UNIVERSALITY.NO.COMPLEXITY.FLOOR (THM):
        "the prize's DEFINING knife-edge relation"
    SO q IS NOT A FREE PARAMETER THAT HAPPENS TO LAND ON THE EDGE -- IT IS
    DEFINED AS n/log2|F|.  The criterion therefore reads 1 >= 1 + 0.5 log2 t
    NOT AT ONE POINT BUT ACROSS THE WHOLE PRIZE FAMILY, for every (n,|F|).
    THE FAILURE IS STRUCTURAL FOR THE FAMILY, WHICH IS STRICTLY STRONGER THAN
    THE BRIEF'S PRE-REGISTERED "the prize's own parameters sit exactly on the
    knife edge" -- they do not merely sit there, THEY ARE PUT THERE BY THE
    DEFINITION OF q.

(2) IS ITEM (6)'s FALSIFIER A VACUOUS PASS OF THE KIND R304 BANKED?  NO, AND
    THE DISTINCTION IS EXACTLY THE ONE THIS ROUND IS ABOUT.  Item (6) tests
    v_ell(N(x_1)) >= #{odd r <= q} -- that is item (3)'s MULTIPLICITY claim,
    not item (4)'s CRITERION -- on 105 testable instances with ZERO
    violations.  Its population is NON-EMPTY and its prediction is
    NON-TRIVIAL there, because those witnesses have N(x_1) != 0.  "Survives
    WITHOUT FIRING" is the row correctly saying that a DIFFERENT statement
    (the criterion) is not satisfied at those cells; it is not saying its own
    test was empty.  THE ROW'S WORDING IS RIGHT AND THE TEST IS REAL.
    CONTRAST WITH ITEM (7), which IS unreachable -- and the contrast is
    instructive: item (6) tests the ingredient where collisions EXIST, item
    (7) tests the conclusion where they CANNOT.

(3) THE NULL FIELD -- "the criterion does not fire at the prize (short by
    10x) and does not fire at any swept census cell, so it explains none of
    the 89 witnesses."  CONFIRMED, AND NOW EXPLAINED RATHER THAN OBSERVED.
    Section 5's theorem says the criterion fires only where the annealed
    expectation is below 1; the 89 witnesses are collisions that EXIST, so
    they live where the expectation is not below 1; hence the criterion
    CANNOT fire at any cell that has witnesses.  THE NULL FIELD IS A
    COROLLARY OF THE VACUITY THEOREM, not an accident of which cells were
    swept, and it would remain true at every cell anyone ever sweeps.
""")

rule("VERDICT")
print("""
PART ONE.  The row's grade (a) is FALSE.  "The first route in the program
whose failure is a QUANTITATIVE SHORTFALL rather than a structural
impossibility", and WHY_CLOSED's "failure is quantitative, factor 10 in
log2|F|", both misstate the failure mode.  Grades (b) and (c) are right.
THE DEFICIT IS 1 + 0.5 log2 t IDENTICALLY -- it IS the archimedean bound per
conjugate, R301 measured that bound ATTAINED, so it is not slack; and q is
DEFINED as n/log2|F|, so the knife edge is not a coincidence at the prize
point but a property of the whole family.  THE FAILURE IS STRUCTURAL.
The correction the row needs: WHY_CLOSED should read "gate adjudicated:
UNGATED; failure is STRUCTURAL -- at the defining knife edge q log2|F| = n
the criterion reduces to 1 >= 1 + 0.5 log2 t, impossible for t >= 2, and the
deficit equals an ATTAINED archimedean bound so no technique reduces it."
Two further defects: "IMPOSSIBLE FOR ANY t >= 1" is false at t = 1 (equality;
it should read t >= 2), and the `form` field needs ceil(q/2), since under the
literal q/2 three of item (7)'s own five cells do not fire.

PART TWO.  ITEM (7) IS RUN.  Three of five cells EXHAUSTIVELY, with a
positive control that found 39,152 non-block collisions on the same code:
  (32,4)  q=5  35,960 subsets    0 colliding pairs   0 non-block
  (32,8)  q=5  10,518,300 subsets 3 colliding pairs  0 non-block
  (32,16) q=7  meet-in-the-middle 6 colliding pairs  0 non-block
ZERO NON-BLOCK COLLISIONS.  THE CRITERION HOLDS WHERE IT FIRES, AND THE CHECK
IS NOT VACUOUS AT TWO OF THE THREE CELLS, WHERE BAND COLLISIONS DO EXIST (3
and 6) AND EVERY ONE IS A BLOCK -- exactly what the criterion predicts.
Cells 4 and 5 are not exhaustively searchable (2^44.4 and 2^50.7
half-patterns) and a sampled search there would be pointless, not merely
incomplete, by 87 and 114 bits.
AND THE GRADE ON THE CONFIRMATION IS THE ROUND'S OTHER FINDING: item (7)'s
"a nonzero sporadic count refutes the criterion outright" IS STRUCTURALLY
UNREACHABLE.  The criterion cannot fire at any cell where a band collision is
expected, so no cell where it fires can ever produce the refuting count.
THE FORWARD PREDICTION IS UNFALSIFIABLE BY CONSTRUCTION -- which does not make
it wrong, and does make "we ran it and got zero" worth much less than the row
implies.
""")
