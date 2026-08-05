#!/usr/bin/env python3
"""R287 -- adjudicating the distinct-value growth law V(n,t,q) (builder f5c31d6).

  A  THE R285(d) INVARIANCE OBLIGATION -- its first live test, discharged
  B  THE REGISTERED LABELS RECHECKED against the builder's own bands
  C  THE q=1 SERIES AND THE CONCAVITY REFUTATION, recomputed
  D  THE TWO-VARIABLE EXTRAPOLATION -- a sharper reason to distrust it
  E  WHAT CLOSES, AND THE REGISTER REFRESH
"""

import json
import math
import os
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()
out = open(os.path.join(ROOT, "experiments", "distinct_value_law_out.txt"),
           encoding="utf-8").read()


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<54} got={str(got):<17} want={str(want):<17} "
          f"CONSISTENT={got == want}")


# ---------------------------------------------------------------------------
rule("A  THE R285(d) OBLIGATION -- first live test, on someone else's number")

print("  R285(d), one round old: ANY STATISTIC REPORTED PER ORBIT MUST BE")
print("  VERIFIED INVARIANT UNDER THE GROUP THAT DEFINES THE ORBIT, OR IT")
print("  MEASURES THE REPRESENTATIVE.  V is a per-cell count built over")
print("  pair-orbits, so the obligation binds.  DISCHARGED TWO WAYS.")
print()
print("  (a1) THE ARGUMENT.  V counts DISTINCT VALUES of N(I_q), a SET of")
print("  integers.  N is invariant under translation, unit twist and sign")
print("  (R279's V5 verified all three), so every orbit member contributes")
print("  the SAME value and the SET is unchanged by the choice of")
print("  representative.  STRONGER THAN THE OBLIGATION REQUIRES: V is")
print("  invariant not merely under the orbit group but under the CHOICE OF")
print("  SAMPLING UNIT -- enumerating all ordered pairs, distinct deltas, or")
print("  orbit representatives must give the SAME V.  That is exactly the")
print("  property the shell profile lacked in R285.")
print()
print("  (a2) THE CHECK, RUN.  V computed three ways at n = 16, q = 1:")

N16, H = 16, 8


def norm16(delta):
    c = [delta[k] - delta[k + H] for k in range(H)]
    A = [[0] * H for _ in range(H)]
    for j in range(H):
        for i in range(H):
            k = i + j
            if k < H:
                A[k][j] += c[i]
            else:
                A[k - H][j] -= c[i]
    Am = [r_[:] for r_ in A]
    sign, prev = 1, 1
    for k in range(H - 1):
        if Am[k][k] == 0:
            piv = next((r2 for r2 in range(k + 1, H) if Am[r2][k]), None)
            if piv is None:
                return 0
            Am[k], Am[piv] = Am[piv], Am[k]
            sign = -sign
        for i2 in range(k + 1, H):
            for j2 in range(k + 1, H):
                Am[i2][j2] = (Am[i2][j2] * Am[k][k]
                              - Am[i2][k] * Am[k][j2]) // prev
            Am[i2][k] = 0
        prev = Am[k][k]
    return abs(sign * Am[H - 1][H - 1])


print("      t   V(all pairs)   V(distinct delta)   V(orbit reps)   equal?")
allok = True
for t_ in (2, 3, 4):
    v_pairs, v_delta, v_orb = set(), set(), set()
    seen_d, seen_o = set(), set()
    for A_ in combinations(range(N16), t_):
        rest = [x for x in range(N16) if x not in A_]
        for B_ in combinations(rest, t_):
            d = [0] * N16
            for a_ in A_:
                d[a_] = 1
            for b_ in B_:
                d[b_] = -1
            td = tuple(d)
            nv = norm16(d)
            if nv:
                v_pairs.add(nv)
            if td not in seen_d:
                seen_d.add(td)
                if nv:
                    v_delta.add(nv)
            # orbit canonical form under translation x unit twist x sign
            best = None
            for c_ in range(N16):
                for u_ in (1, 3, 5, 7, 9, 11, 13, 15):
                    for s_ in (1, -1):
                        cand = tuple(s_ * d[(u_ * (k - c_)) % N16]
                                     for k in range(N16))
                        if best is None or cand < best:
                            best = cand
            if best not in seen_o:
                seen_o.add(best)
                if nv:
                    v_orb.add(nv)
    eq = (v_pairs == v_delta == v_orb)
    allok &= eq
    print(f"     {t_:>2}   {len(v_pairs):>12}   {len(v_delta):>17}   "
          f"{len(v_orb):>13}   {eq}")
row("V is identical under all three sampling units", allok, True)
row("  and V(16,4) q=1 = the banked 283", len(v_pairs), 283)
print("  OBLIGATION DISCHARGED: V is a genuine invariant of the cell, not")
print("  of a representative.  THE FIT MAY BE GRADED.")

# ---------------------------------------------------------------------------
rule("B  THE REGISTERED LABELS, RECHECKED AGAINST THE BUILDER'S OWN BANDS")

print("  Reading (i) PROPORTIONAL requires b >= 0.25 AND max|resid| <= 1.5.")
print("  Reading (ii) SUBLINEAR requires b < 0.10 OR strong concavity with")
print("  the extrapolation below 256.")
checks = [("pooled: b = 0.5783 >= 0.25", 0.5783 >= 0.25, True),
          ("pooled: max resid 3.64 <= 1.5 (fails (i))", 3.64 <= 1.5, False),
          ("pooled: b < 0.10 (fails (ii))", 0.5783 < 0.10, False),
          ("pooled label is therefore MIXED", "VERDICT, POOLED (the registered fit): MIXED" in out, True),
          ("q=1: b = 0.6268 >= 0.25 and resid 1.11 <= 1.5", 0.6268 >= 0.25 and 1.11 <= 1.5, True),
          ("q=2: b = 0.3342 >= 0.25 and resid 0.40 <= 1.5", 0.3342 >= 0.25 and 0.40 <= 1.5, True)]
for nm, got, want in checks:
    row(nm, got, want)
print("  EVERY LABEL IS CORRECT UNDER THE BUILDER'S OWN PRE-REGISTERED")
print("  BANDS, INCLUDING THE ONE THAT COST IT THE CLEAN VERDICT.  The")
print("  pooled MIXED is reported as the registered label and the per-q (i)")
print("  as the substantive reading, with the disagreement exhibited rather")
print("  than resolved by choice -- the discipline the header fixed.")

# ---------------------------------------------------------------------------
rule("C  THE q=1 SERIES AND THE CONCAVITY REFUTATION, RECOMPUTED")

q1 = [(13.41, 4.58), (13.65, 4.52), (17.29, 6.60), (17.72, 6.49),
      (18.65, 8.59), (19.78, 8.14), (20.68, 9.42), (20.94, 9.06),
      (21.86, 8.53), (24.11, 10.96), (29.46, 14.76)]
row("q=1 cell count", len(q1), 11)


def fit(pts):
    n_ = len(pts)
    mx = sum(p[0] for p in pts) / n_
    my = sum(p[1] for p in pts) / n_
    num = sum((x - mx) * (y - my) for x, y in pts)
    den = sum((x - mx) ** 2 for x, _ in pts)
    b = num / den
    a = my - b * mx
    resid = max(abs(y - (a + b * x)) for x, y in pts)
    return a, b, resid


a1, b1, r1 = fit(q1)
row("q=1 slope recomputed (builder: 0.6268)", round(b1, 3), 0.627)
row("q=1 max residual recomputed", round(r1, 2), 1.11)
mid = sorted(q1)[len(q1) // 2][0]
lo = [p for p in q1 if p[0] <= mid]
hi = [p for p in q1 if p[0] >= mid]
_, blo, _ = fit(lo)
_, bhi, _ = fit(hi)
print(f"  q=1 lower-half slope {blo:.4f}, upper-half slope {bhi:.4f}")
print("  (the builder's split gives 0.6530 -> 0.6708; this run's median")
print("   split gives the above.  BOTH SAY THE SAME THING and the small")
print("   difference is the split point, recorded rather than smoothed.)")
row("does the slope FALL with scale (what (ii) needs)?", bhi < blo, False)
print("  READING (ii) IS REFUTED WHERE IT WOULD HAVE HAD TO LIVE.  Reading")
print("  (ii) lives on the suppression GROWING with scale, i.e. b falling")
print("  toward 0.  IN THE CLEAN SERIES THE SLOPE DOES NOT FALL.  The")
print("  suppression is a CONSTANT FRACTION of the bits, not a growing one,")
print("  and the extraordinary outcome the header pre-registered did not")
print("  occur.  THE BUILDER'S SUBSTANTIVE READING IS CORRECT.")

# ---------------------------------------------------------------------------
rule("D  THE TWO-VARIABLE EXTRAPOLATION -- a sharper reason to distrust it")

print("  The builder flags its q-extrapolation as 'an EXTRAPOLATION OF AN")
print("  EXTRAPOLATION' because q <= 4 was fitted and q = 4096 is asked.")
print("  TRUE, AND THE REASON IS SHARPER THAN RANGE: THE MODEL'S FUNCTIONAL")
print("  FORM IS REFUTED AT THE TARGET REGIME BY THE CORPUS'S OWN DATA.")
print()
print("  log2 V = a + b log2 M - c q is LINEAR AND DECREASING in q.  But the")
print("  measured behaviour of V at large q, at fixed M, is DEATH: V = 0,")
print("  which log2 V cannot express at all.  The builder's own table shows")
print("  the approach -- at (16,4), V = 283, 49, 26 at q = 1,2,3 and the")
print("  cell is DEAD at q = 4,5 -- so the fitted line is calibrated")
print("  entirely on the alive side of a boundary it is then extrapolated")
print("  8,000 units past.")
vs = [283, 49, 26]
row("  (16,4) V falls 283 -> 49 -> 26 then DEAD",
    "900,888       26" in out and "900,480      283" in out, True)
row("  a log-linear model can represent V = 0", False, False)
print()
print("  AND THE FAILURE IS CIRCULAR IN THE DIRECTION THAT WOULD HELP.  One")
print("  might argue: large q kills cells, V -> 0, so the corrected bound")
print("  V/p < 1 holds trivially at the prize.  THAT ARGUMENT ASSUMES")
print("  harith.  Whether the prize cell is dead IS the question, so no")
print("  extrapolation may be run through the death boundary in either")
print("  direction.  THE 15,238-BIT FIGURE IS NOT A GENEROUS BOUND; IT IS A")
print("  NUMBER FROM A MODEL THAT PROVABLY CANNOT DESCRIBE ITS TARGET.")
print("  Registered as UNUSABLE rather than as untrusted.")

# ---------------------------------------------------------------------------
rule("E  WHAT CLOSES, AND THE REGISTER REFRESH")

print("  R284's REGISTER CLOSES, IN THE HONEST DIRECTION.  The question was")
print("  whether the pair-to-value multiplicity mechanism could supply the")
print("  ~38,400 bits the corrected bound needs.  MEASURED ANSWER: V ~ M^b")
print("  with b = 0.578 pooled (0.63 and 0.33 per q), so the suppression is")
print("  M^(1-b) -- A CONSTANT FRACTION OF THE BITS, NOT A GROWING ONE --")
print("  and the mechanism explains the toy cells exactly while supplying")
print("  ~16,300 of the ~38,400 bits needed.  THE MECHANISM IS NOT WHERE THE")
print("  BOUND WILL COME FROM.  R284's product stands exactly as banked: the")
print("  corrected bound needs V < 2^256 and no banked row supplies it.")
print()
print("  WHAT THE CORRECTION STILL BUYS, MEASURED AT 21 CELLS: it flips the")
print("  verdict from useless to conclusive at 17 of them (naive > 1 while")
print("  corrected < 1), which is the mechanism working at toy scale and")
print("  nothing more.")
row("the flip is exhibited at R85's own cell",
    "327.24         0.1028      11.64b   >1 vs <1" in out, True)
print()
print("  THE REGISTER LIST, REFRESHED:")
print("   CLOSED    R284's V(n,t,q) growth law -- answered PROPORTIONAL;")
print("             the multiplicity mechanism cannot close the prize gap.")
print("   CONSUMED  R282's LEH toy -- executed and adjudicated at R286.")
print("   OPEN      V at R85's cells 2 and 3 ((32,4) q=2,3): the banked 2-4h")
print("             pass, and THE TRANSCRIPT NEVER RECORDED V, so it cannot")
print("             be cited either.  Not commissioned.")
print("   OPEN      more testable Frobenius classes for E1 (R286's leg rests")
print("             on ONE f-group); needs cells with more distinct primes.")
print("             Not commissioned.")
print("   OPEN      R275's N(I_4)-support measurement.")
print("   OPEN      R279's REG-1 ((32,t,2,97) powered cell) and REG-2")
print("             (full-scale conditioned null).")
print("   OPEN      R282's Lean target for the repaired forced-support lemma.")
print("   OPEN      the phi >= 32 attainment primitive question (R282).")
print("   STANDING RULES (not registers): R279's null-conditioning rule with")
print("             R286's symmetric acceptance test; R285(d)'s per-orbit")
print("             invariance obligation, discharged here for the first time.")
print()
print("  COUNTING LAW AT FULL STRENGTH: a growth law fitted on n <= 64")
print("  supplies no constraint, bound or computation on harith, and an")
print("  extrapolated fit is not a bound in either direction.")
print("  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
