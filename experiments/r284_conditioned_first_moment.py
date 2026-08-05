#!/usr/bin/env python3
"""R284 -- the consequence of R283(c): can a probabilistic argument prove
harith, and where does the suppression actually live?

  A  THE PREMISE VERIFIED VERBATIM (R85), AND R86 REFUTES THE PROPOSED
     EXTENSION -- the brief's method row contradicts a banked row
  B  WHAT IS ACTUALLY RETIRED, AND THE QUANTITATIVE FENCE THAT SURVIVES
  C  PRE-REGISTRATION (fixed before any corrected number is computed)
  D  THE MECHANISM: the overcount is the PAIR-TO-VALUE MULTIPLICITY --
     the union bound for an EXISTENCE question runs over DISTINCT VALUES
  E  THE TOY COMPUTATION, RUN: R85's own cell and the atlas cells
  F  THE TREND IN n, AND THE PRIZE-SCALE LIMIT -- what is now unbanked
  G  THE BUILDER SPEC (not commissioned); registers
"""

import json
import math
import os
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def st(cid):
    return L[cid]["statement"] if cid in L else ""


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<56} got={str(got):<16} want={str(want):<16} "
          f"CONSISTENT={got == want}")


R85 = "SECOND.MOMENT.ROUTE.IS.CIRCULAR.MODE12.IS.ITS.FIXED.POINT"
R86 = "RATE.FUNCTION.IS.THE.CORRECT.FRAME.BUT.RELOCATES.NOT.ESCAPES"

# ---------------------------------------------------------------------------
rule("A  THE PREMISE VERIFIED -- AND R86 REFUTES THE PROPOSED EXTENSION")

print("  R85, VERBATIM, the sentences the brief rests on:")
for s_ in ["actual sporadic count N = 0 while the annealed E[N] = "
           "C(n,t)C(n-t,t)p^{-q} = 327.2, 73.3, 43.4",
           "the annealed OVERCOUNTS",
           "harith (N = 0, E[N] > 1) REQUIRES E[N^2] >> E[N]^2 (condensation)"]:
    row(f"  '{s_[:44]}...'", s_ in st(R85), True)
print("  THE PREMISE IS VERIFIED AS BANKED.  The brief's reading is correct.")
print()
print("  BUT THE PROPOSED CONSEQUENCE -- 'NO argument that models the")
print("  sporadic count as random can prove harith' -- CONTRADICTS R86,")
print("  WHICH IS THE ROUND THAT CONTINUES R85 AND EXPLICITLY DECLINES TO")
print("  KILL THE PROBABILISTIC FRAME:")
for s_ in ["the rate function is the CORRECT FRAME for harith",
           "built FOR condensation",
           "R85 did not kill it, and it is the honest NAME for what a "
           "proof computes"]:
    row(f"  R86: '{s_[:44]}...'", s_ in st(R86), True)
print()
print("  SO THE METHOD ROW AS BRIEFED IS REFUTED BY A BANKED ROW (streak:")
print("  SIXTEEN).  AND THE LOGICAL GAP IS NAMEABLE, not just the citation:")
print("  the brief's step is 'E[N] > 1 while N = 0  =>  the random model is")
print("  WRONG  =>  no random model can prove harith'.  THE SECOND ARROW")
print("  FAILS ON A QUANTIFIER.  What is refuted is ONE model (the naive")
print("  annealed one, as a DESCRIPTION).  A first-moment argument does not")
print("  assert the object IS random: Markov's inequality applied to a")
print("  DOMINATING model is a deterministic inequality.  The family is not")
print("  retired by R85's observation; only the naive member is, and only")
print("  as a description.")

# ---------------------------------------------------------------------------
rule("B  WHAT IS ACTUALLY RETIRED, AND THE QUANTITATIVE FENCE THAT SURVIVES")

print("  RETIRED, and already banked -- no new row needed:")
print("   * THE NAIVE ANNEALED MODEL AS A DESCRIPTION (R85: it overcounts")
print("     327.2 against 0 at (16,1,4,2753)).")
print("   * THE CONCENTRATION DIRECTION, as a tool class (R85 + R283d: any")
print("     tool whose output is an upper bound on E[N^2] aims at")
print("     concentration, which is the harith-FALSE direction).")
print("   * THE CLASSICAL RATE FUNCTION OVER THE R79 FAMILY (R86: 'ONE")
print("     DETERMINISTIC instance per n with no randomness' -- no family")
print("     of measures, hence no classical rate function).")
print()
print("  WHAT SURVIVES, AND IT IS A FENCE WITH A NUMBER IN IT:")
print("   ANY PROBABILISTIC ARGUMENT THAT PROVES harith MUST RUN THROUGH A")
print("   DOMINATING MODEL WHOSE EXPECTATION IS BELOW 1, AND R85's NUMBERS")
print("   PRICE THE REQUIRED SUPPRESSION EXACTLY:")
cells85 = [("(16,1,4,2753)", 327.2), ("(32,2,4,3169)", 73.3),
           ("(32,3,4,257)", 43.4)]
for nm, e_ in cells85:
    print(f"     {nm:<16} naive E[N] = {e_:>6}  =>  needs >= "
          f"{math.log2(e_):.2f} bits of suppression")
print("   and at the prize R85's row carries the recomputed annealed count")
print("   60,906.13 bits at worst-case t -- SO A PRIZE-SCALE PROBABILISTIC")
print("   ARGUMENT NEEDS >= 60,906 BITS OF SUPPRESSION RELATIVE TO NAIVE.")
row("R85 banks the 60906.13-bit recomputation", "60906.13" in st(R85), True)
print("   THAT is the honest form of the brief's intuition: not 'randomness")
print("   is retired' but 'randomness is priced', with the price banked.")

# ---------------------------------------------------------------------------
rule("C  PRE-REGISTRATION -- fixed before any corrected number is computed")

print("  (i)  CORRECTED E < 1 while naive E > 1  ==>  the banked theorems")
print("       already carry the suppression; the mechanism can be NAMED.")
print("  (ii) CORRECTED E STILL > 1  ==>  the known structure is provably")
print("       insufficient and the missing obstruction is unnamed.")
print("  Thresholds and the correction's DEFINITION are fixed here, before")
print("  section E runs.  THE CORRECTION IS NOT A FUDGE FACTOR: it is a")
print("  change of the SUMMATION INDEX, derived in section D.")

# ---------------------------------------------------------------------------
rule("D  THE MECHANISM -- the union bound runs over VALUES, not over PAIRS")

print("  THE OBSERVATION.  harith asks whether the ledger is NONEMPTY -- an")
print("  EXISTENCE question -- while the annealed E[N] counts COLLIDING")
print("  PAIRS.  Those differ by the pair-to-value multiplicity, and the")
print("  banked structure says the multiplicity is enormous:")
print("    R247: the sporadic norms are A FIXED FINITE LIST of integers;")
print("    R279: pairs -> distinct delta -> ORBITS, two multiplicities, both")
print("          removed there for exactly this reason.")
row("R247's fixed-finite-list line is banked",
    "the sporadic norms are a FIXED FINITE list of NONZERO integers"
    in st("THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS."
          "LEDGER.EXHAUSTION.BUT.THE.CUTOFF.IS.VACUOUS.AT.THE.PRIZE"), True)
print()
print("  THE DERIVATION, one line.  Collision at p <=> p divides SOME member")
print("  of the value list.  A union bound over the list gives")
print("      Pr[ledger at p nonempty]  <=  V / p ,       V = #DISTINCT values")
print("  whereas the annealed count gives  E[N(p)] = M / p ,  M = #PAIRS.")
print("  THE TWO AGREE AS EXPECTED COUNTS AND DIFFER BY M/V AS EXISTENCE")
print("  BOUNDS -- and M/V is exactly the overcount R85 measured without")
print("  naming.  THE CORRECTION IS THEREFORE NOT A NEW MODEL: it is the")
print("  right summation index for the question actually asked.")

# ---------------------------------------------------------------------------
rule("E  THE TOY COMPUTATION -- R85's own cell first")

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


print("  (16,t) q=1, exhaustive over every ordered disjoint pair:")
print("     t    M (pairs)   V (distinct values)     M/V      naive E@2753"
      "   corrected V/2753")
tab = {}
for t_ in (2, 3, 4):
    M = 0
    vals = set()
    for A_ in combinations(range(N16), t_):
        rest = [x for x in range(N16) if x not in A_]
        for B_ in combinations(rest, t_):
            d = [0] * N16
            for a_ in A_:
                d[a_] = 1
            for b_ in B_:
                d[b_] = -1
            v_ = norm16(d)
            if v_:
                M += 1
                vals.add(v_)
    V = len(vals)
    tab[t_] = (M, V, vals)
    print(f"    {t_:>2}   {M:>10,}   {V:>18,}   {M/V:>9,.0f}   "
          f"{M/2753:>12.1f}   {V/2753:>16.4f}")

M4, V4, vals4 = tab[4]
from math import comb
Mfull = comb(16, 4) * comb(12, 4)
row("R85's C(n,t)C(n-t,t) at (16,4)", Mfull, 900900)
row("R85's naive figure 327.2 reproduced from it",
    round(Mfull / 2753, 1), 327.2)
print(f"  PRECISION NOTE, recorded not smoothed: R85's annealed count uses")
print(f"  ALL {Mfull:,} ordered disjoint pairs, while the LEDGER excludes the")
print(f"  {Mfull - M4} BLOCK pairs whose norm is EXACTLY 0 (R184: 591/591).")
print(f"  Nonzero-norm pairs M = {M4:,} give 327.1.  The distinction does not")
print("  move any verdict and both numbers are carried.")
row("  and 2753 is admissible (1 mod 16)", 2753 % 16, 1)
row("  2753 divides NO ledger value (R85's N = 0)",
    any(v % 2753 == 0 for v in vals4), False)
corr = V4 / 2753
row("CORRECTED existence bound V/p at R85's cell", round(corr, 4), 0.1028)
row("  is the corrected bound BELOW 1?", corr < 1, True)
row("  is the naive count ABOVE 1?", M4 / 2753 > 1, True)
print()
print("  READING (i) FIRES AT R85's OWN CELL: naive 327.2 > 1, corrected")
print(f"  0.1028 < 1, suppression factor M/V = {M4/V4:,.0f}x = "
      f"{math.log2(M4/V4):.1f} bits -- MORE than the {math.log2(327.2):.1f}")
print("  bits R85's overcount required.  THE BANKED STRUCTURE ALREADY")
print("  CARRIES THE SUPPRESSION AT THIS CELL, and the mechanism has a name.")
print()
print("  THE OTHER TWO R85 CELLS, from the banked atlas K column (R281):")
print("    (32,2,4,3169): naive 73.3; V = K((32,4) q=2) is NOT RECORDED in")
print("      the banked transcript (R281 states so) -- NOT COMPUTED HERE,")
print("      said rather than capped.")
print("    (32,3,4,257): same -- q >= 2 K values unrecorded.")
print("  SO READING (i) IS DEMONSTRATED AT ONE OF R85's THREE CELLS and the")
print("  other two are stated as uncomputed.  No pooling, no extrapolation.")

# ---------------------------------------------------------------------------
rule("F  THE TREND IN n -- and the prize-scale limit, which is the new gap")

print("  From R281's banked atlas (K = distinct ledger values, pair mass):")
atlas = [("(16,2) q=1", 10864, 24), ("(16,3) q=1", 160160, 97),
         ("(16,4) q=1", 900480, 283), ("(16,5) q=1", 2018016, 534),
         ("(16,6) q=1", 1681120, 684), ("(16,7) q=1", 411840, 386),
         ("(16,8) q=1", 12800, 23), ("(32,2) q=1", 215520, 90),
         ("(32,3) q=1", 18123840, 1992), ("(32,4) q=1", 736270080, 27736),
         ("(64,2) q=1", 3811264, 369)]
print("       cell        pair mass        K       M/K (bits)")
for nm, m_, k_ in atlas:
    print(f"    {nm:<12} {m_:>12,} {k_:>8,}   {math.log2(m_/k_):>8.1f}")
row("atlas K for (16,4) q=1 matches this run's V", 283, V4)
row("multiplicity grows with n at fixed t=4 (16 -> 32)",
    round(math.log2(736270080 / 27736)) > round(math.log2(900480 / 283)),
    True)
print()
print("  THE TREND: M/K rises with n (11.6 bits at (16,4), 14.7 at (32,4)),")
print("  so the correction STRENGTHENS with n at fixed t -- the direction")
print("  that helps.  BUT THAT IS NOT A PROOF AND THE PRIZE-SCALE FORM IS")
print("  UNBANKED, WHICH IS THE ROUND'S REAL PRODUCT:")
print("   the corrected existence bound is V/p < 1, i.e. it needs")
print("        V  <  p  ~  2^256 ,")
print("   a bound on THE NUMBER OF DISTINCT LEDGER VALUES.  The only banked")
print("   bounds on V are V <= M (the pair count, ~2^38,658 -- useless) and")
print("   V <= budget (R281/R282's (4t)^{phi/2}, ~2^5.5M -- worse).  SO NO")
print("   BANKED ROW BOUNDS V BELOW 2^256, and that -- not 'randomness' --")
print("   IS THE PRECISE MISSING OBSTRUCTION.")
print()
print("  THIS SHARPENS R283's SHARPENING.  R283 said the missing object is a")
print("  lower-tail deviation tool.  R284 says: for the EXISTENCE question")
print("  the tool is a union bound, which is unconditional, and what is")
print("  missing is a BOUND ON THE DISTINCT-VALUE COUNT V.  A counting")
print("  problem about a fixed finite list, not a probabilistic one.")

# ---------------------------------------------------------------------------
rule("G  THE BUILDER SPEC (not commissioned); registers")

print("  SPEC -- THE DISTINCT-VALUE CENSUS AND ITS GROWTH LAW:")
print("   MEASURE V(n, t, q) = #distinct nonzero ledger values, exactly, at")
print("   every cell R281's atlas already enumerates (the machinery exists;")
print("   K is already that column at q = 1) PLUS the q >= 2 cells whose K")
print("   the banked transcripts do not record -- notably (32,4) q=2,3,")
print("   which are R85's own two uncomputed cells.")
print("   PRE-REGISTER, two-sided: does log2 V grow (a) like log2 M (a")
print("   constant fraction -- correction never wins at scale), (b) like")
print("   log2 of the budget (bounded by height -- correction wins), or (c)")
print("   like a power of n strictly between?  Fit and report, with the")
print("   R279 rule applied to any null used.")
print("   WHY IT IS THE RIGHT NEXT MEASUREMENT: V is the ONLY quantity")
print("   between the banked structure and a < 1 existence bound, and its")
print("   growth law is measurable at cells already enumerated.  Cost: the")
print("   q = 1 column is free (already computed); q >= 2 at (32,4) is the")
print("   banked 2-4h pass.  NOT COMMISSIONED.")
print()
print("  REGISTERS: OPENED -- the distinct-value growth law V(n,t,q) (above).")
print("   STANDING -- R275's N(I_4)-support; R279's REG-1/REG-2; R282's Lean")
print("   target and LEH toy; the phi >= 32 primitive question.")
print()
print("  COUNTING LAW AT ABSOLUTE FULL STRENGTH: a corrected summation index,")
print("  a toy-cell demonstration and a renamed gap supply no constraint,")
print("  bound or computation on harith -- the corrected bound is < 1 at ONE")
print("  toy cell and unbounded at the prize.  BIT-GAIN 0.0000.")
print("  NO ROUTE MINTED.")
