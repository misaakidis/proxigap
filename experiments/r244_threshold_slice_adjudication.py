#!/usr/bin/env python3
"""
R244 -- ADJUDICATING THE #139 THRESHOLD SLICE (builder commit 4ae01e9).

Nothing here re-runs the census.  This script CHECKS the builder's returned
numbers against the banked record before any of them are consumed:

  1. VALIDATION OF THE VALIDATION.  Do the four reproduced cells actually
     match results_r139_feasibility_slice.json, and does the bucket-0 closed
     form C(B,t/2)*C(B-t/2,t/2) equal the prior round's MEASURED n_block at
     all four banked n?
  2. R112's STANDING RECOMMENDATION.  The banked row records a THIRD residual
     bug -- crystal_term double-counts E-block configs -- with the
     recommendation "use n_block_measured, which the run already computes
     exactly".  Was it actioned?  What is its magnitude at the new cells?
  3. THE ORBIT QUANTIZATION.  Every reported N_sporadic is checked for
     divisibility by 2n; if it holds, the ratio is not a continuous quantity
     and the "wiggle" has a floor set by one orbit.
  4. THE CRASH BRACKET ACROSS n, at MATCHED t.  Is the bracket's location in
     log2 E n-stable?
  5. THE t/n CONFOUND, which the corpus has banked TWICE (R103.4, R112).
     Does the new comparison match t/n?
"""

import json
import os
from math import comb, log2

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


PRIOR = json.load(open(os.path.join(REPO, "experiments",
                                    "results_r139_feasibility_slice.json")))

# the builder's returned table, transcribed from threshold_slice_139_out.txt
NEW = [
    # n,  t, q, D, p,                    E,          log2E,  N
    (128, 4, 1, 2, 5990642561,        16705.9,  14.03,  14080),
    (128, 4, 1, 2, 7295904257,        13717.2,  13.74,   8960),
    (128, 4, 1, 2, 8885556737,        11263.1,  13.46,   8960),
    (256, 4, 1, 2, 109392010753,      262144.0, 18.00, 243200),
    (256, 4, 1, 2, 240662426113,      119156.0, 16.86,  64000),
    (256, 4, 1, 2, 529457340161,      54162.0,  15.72,   5120),
    (256, 4, 1, 2, 1164806154497,     24619.1,  14.59,  10240),
    (256, 4, 1, 2, 1418597949697,     20214.6,  14.30,  17920),
    (256, 4, 1, 2, 1727686731521,     16598.2,  14.02,   1536),
    (256, 4, 1, 2, 2104120789249,     13628.7,  13.73,   5120),
    (256, 4, 1, 2, 2562573540097,     11190.5,  13.45,      0),
    (256, 4, 1, 2, 5637661792769,     5086.59,  12.31,      0),
    (256, 4, 1, 2, 12402855944449,    2312.09,  11.17,      0),
    (256, 4, 1, 2, 27286283083777,    1050.95,  10.04,      0),
    (256, 4, 1, 2, 60029822788097,    477.704,   8.90,      0),
    (256, 4, 1, 2, 132065610135553,   217.138,   7.76,      0),
]

# ===================================================================== 1
rule("1. VALIDATING THE VALIDATION -- the four reproduced cells, and the "
     "bucket-0 closed form")

print("  (a) the builder's four validation cells against the banked JSON:")
want = [(16, 8, 577, 32, 70), (64, 4, 162648769, 10240, 215760),
        (128, 4, 4918895489, 17920, 3812256)]
for n, t, p, N, nb in want:
    rows = [r for r in PRIOR["per_n_data"][str(n)] if r["p"] == p]
    if not rows:
        print(f"      n={n:<4} p={p:<12} NOT FOUND in the banked JSON")
        continue
    r = rows[0]
    okN = r["N_sporadic"] == N
    oknb = r["n_block_measured"] == nb
    print(f"      n={n:<4} t={t} p={p:<12} N={r['N_sporadic']:<8} (claimed {N}) "
          f"{'MATCH' if okN else 'MISMATCH'}   n_block={r['n_block_measured']:<9}"
          f" (claimed {nb}) {'MATCH' if oknb else 'MISMATCH'}")

print()
print("  (b) THE BUCKET-0 CLOSED FORM, asserted by the builder as equal to the")
print("      prior round's MEASURED n_block at all four banked n.  Independent")
print("      re-derivation here: block configs at D=2 are the (t/2)-subsets of")
print("      the B = n/2 cosets, two disjoint iff their coset sets are, so the")
print("      ordered disjoint block-block pair count is C(B,t/2)*C(B-t/2,t/2).")
print()
print(f"      {'n':<6}{'t':<4}{'B=n/2':<8}{'closed form':>14}"
      f"{'measured n_block':>18}   verdict")
allok = True
for n in (16, 32, 64, 128):
    rows = PRIOR["per_n_data"][str(n)]
    t = rows[0]["t"]
    B = n // 2
    cf = comb(B, t // 2) * comb(B - t // 2, t // 2)
    meas = {r["n_block_measured"] for r in rows}
    ok = (len(meas) == 1 and cf == meas.pop())
    allok &= ok
    print(f"      {n:<6}{t:<4}{B:<8}{cf:>14}{rows[0]['n_block_measured']:>18}"
          f"   {'MATCH' if ok else 'MISMATCH'}")
print(f"      ALL FOUR: {allok}")
print("      (the builder's asserted values 70 / 900900 / 215760 / 3812256 are")
print("       reproduced, and note the t's are NOT the same across these n:")
print("       t = 8, 8, 4, 4 -- which is the confound checked in section 5.)")

# ===================================================================== 2
rule("2. R112's STANDING RECOMMENDATION -- was it actioned?")

print("  BANKED, verbatim from the condensation row's note:")
print("    'R112 also spot-checked the post-fix estimator and found a THIRD")
print("     residual bug the builder did not catch: crystal_term sums over all")
print("     divisors E > q with E | n and E | t, so at n = 2^v an E-block")
print("     configuration is counted once per admissible E (crystal_term = 78")
print("     against the run's own n_block_measured = 70, at all 36 rows). ...")
print("     Recommendation on record: use n_block_measured, which the run")
print("     already computes exactly.'")
print()
src = open(os.path.join(REPO, "experiments", "threshold_slice_139.py")).read()
uses_ct = "crystal_term(n, t, q)" in src or "crystal_term(n, 4, 1)" in src
print(f"  THE NEW SCRIPT STILL USES crystal_term IN E: {uses_ct}")
print("  -> THE RECOMMENDATION WAS NOT ACTIONED.  It is now on its second")
print("     un-actioned round and is re-registered below rather than lost.")
print()
print("  MAGNITUDE, so the flag is proportionate.  crystal_term overcounts by")
print("  the higher-E block families.  At t = 4, q = 1 the admissible E are 2")
print("  and 4, so the overcount is the E=4 family:")
print(f"      {'n':<8}{'n_block (D=2)':>16}{'E=4 family':>14}"
      f"{'crystal_term':>16}{'relative':>12}")
for n in (64, 128, 256):
    t = 4
    nb = comb(n // 2, 2) * comb(n // 2 - 2, 2)
    e4 = comb(n // 4, 1) * comb(n // 4 - 1, 1)
    ct = nb + e4
    tot = comb(n, t) * comb(n - t, t)
    print(f"      {n:<8}{nb:>16}{e4:>14}{ct:>16}{e4/tot:>12.2e}")
print("  AT THE NEW CELLS THE ERROR IS ~1e-13 OF THE NUMERATOR AND CHANGES NO")
print("  REPORTED DIGIT.  The direction is unchanged from R112's finding (E is")
print("  made too SMALL, so the measured gap is reported SMALLER than the")
print("  truth -- conservative for the condensation headline).  THE FLAG IS")
print("  ABOUT HYGIENE, NOT ABOUT THIS ROUND'S NUMBERS.")

# ===================================================================== 3
rule("3. THE ORBIT QUANTIZATION -- is the ratio even a continuous quantity?")

print("  Every N_sporadic counts ORDERED pairs, and translations act freely on")
print("  colliding pairs (a translate of a colliding pair collides).  So counts")
print("  should be divisible by n, and by 2n once both orders are present.")
print()
print(f"  {'n':<6}{'log2E':>7}{'N':>10}{'N/n':>10}{'N/(2n)':>10}   integer?")
quant_ok = True
for (n, t, q, D, p, E, l2, N) in NEW:
    if N == 0:
        continue
    a, b = N / n, N / (2 * n)
    ok = (N % (2 * n) == 0)
    quant_ok &= ok
    print(f"  {n:<6}{l2:>7.2f}{N:>10,}{a:>10.1f}{b:>10.1f}   {ok}")
print(f"  ALL NONZERO COUNTS DIVISIBLE BY 2n: {quant_ok}")
print()
print("  CONSEQUENCE, AND IT IS THE ANSWER TO THE 'NOISE OR STRUCTURE'")
print("  QUESTION.  The count is an INTEGER NUMBER OF ORBITS times 2n.  Near")
print("  the crash that integer is SINGLE DIGITS, so the ratio cannot vary")
print("  smoothly -- it moves in steps of 2n/E:")
print()
print(f"  {'n':<6}{'log2E':>7}{'orbits':>9}{'one orbit = ':>14}{'ratio':>9}")
for (n, t, q, D, p, E, l2, N) in NEW:
    if n != 256:
        continue
    orb = N // (2 * n) if N else 0
    step = 2 * n / E
    print(f"  {n:<6}{l2:>7.2f}{orb:>9}{step:>14.4f}{(N/E if E else 0):>9.4f}")
print()
print("  SO AT log2E ~ 14 THE ENTIRE OBSERVED RANGE (ratio 0.09 to 0.89) IS")
print("  THREE TO THIRTY-FIVE ORBITS.  'Small-number noise' and 'arithmetic")
print("  structure' are not two competing explanations here: the count IS an")
print("  exact arithmetic function of p, and it IS a single-digit-to-low-double")
print("  -digit integer.  Both descriptions are true of the same object, and")
print("  the question as posed is not decidable by these data because there is")
print("  ONE PRIME PER log2E POINT -- no replicate at fixed E to separate a")
print("  trend from the spread across fields.")
print()
print("  -- AND THE QUANTUM HAS A CONSEQUENCE THE SLICE DID NOT NOTICE.")
print("  Measured per cell rather than assumed: the gcd of all nonzero counts,")
print("  over the PRIOR banked data as well as the new run.")
from math import gcd
from functools import reduce
print()
print(f"  {'n':<6}{'t':<4}{'#nonzero':>10}{'gcd of counts':>16}{'= n?':>7}{'= 2n?':>7}")
quanta = {}
for n in (16, 32, 64, 128):
    rows = PRIOR["per_n_data"][str(n)]
    t = rows[0]["t"]
    vals = [r["N_sporadic"] for r in rows if r["N_sporadic"]]
    g = reduce(gcd, vals)
    quanta[(n, t)] = g
    print(f"  {n:<6}{t:<4}{len(vals):>10}{g:>16,}{str(g==n):>7}{str(g==2*n):>7}")
for n in (128, 256):
    vals = [N for (a, t, q, D, p, E, l2, N) in NEW if a == n and N]
    g = reduce(gcd, vals)
    quanta[(n, 4, 'new')] = g
    print(f"  {n:<6}{4:<4}{len(vals):>10}{g:>16,}{str(g==n):>7}{str(g==2*n):>7}"
          f"   [NEW RUN]")
print()
print("  THE QUANTUM IS NOT UNIFORMLY 2n -- IT IS CELL-DEPENDENT, and asserting")
print("  2n from the new run alone would have been wrong: the banked n=16 cell")
print("  contains N = 688 = 16 x 43, divisible by n and NOT by 2n.  So the")
print("  correct statement is that the counts are divisible by AT LEAST n, and")
print("  the observed quantum per cell is measured above, not assumed.")
print()
print("  NOW THE CONSEQUENCE.  If the quantum Q exceeds E, then the ONLY")
print("  attainable ratios are 0 and >= Q/E > 1: there is NO 'small but")
print("  nonzero' option, and a crash to exactly 0 is FORCED BY ARITHMETIC")
print("  rather than evidence of condensation.  Checked at every banked and")
print("  new crash point:")
print()
print(f"  {'cell':<14}{'point':<14}{'E':>12}{'quantum Q':>12}{'Q/E':>9}   verdict")
pts = [
    ("n=16,t=8", "first zero", 9.86, quanta[(16, 8)]),
    ("n=16,t=8", "last nonzero", 22.2, quanta[(16, 8)]),
    ("n=32,t=8", "first zero", 4203.7, quanta[(32, 8)]),
    ("n=64,t=4", "first zero", 865.9, quanta[(64, 4)]),
    ("n=128,t=4", "first zero", 9248.1, quanta[(128, 4)]),
    ("n=256,t=4", "first zero", 11190.5, quanta[(256, 4, 'new')]),
    ("n=256,t=4", "lowest E", 217.1, quanta[(256, 4, 'new')]),
    ("n=256,t=4", "2nd lowest", 477.7, quanta[(256, 4, 'new')]),
]
for cell, pt, E, Q in pts:
    r = Q / E
    v = ("FORCED -- no nonzero value below ratio 1 exists" if r > 1
         else ("COARSE -- fewer than 5 nonzero values below ratio 1" if r > 0.2
               else "fine -- many values available"))
    print(f"  {cell:<14}{pt:<14}{E:>12.1f}{Q:>12,}{r:>9.3f}   {v}")
print()
print("  THIS IS A REAL QUALIFICATION OF THE BANKED HEADLINE, AND IT LANDS ON")
print("  THE SMALLEST CELL: at n=16 the banked 'crash to zero at E = 9.86' is")
print("  a point where ONE ORBIT ALREADY EXCEEDS E BY 1.6x, so 0 is the only")
print("  attainable value under ratio 1 and the crash there carries much less")
print("  information than the phrase 'crashes to exactly zero' suggests.  The")
print("  SAME applies to the two lowest-E points of the new n=256 sweep.")
print("  WHAT SURVIVES UNTOUCHED: the crash points where Q/E is small --")
print("  n=32, n=64, n=128 and n=256's OWN first zero at E = 11,190, where the")
print("  quantum is 4.6% of E and hundreds of nonzero values were available.")
print("  THE CONDENSATION HEADLINE IS NOT OVERTURNED; ITS WEAKEST CELLS ARE.")
print()
print("  AND THE CORPUS HAS ALREADY RULED ON THE INTERPRETATION.  Banked in")
print("  the condensation row, verbatim: 'R112 adjudicated the tempting reading")
print("  of that noise and KILLED it as a pun: varying p does not break")
print("  translation invariance, so R105's no-symbol mechanism does not apply")
print("  and this is ORDINARY INSTANCE-TO-INSTANCE ARITHMETIC FLUCTUATION")
print("  ACROSS FIELDS, NOT a third transition type.'  THE NEW DATA IS A")
print("  FOURTH INSTANCE OF AN ALREADY-ADJUDICATED PHENOMENON.  What is new is")
print("  only the QUANTIZATION SCALE, which R112 did not state.")

# ===================================================================== 4
rule("4. THE CRASH BRACKET ACROSS n -- is its location in log2 E n-stable?")

cw = PRIOR["crash_windows"]
print("  BANKED BRACKETS (from results_r139_feasibility_slice.json), plus the")
print("  new n=256 bracket from this run:")
print()
print(f"  {'n':<6}{'t':<4}{'t/n':>9}{'last nonzero':>15}{'first zero':>13}")
tab = []
for n in (16, 32, 64, 128):
    t = PRIOR["per_n_data"][str(n)][0]["t"]
    lo = cw[str(n)]["last_nonzero"]["log2_E"]
    hi = cw[str(n)]["first_zero"]["log2_E"]
    tab.append((n, t, lo, hi))
    print(f"  {n:<6}{t:<4}{t/n:>9.4f}{lo:>15.2f}{hi:>13.2f}")
tab.append((256, 4, 13.73, 13.45))
print(f"  {256:<6}{4:<4}{4/256:>9.4f}{13.73:>15.2f}{13.45:>13.2f}   [NEW]")
print()
print("  AT MATCHED t = 4 (n = 64, 128, 256) the last-nonzero log2E runs")
print("    10.90  ->  14.31  ->  13.73")
print("  UP BY 3.4, THEN DOWN BY 0.6.  NOT MONOTONE, so THE BRACKET'S LOCATION")
print("  IN log2 E IS NOT n-STABLE, and the new point does not make it so.")
print()
print("  THE PRIOR ARTIFACT ALREADY SAID THIS, verbatim from its own headline:")
print("    'The crash threshold (in log2(E) terms) does NOT show a clean")
print("     monotone trend across n=16,32,64,128 at this resolution ... breaking")
print("     any naive \"crash threshold shrinks with n\" story ... a real open")
print("     question about how (or whether) the crash threshold scales, not")
print("     resolved by reaching n=128.'")
print("  ADDING n=256 LEAVES THAT SENTENCE TRUE WITH ONE MORE POINT IN IT.")
print()
print("  A DISCREPANCY IN THE PRIOR ARTIFACT, FLAGGED SO IT IS NOT INHERITED:")
print(f"    its crash_windows block gives n=16 as "
      f"{cw['16']['last_nonzero']['log2_E']:.2f} -> "
      f"{cw['16']['first_zero']['log2_E']:.2f},")
print("    while ITS OWN headline four_n_table and the BANKED LEDGER ROW both")
print("    say n=16 crashes 'log2 E 4.47->3.30'.  Those are different numbers")
print("    for the same cell.  Neither is used in this round's verdict; a")
print("    future round citing an n=16 bracket must resolve which is stale.")

# ===================================================================== 5
rule("5. THE t/n CONFOUND -- banked twice, and the new comparison against it")

print("  BANKED, verbatim from the condensation row:")
print("    'WHAT MUST NOT BE CLAIMED, and is fenced here rather than in a")
print("     footnote: THE THREE-POINT n-TREND IS CONFOUNDED.  The three cells")
print("     are UNMATCHED -- t/n = 0.5, 0.25, 0.0625 -- so they differ in the")
print("     occupancy ratio as well as in n ... This is R103.4's confound")
print("     appearing a second time.  A trend needs MATCHED t/n and q.'")
print("  AND, on what would settle it:")
print("    'the decisive continuation is the RATE, not more primes -- harith =")
print("     I(0) > 0 is a statement about how log(count/E) scales, so it needs")
print("     n swept with t/n AND q held fixed.'")
print()
print("  THE NEW COMPARISON: n = 128 vs n = 256, BOTH AT t = 4, q = 1.")
print(f"     t/n at n=128 : {4/128:.6f}")
print(f"     t/n at n=256 : {4/256:.6f}   -- HALVED, not held fixed")
print("  SO THE CONFOUND IS NOT REMOVED.  t is held fixed, which is precisely")
print("  what makes t/n move; the banked requirement is the opposite.  A")
print("  matched-t/n partner for (128, t=4) is (256, t=8), which this slice")
print("  did not run.")
print()
print("  THIS IS R103.4's CONFOUND APPEARING A **THIRD** TIME, and the corpus")
print("  has now flagged it in three consecutive deliveries on the same ticket.")

# ===================================================================== 6
rule("6. THE CROSS-n CLAIM AT FIXED log2E -- what it does and does not show")

print("  THE CLAIM: at log2E ~ 13.45, n=128 still shows ratio 0.80 nonzero")
print("  where n=256 is exactly 0, so 'the collapse sharpens with n at fixed")
print("  expected count'.  The two data points are real:")
print("     n=128  p=8,885,556,737  log2E=13.46  N=8,960  ratio=0.7955")
print("     n=256  p=2,562,573,540,097 log2E=13.45  N=0    ratio=0")
print()
print("  IS FIXED log2E THE HONEST COMPARISON?  YES, and for a stated reason:")
print("  the question is whether the TRUE count tracks its FIRST-MOMENT")
print("  prediction, so holding the first-moment prediction fixed is exactly")
print("  the controlled comparison.  Fixed p would compare different points of")
print("  the same curve and would be the wrong control.  SO ITEM (a)'s FIRST")
print("  SUB-QUESTION RESOLVES IN FAVOUR OF FIXED log2E.")
print()
print("  BUT THE COMPARISON STILL DOES NOT SUPPORT THE CLAIM, FOR THREE")
print("  INDEPENDENT REASONS, ANY ONE OF WHICH IS SUFFICIENT:")
print()
print("   (i) t/n IS NOT MATCHED (section 5).  The banked fence forbids reading")
print("       an n-trend off unmatched cells, and this pair is unmatched.")
print()
print("   (ii) ONE PRIME PER POINT, IN A REGIME WHOSE NEIGHBOURS SWING BY 12x.")
print("       At n=256 the three points bracketing the crash are, in orbits:")
for (n, t, q, D, p, E, l2, N) in NEW:
    if n == 256 and 13.4 < l2 < 14.4:
        print(f"         log2E {l2:.2f}   N = {N:>6,}   orbits = {N//(2*n) if N else 0:>3}"
              f"   ratio = {N/E:.4f}")
print("       The counts immediately above the zero are 35, 3 and 10 orbits --")
print("       the sequence had ALREADY been as low as 3 orbits at 14.02 and")
print("       then RECOVERED to 10.  A single prime returning 0 at 13.45 is")
print("       therefore one draw from a sequence that fluctuates by an order of")
print("       magnitude between neighbours; the 'first zero' is NOT resolved")
print("       against that fluctuation, and the honest bracket is wider than")
print("       the reported one 13.73 -> 13.45.")
print()
print("   (iii) THE AGGREGATE DOES NOT SUPPORT IT.  If the collapse sharpened")
print("       with n, the crash would happen EARLIER -- i.e. at a HIGHER log2E")
print("       -- for larger n at matched t.  Section 4 measured the last")
print("       nonzero at 10.90 -> 14.31 -> 13.73 for n = 64, 128, 256: it")
print("       RISES THEN FALLS.  Non-monotone, so the three matched-t cells")
print("       neither confirm nor refute sharpening; they under-determine it.")
print()
print("  WHAT DOES SURVIVE, AND IT IS WORTH BANKING: the five zeros at n=256")
print("  below log2E = 13.45 are a FIFTH CELL CONFIRMING CONDENSATION -- the")
print("  true count is exactly 0 while the annealed prediction is still ~1.1e4.")
print("  That is the measurement R85/R86 registered #139 to make, and it is")
print("  now made at n = 256.  A CONFIRMATION AT A LARGER n, NOT A TREND.")

# ===================================================================== 7
rule("7. THE COUNTING LAW AT FULL STRENGTH -- does BIT-GAIN move?")

print("  WHAT THE MEASUREMENT IS.  N_sporadic vs E[N_sporadic] at finite")
print("  (n,t,q,p).  This IS the prize quantity's own census -- not a lens on")
print("  it, not a renaming.  So the counting law must be applied at full")
print("  strength and NOT waved through as 'another family-B phrasing'.")
print()
print("  WHAT IT CONSTRAINS.  Exactly this: at the sixteen (n,t,q,p) cells")
print("  reported, the true count takes the stated exact values.  Those are")
print("  facts and they are not in dispute.")
print()
print("  WHAT IT DOES NOT CONSTRAIN.  harith is I(0) > 0, a statement about")
print("  HOW log(count/E) SCALES.  A crash at finite n is consistent with")
print("  I(0) > 0 AND with I(0) = 0 plus a finite-n artefact; the banked row")
print("  says so itself ('the decisive continuation is the RATE').  AND THE")
print("  ROUTE FROM THESE NUMBERS TO A RATE IS BLOCKED BY THE SAME CONFOUND")
print("  THAT BLOCKS THE TREND: a rate needs n swept at matched t/n, and this")
print("  slice does not supply one.  So the very defect found in section 5 is")
print("  also the reason BIT-GAIN cannot move.")
print()
print("  THE ASYMMETRY THAT MAKES THIS ZERO AND NOT SMALL-POSITIVE.  R85")
print("  banked that a CONCENTRATION result would DISPROVE harith.  So each")
print("  cell is a FALSIFICATION TEST THAT COULD HAVE FIRED AND DID NOT.  A")
print("  failed falsification removes a way the conjecture could have died; it")
print("  supplies no constraint, no bound and no computation on the")
print("  fibre-vs-block gap itself.  THE GATE IS ABOUT BITS PASSED TO THE GAP,")
print("  AND A SURVIVED TEST PASSES NONE.")
print()
print("  VERDICT: BIT-GAIN 0.0000.  The coordinator's expectation is confirmed,")
print("  and it was checked rather than inherited -- the check being that the")
print("  only route to a nonzero figure (a rate) is closed by section 5.")

# ===================================================================== 8
rule("8. REGISTERED FOLLOW-UP -- what the next slice needs, with costs")

print("  THE ONE THAT MATTERS, and it is the banked one, not a new idea:")
print("  n SWEPT AT MATCHED t/n AND q.  Concretely, to pair with (128, t=4):")
print("      (256, t=8, q=1)   t/n = 0.03125, matching (128, t=4) exactly")
print()
print("  COST, from the builder's own measured rates.  The numpy engine's")
print("  per-cell cost is dominated by C(n,t) leaves (one int64 each, sorted):")
print(f"      {'cell':<16}{'C(n,t)':>18}{'x n=256,t=4':>14}{'est/cell':>12}"
      f"{'peak RSS':>12}")
base = comb(256, 4)
base_s, base_gb = 56.0, 1.5
for (n, t) in [(256, 4), (256, 6), (256, 8), (512, 4)]:
    L = comb(n, t)
    f = L / base
    print(f"      n={n},t={t}".ljust(16) + f"{L:>18,}{f:>14.1f}"
          f"{f*base_s/3600:>11.1f}h{f*base_gb:>11.1f}G")
print()
print("  SO THE MATCHED-t/n PARTNER (256, t=8) IS NOT AFFORDABLE BY THIS")
print("  ENGINE: C(256,8) = 4.1e14 leaves is 2.3 MILLION times the n=256,t=4")
print("  cell, and the sorted-array trick does not help because the cost is")
print("  the leaf count itself.  THE HONEST CONCLUSION IS THAT THE DECISIVE")
print("  CONTINUATION IS NOT A BIGGER SLICE OF THE SAME KIND -- it needs a")
print("  method that does not enumerate leaves, or a different matched pair")
print("  low enough to enumerate:")
print(f"      (64, t=2) & (128, t=4) : t/n = 0.03125 both, "
      f"C(64,2)={comb(64,2):,} and C(128,4)={comb(128,4):,}")
print(f"      (32, t=2) & (64, t=4)  : t/n = 0.0625 both,  "
      f"C(32,2)={comb(32,2):,} and C(64,4)={comb(64,4):,}")
print("  BOTH ARE CHEAP.  THEY GO DOWNWARD IN n RATHER THAN UPWARD, WHICH IS")
print("  THE POINT: a two-point matched-t/n rate at small n is worth more than")
print("  a fifth unmatched confirmation at large n, because it is the only one")
print("  of the two that the banked fence permits to be read as a trend.")
print("  CAVEAT TO REGISTER WITH IT: t = 2 may be degenerate (a 2-subset pair")
print("  census is a very thin object) and that must be checked BEFORE the")
print("  run, not after -- if it degenerates, the matched ladder needs")
print("  (64,t=4)&(128,t=8), and C(128,8) = 1.4e12 is again out of reach.")
print()
print("  SECOND, CHEAP, AND INDEPENDENT: REPLICATES AT FIXED log2E.  Section 3")
print("  showed the slice has ONE PRIME PER POINT while the count swings 12x")
print("  between neighbours.  Three to five primes at the SAME log2E, at")
print("  n=128 where a cell costs ~3s, would cost minutes and would convert")
print("  'first zero at 13.45' from a single draw into a distribution.  THIS")
print("  IS THE HIGHEST VALUE PER SECOND OF ANYTHING ON THIS LIST.")
print()
print("  THIRD: q > 1 IS UNTOUCHED BY THIS SLICE and every cell here is q = 1,")
print("  D = 2.  The banked fence requires q held fixed for a trend, which it")
print("  is; but nothing here says whether the crash is a q = 1 phenomenon.")
print("  Registered as OPEN, not as a recommendation, because the q > 1 cost")
print("  is unestimated by this round.")
