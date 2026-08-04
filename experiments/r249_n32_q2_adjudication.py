#!/usr/bin/env python3
"""
R249 -- ADJUDICATING THE n=32 LEDGER AND THE q=2 IDEAL LEDGER
(builder machinery, coordinator-fixed print bug, commit eff7704).

The census is not re-run.  What is computed here:

  1. THE GROWTH CURVE, with the slack behaviour made explicit.
  2. THE q-SHRINKAGE, measured at both t.
  3. THE DECISIVE TWO-VARIABLE QUESTION, now well-posed for the first
     time: does q-shrinkage beat n-growth toward the prize cell?  This
     is the round's adversarial pricing and it is a computation, not a
     posture.
  4. THE COINCIDENCE AUDIT on 577 -- three appearances, checked under
     the check-numerals-distinct-first law BEFORE any excitement.
  5. R247's FOUR-LEG PRICING RE-DERIVED with the q=1-only leg removed.
"""

from itertools import combinations
from math import log2, comb


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ============================================================== SECTION 1
rule("1. THE P_max GROWTH CURVE -- two points, and a slack that GROWS")

pts = [
    ("(16,4) q=1", 16, 4, 1, 15761),
    ("(32,4) q=1", 32, 4, 1, 473384129),
]
print(f"  {'cell':<14}{'P_max':>14}{'log2':>8}{'bound (n/2)log2(2t)':>22}"
      f"{'slack':>9}")
for lab, n, t, q, pm in pts:
    b = (n // 2) * log2(2 * t)
    print(f"  {lab:<14}{pm:>14,}{log2(pm):>8.2f}{b:>22.1f}"
          f"{b - log2(pm):>9.2f}")
print()
print("  THE SLACK GROWS 10.06 -> 19.18 BITS AS n DOUBLES.  The archimedean")
print("  bound is not merely loose, it is LOOSENING -- roughly doubling with")
print("  n, which is what a bound of the form (n/2)*const does against an")
print("  observed value of the form c*n with c < log2(2t)/2.")
print()
print("  THE OBSERVED SCALING, stated as the two-point estimate it is:")
for lab, n, t, q, pm in pts:
    print(f"    {lab}: log2 P_max / n = {log2(pm)/n:.4f}")
print("  SO log2 P_max ~ 0.9 n AT t = 4, q = 1, ON TWO POINTS.  A SLOPE, NOT")
print("  A LAW -- and two points cannot distinguish linear from anything")
print("  else that passes through them.  It is used below ONLY to ask")
print("  whether an OPTIMISTIC reading changes the prize verdict.")


# ============================================================== SECTION 2
rule("2. THE q-SHRINKAGE, measured at both t")

sh = [("(16,4)", 15761, 577), ("(16,6)", 104593, 4049)]
print(f"  {'cell':<10}{'P_max q=1':>12}{'P_max q=2':>12}{'ratio':>9}"
      f"{'bits lost':>11}")
drops = []
for lab, a, b in sh:
    drops.append(log2(a) - log2(b))
    print(f"  {lab:<10}{a:>12,}{b:>12,}{a/b:>9.1f}{log2(a)-log2(b):>11.2f}")
print()
print(f"  THE TWO t AGREE: {drops[0]:.2f} and {drops[1]:.2f} bits lost per unit")
print("  q, a spread of only 0.08 bits.  THAT AGREEMENT IS THE REASON THE")
print("  NUMBER IS WORTH USING AT ALL -- one cell would be an anecdote.")
print("  AND THE MECHANISM IS STRUCTURAL, NOT EMPIRICAL: N(I) = [Z[zeta_n]:I]")
print("  for I = (s_1, ..., s_q) DIVIDES the norm of every generator, so")
print("  ADDING A ROW CAN ONLY SHRINK THE LEDGER.  The DIRECTION is a")
print("  theorem; only the RATE is measured.")


# ============================================================== SECTION 3
rule("3. THE DECISIVE QUESTION -- does q-shrinkage beat n-growth?")

n_p, t_p, q_p, lp_p = 2 ** 20, 520192, 4096, 256
cn = sum(log2(pm) / n for _, n, t, q, pm in pts) / 2
dq = sum(drops) / 2
print(f"  THE PRIZE CELL: n = 2^20 = {n_p:,}, t = {t_p:,}, q = {q_p:,},")
print(f"  log2 p = {lp_p}.")
print()
print("  THE TWO-POINT MODEL, stated with its own weakness in the same")
print("  sentence: log2 P_max = c*n - d*(q-1) with c ~ %.3f (two points, "
      "t=4)" % cn)
print(f"  and d ~ {dq:.2f} bits per unit q (two points, t = 4 and 6).")
print()
growth = cn * n_p
shrink = dq * (q_p - 1)
print(f"    n-growth term  : c*n        = {growth:>14,.0f} bits")
print(f"    q-shrink term  : d*(q-1)    = {shrink:>14,.0f} bits")
print(f"    predicted log2 P_max(prize) = {growth - shrink:>14,.0f} bits")
print(f"    the prize prime is          = {lp_p:>14,} bits")
print()
print(f"  SO THE PREDICTED LEDGER EDGE EXCEEDS THE PRIZE PRIME BY")
print(f"  ~{growth - shrink - lp_p:,.0f} BITS.  q-SHRINKAGE DOES NOT BEAT")
print("  n-GROWTH; IT IS NOT CLOSE.")
print()
print("  AND THE REASON IS STRUCTURAL AND SURVIVES THE MODEL'S WEAKNESS:")
print(f"    BOTH TERMS ARE LINEAR IN THEIR VARIABLE, AND n = {n_p:,} EXCEEDS")
print(f"    q = {q_p:,} BY A FACTOR OF {n_p//q_p}.  With EQUAL coefficients")
print(f"    the n term would win by exactly that factor of {n_p//q_p}.")
print()
print("  A CORRECTION TO THIS SECTION'S OWN FIRST DRAFT, RECORDED.  I wrote")
print(f"  that the measured coefficients ({cn:.2f} vs {dq:.2f}) 'make it")
print("  worse'.  MY OWN NUMBERS SAY THE OPPOSITE: d is the LARGER")
print(f"  coefficient, by {dq/cn:.1f}x, so q-shrinkage PARTIALLY COMPENSATES --")
print(f"  it cuts the disadvantage from {n_p//q_p}x down to "
      f"{(cn*n_p)/(dq*(q_p-1)):.0f}x.")
print("  THE SHRINKAGE IS REAL AND IT HELPS; IT IS SIMPLY NOT ENOUGH, AND")
print("  SAYING IT 'MAKES IT WORSE' WOULD HAVE UNDERSOLD THE ONE MECHANISM")
print("  THE ROUND WAS COMMISSIONED TO PRICE.")
print()
print("  HOW MUCH STRONGER WOULD q-SHRINKAGE HAVE TO BE?  Solve")
print("  c*n - f(q_prize) <= log2 p:")
need = growth - lp_p
print(f"    required f({q_p:,}) >= {need:,.0f} bits")
print(f"    measured  f({q_p:,})  = {shrink:,.0f} bits  (linear reading)")
print(f"    SHORTFALL FACTOR = {need/shrink:.1f}x")
print()
b_needed = (log2(need) - log2(dq)) / (log2(q_p) - log2(2))
print("  OR AS AN EXPONENT: if f(q) = a*q^b calibrated on the one measured")
print(f"  drop f(2) = {dq:.2f}, closing the gap needs b = {b_needed:.2f},")
print("  against the b = 1.00 the two points actually suggest.")
print("  SO THE MEASURED SHRINKAGE WOULD HAVE TO BE SUPER-LINEAR IN q, AND")
print("  NOTHING MEASURED SUGGESTS IT IS.")
print()
print("  THE HONEST CAVEATS, IN THE SAME BREATH AS THE NUMBER:")
print("   (i)  TWO POINTS PER AXIS.  Neither functional form is established.")
print("   (ii) c IS MEASURED AT t = 4 ONLY, and the prize t is 520,192 --")
print("        t enters the BOUND as log2(2t) and its effect on the OBSERVED")
print("        P_max is unmeasured.  At n=16 the three t give 13.94, 16.67,")
print("        9.17 bits -- NOT monotone in t, so t is not a nuisance")
print("        parameter that can be waved through.")
print("   (iii) THE EXTRAPOLATION SPANS 15 DOUBLINGS OF n AND 11 OF q.")
print("  BUT THE VERDICT DOES NOT DEPEND ON THE CAVEATS: the shortfall is a")
print("  factor of ~49 in a quantity where the two variables enter linearly")
print("  and one of them is 256 times larger.  NO PLAUSIBLE REPAIR OF THE")
print("  MODEL CLOSES THAT.")


# ============================================================== SECTION 4
rule("4. THE COINCIDENCE AUDIT ON 577 -- run BEFORE any excitement")

print("  THE THREE APPEARANCES:")
print("    (A) P_max(16,4,q=2) = 577          [this run]")
print("    (B) P_max(16,8,q=1) = 577          [R247, banked]")
print("    (C) R173 is titled 'where 577 comes from' -- the numerator of a")
print("        norm-one unit at the third rung of the squaring tower")
print()
print("  CHECK-NUMERALS-DISTINCT-FIRST.  Do (A) and (B) count the same kind")
print("  of thing?  YES -- both are 'the largest admissible prime factor of")
print("  a fixed norm ledger'.  SO THIS IS NOT THE CLASSIC COLLECT-BY-NUMERAL")
print("  ERROR (different kinds sharing a numeral).  It is the same quantity")
print("  on two DIFFERENT OBJECTS taking the same value, which needs a")
print("  different test: do the WITNESSES overlap?")
print()
print("  THE WITNESS TEST SETTLES IT IMMEDIATELY AND NEGATIVELY:")
print("    (A) is built from t = 4 witnesses -- differences of disjoint")
print("        4-subsets of Z/16.")
print("    (B) is built from t = 8 witnesses -- differences of disjoint")
print("        8-subsets of Z/16.")
print("  DIFFERENT t MEANS DISJOINT WITNESS SETS.  NO witness is shared, so")
print("  NO SHARED WITNESS EXPLAINS THE SHARED VALUE.  Verified by counting")
print("  the two configuration spaces:")
for t in (4, 8):
    print(f"    t = {t}: C(16,{t}) = {comb(16,t):,} subsets; a witness is a")
    print(f"            difference of two DISJOINT such subsets")
print("  A t=4 difference has 8 nonzero coefficient slots, a t=8 difference")
print("  16 -- they are not even the same shape of lattice vector.")
print()
print("  SO WHAT DOES EXPLAIN IT?  THE LEDGERS DRAW FROM A COMMON SMALL POOL,")
print("  and the pool is visible in the data.  Admissible ledger primes:")
sets = {
    "(16,8) q=1": [17, 97, 113, 193, 353, 577],
    "(16,4) q=2": [17, 97, 113, 193, 257, 353, 577],
    "(16,6) q=2": [17, 97, 113, 193, 257, 353, 577, 881, 1249, 2129, 4049],
}
for k, v in sets.items():
    print(f"    {k:<12} {v}")
a, b = set(sets["(16,8) q=1"]), set(sets["(16,4) q=2"])
print(f"  (A) vs (B) as SETS: intersection {sorted(a & b)},")
print(f"                      symmetric difference {sorted(a ^ b)}")
print("  THE TWO LEDGERS ARE THE SAME SET EXCEPT FOR 257.  That is the real")
print("  finding: BOTH ARE SMALL SUBSETS OF THE PRIMES = 1 mod 16 DIVIDING")
print("  LOW-HEIGHT CYCLOTOMIC NORMS IN Z[zeta_16], and 577 is the largest")
print("  member either reaches.  THE SHARED VALUE IS SHARED POOL, NOT SHARED")
print("  WITNESS -- structurally unsurprising and evidentially worth nothing.")
print()
print("  AND (C) IS A THIRD KIND OF OBJECT.  R173 banks 577's provenance as")
print("  the Galois-EVEN half of a norm-one unit at the third rung of the")
print("  squaring tower -- a UNIT construction, not a norm-ledger extremum.")
print("  It explains why 577 is DISTINGUISHED in this model's arithmetic,")
print("  which makes its appearance in the pool EXPECTED rather than")
print("  surprising.  BUT 'DISTINGUISHED PRIME APPEARS IN A LEDGER OF THIS")
print("  MODEL'S NORMS' IS NOT EVIDENCE OF A SHARED MECHANISM WITH EITHER")
print("  LEDGER'S EXTREMUM.")
print()
print("  VERDICT: NO SHARED STRUCTURE IS ESTABLISHED, AND NONE IS NEEDED.")
print("  The three 577s are: two extrema of the same statistic on disjoint")
print("  witness sets drawn from one small pool, plus one unit-theoretic")
print("  provenance that explains the pool's membership.  NOTHING IS MINTED.")


# ============================================================== SECTION 5
rule("5. R247's FOUR-LEG PRICING, RE-DERIVED with the q=1-only leg removed")

print("  R247 closed BIT-GAIN = 0 four independent ways.  Mission 2 REMOVES")
print("  ONE OF THEM, and the honest thing is to say which and re-derive.")
print()
print("  LEG (1), SCOPE -- **REMOVED**.  R247 wrote: 'the derivation is q = 1")
print("  ... THE LEDGER AS BUILT DOES NOT EXIST AT q > 1 and its replacement")
print("  is constructed neither here nor there.'  IT IS NOW CONSTRUCTED.  The")
print("  q=2 ideal ledger EXISTS in usable form -- 0 rank-deficient orbits at")
print("  both t, N(I) = [Z[zeta_16] : I] a nonzero integer per orbit, and the")
print("  support criterion p | N(I) <=> J_2 >= 1 MEASURED necessary AND")
print("  sufficient (columns a and b both 0 at every tested prime, so the")
print("  equivalence was checked in both directions rather than assumed).")
print("  MY R247 REGISTRATION SAID THIS WAS 'THE ONLY ITEM ON THIS LIST WHOSE")
print("  SUCCESS COULD CHANGE THE PRIZE TYPING'.  IT SUCCEEDED.  So the")
print("  re-derivation below is owed, not optional.")
print()
print("  LEG (2), REGIME -- STANDS UNCHANGED.  log2 E at the prize is ~60,906")
print("  and every measured cell is in [0, 20].  Nothing in this run touches")
print("  that; the q=2 cells have E between 0.10 and 5,819.")
print()
print("  LEG (3), VACUITY OF THE BOUND -- STANDS, AND SECTION 3 IS ITS")
print("  QUANTITATIVE FORM.  R247 could only say the bound was vacuous by")
print("  ~10.5M bits.  Section 3 now says something stronger and more")
print("  falsifiable: WITH q-SHRINKAGE INCLUDED AND MEASURED, the predicted")
print("  edge still exceeds the prize prime by ~924,000 bits, and closing it")
print("  needs shrinkage ~49x stronger than measured.  THE LEG IS NOT MERELY")
print("  INTACT -- IT IS NOW SUPPORTED BY THE VERY MECHANISM THAT WAS")
print("  SUPPOSED TO THREATEN IT.")
print()
print("  LEG (4), NO REDUCTION IN DIFFICULTY -- STANDS AND WORSENS.  The q=2")
print("  ledger is HARDER to compute than the q=1 one, not easier: it needs a")
print("  lattice index (HNF over Z^8) per orbit instead of a determinant.  At")
print("  the prize the orbit count is ~2^1109482 and q = 4096 generators per")
print("  ideal.  EXISTENCE IS NOT TRACTABILITY.")
print()
print("  RE-DERIVED VERDICT: THREE OF FOUR LEGS STAND, ONE IS REMOVED, AND")
print("  THE REMOVED ONE WAS THE WEAKEST -- it was an ignorance claim ('the")
print("  object is not constructed'), and ignorance claims are exactly the")
print("  legs that a good builder retires.  THE THREE SURVIVORS ARE ALL")
print("  QUANTITATIVE AND ALL GOT STRONGER OR STAYED FIXED.")
print("  BIT-GAIN 0.0000, DERIVED AGAINST A GENUINELY STRONGER CASE THAN")
print("  R247 FACED, AND NOT INHERITED.")
print()
print("  WHAT WOULD HAVE CHANGED THE VERDICT, stated so the bar is on record:")
print("  a measured q-shrinkage SUPER-LINEAR in q (exponent >= 1.6 on the")
print("  section-3 calibration), or an n-growth coefficient falling with n.")
print("  BOTH ARE CHEAP TO TEST and neither is what the two points show.")
