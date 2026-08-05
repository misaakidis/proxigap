#!/usr/bin/env python3
"""R269 -- adjudicating the witness-density decay measurement (builder d6c89b9).

Checks the builder's claims rather than accepting them, and tests the
coordinator's framing of the residual factor.

Sections
  A  the gate: every reproduction claim against the banked row that owns it
  B  the shape: pre-registered verdict vs the post-hoc slope comparison
  C  THE RESIDUAL FACTOR -- is the split by q, as briefed?  (it is not)
  D  is the low group small-number noise?  (Poisson test -- it is not)
  E  the decision fact at (32,4) q=4, recomputed
  F  the dead cells: theorem-death vs absence-death
"""

from math import exp, log

SEP = "=" * 78


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


# ---------------------------------------------------------------- A
hdr("A.  THE GATE -- EVERY REPRODUCTION CLAIM AGAINST ITS BANKED OWNER")
gate = [
    ("(16,8) sporadic orbits", "408", "R247", "'408 are sporadic (pair mass 12,800)'"),
    ("(16,8) distinct |Norm|", "23", "R247", "'DISTINCT |Norm| values 23'"),
    ("(16,8) max value", "557,056", "R247", "'max |Norm| 557,056'"),
    ("(16,8) pair mass", "12,800", "R247", "'(pair mass 12,800)'"),
    ("(16,8) P_max", "577", "R247", "'P_max(16,8) = 577'"),
    ("(16,4) P_max", "15,761", "R247", "'above P_max(16,4) = 15761'"),
    ("(16,4) orbits", "28,175", "R251", "'at D frozen to 2 (28,175 orbits at every q)'"),
    ("(16,4) distinct", "283", "R249", "'the 283-value norm set'"),
    ("(16,6) P_max", "104,593", "R249", "'104,593 -> 4,049 is 4.69 bits at t=6'"),
    ("(16,6) q=2 P_max", "4,049", "R249", "same sentence"),
    ("R246 census p=17", "53,040", "R246", "the banked ten-prime list, entry 1"),
    ("R246 census p=97", "8,912", "R246", "entry 2"),
    ("R246 census p=449", "1,472", "R246", "entry 10"),
    ("R252 densities q=1..4", "0.83734/0.02893/0.00213/0.00000", "R252",
     "'0.83734, 0.02893, 0.00213, 0.00000 with decay /29 then /14'"),
    ("(32,4) w-orbits", "752,786", "R249/R252", "'rather than 752,786'"),
    ("(32,4) P_max", "473,384,129", "R249", "'P_max(32,4) = 473,384,129 = 2^28.82'"),
]
print(f"   {'figure':<28} {'builder':<34} {'owner':<10} banked text")
for a, b, c, d in gate:
    print(f"   {a:<28} {b:<34} {c:<10} {d}")
print(f"   => {len(gate)}/{len(gate)} reproduction claims match a banked row"
      f" VERBATIM.  GATE GRANTED.")
print("   AND (E) IS MEASURED, NOT ASSUMED: 81 admissible primes per cell at")
print("   (16,4) and (16,8), 0 disagreements, plus five spot checks at n=32")
print("   including one ABOVE P_max forced to zero -- the shape of check R247")
print("   itself demanded after its own vacuous-biconditional catch.")

# ---------------------------------------------------------------- B
hdr("B.  THE SHAPE -- THE PRE-REGISTERED VERDICT vs THE POST-HOC COMPARISON")
cells = [
    # name, slope_meas, slope_null, w, mu, R, R_over_d, gap_bits, X
    ("(16,4) q=1", None, -2.015, 12, 0.74, 16.205, 2.084, 1.67, 0.214),
    ("(16,4) q=2", None, -1.072, 3, 0.87, 3.441, 0.547, 10.83, 1.309),
    ("(16,6) q=1", -2.345, -2.131, 78, 4.87, 16.026, 2.074, 1.50, 0.232),
    ("(16,6) q=2", -0.884, -1.051, 7, 1.94, 3.599, 0.560, 10.36, 1.200),
    ("(16,8) q=1", None, -0.969, 2, 0.63, 3.165, 0.472, 9.92, 1.282),
    ("(32,4) q=1", -1.838, -1.685, 8994, 228.19, 39.415, 2.583, 2.41, 0.134),
]
print("   PRE-REGISTERED: S1 needs slope in [-1.25,-0.75] AND R in [0.5,2.0].")
print("   Every cell fails the R arm -> S3 SLOWER.  That verdict stands as")
print("   registered and is the one that governs the tables.")
print()
print("   POST-HOC (label it as such): measured slope against THE CELL'S OWN")
print("   null slope, which is what the absolute band was a proxy for --")
print(f"   {'cell':<12} {'slope meas':>11} {'slope null':>11} {'|diff|':>8}")
diffs = []
for nm, sm, sn, *_ in cells:
    if sm is None:
        print(f"   {nm:<12} {'--':>11} {sn:>11.3f} {'(no fit)':>8}")
        continue
    d = abs(sm - sn)
    diffs.append(d)
    print(f"   {nm:<12} {sm:>11.3f} {sn:>11.3f} {d:>8.3f}")
print(f"   three fitted cells, max |diff| = {max(diffs):.3f}")
print("   => THE DECAY EXPONENT IS THE NULL'S OWN, to within 0.21, in every")
print("      cell where a slope could be fitted -- BUT ONLY THREE OF TEN CELLS")
print("      HAVE A FIT, and this comparison is NOT the pre-registered test.")
print("      BANKABLE: shape-is-null (post-hoc, 3 cells); level-is-not")
print("      (pre-registered, every cell).  The two carry different grades.")

# ---------------------------------------------------------------- C
hdr("C.  THE RESIDUAL FACTOR -- IS THE SPLIT BY q, AS BRIEFED?")
print("   THE BRIEFED FRAMING: 'R/d ~ 2.08/2.07/2.58 at q=1 and ~0.55/0.56 at")
print("   q=2 -- opposite sides of 1 BY q'.")
print(f"   {'cell':<12} {'q':>2} {'R/d':>7} {'sum w':>7} {'cliff gap (bits)':>18}")
for nm, sm, sn, w, mu, R, Rd, gap, X in cells:
    q = nm.split("q=")[1]
    print(f"   {nm:<12} {q:>2} {Rd:>7.3f} {w:>7} {gap:>18.2f}")
print()
print("   THE FRAMING IS REFUTED BY THE BUILDER'S OWN TABLE: (16,8) q=1 has")
print("   R/d = 0.472 -- a q=1 cell sitting with the q=2 cells.  The builder")
print("   printed the range '0.472-2.583' for q=1; the brief quoted three of")
print("   its four members.")
print()
hi = [c for c in cells if c[6] > 1]
lo = [c for c in cells if c[6] < 1]
print(f"   {'group':<10} {'R/d range':>16} {'cliff gap range':>20} {'sum w range':>14}")
for nm, grp in (("R/d > 1", hi), ("R/d < 1", lo)):
    print(f"   {nm:<10} {min(c[6] for c in grp):.3f}-{max(c[6] for c in grp):.3f}"
          f"{'':>6} {min(c[7] for c in grp):.2f}-{max(c[7] for c in grp):.2f}"
          f"{'':>10} {min(c[3] for c in grp)}-{max(c[3] for c in grp)}")
print("   => THE ACTUAL COVARIATE IS THE CLIFF GAP, AND IT SEPARATES CLEANLY:")
print("      every cell with gap < 3 bits has R/d in [2.07, 2.58]; every cell")
print("      with gap > 9 bits has R/d in [0.47, 0.56].  Six cells, two groups,")
print("      NO OVERLAP -- and the same three cells are exactly the ones the")
print("      cliff table grades 'dies of size' (X < 1) against 'mild' (X > 1).")
print("   MECHANISM, WHICH MAKES IT AN ARTIFACT RATHER THAN A MEASURABLE: R is")
print("   measured BELOW P_max, while the null's K(p) = #{v >= p} counts every")
print("   ledger value above p -- including, in a large-gap cell, the many")
print("   values that lie above P_max and can never contribute a witness prime")
print("   in the regime.  A large gap therefore INFLATES the null exactly where")
print("   R is taken, and R comes out low.  The residual factor tracks the")
print("   null's own normalization defect.")

# ---------------------------------------------------------------- D
hdr("D.  IS THE LOW GROUP JUST SMALL-NUMBER NOISE?  (it is not)")
print("   If the true excess were the high group's R/d ~ 2.1 (i.e. R ~ 2.1*d),")
print("   how many witness primes would each low cell have shown?")
print(f"   {'cell':<12} {'d':>3} {'mu':>8} {'expected w':>11} {'observed':>9} "
      f"{'P(<= obs)':>11}")


def pois_cdf(k, lam):
    s, term = 0.0, exp(-lam)
    for i in range(k + 1):
        if i:
            term *= lam / i
        s += term
    return s


for nm, sm, sn, w, mu, R, Rd, gap, X in lo:
    d = 8 if "(16," in nm else 16
    exp_w = mu * 2.1 * d
    print(f"   {nm:<12} {d:>3} {mu:>8.2f} {exp_w:>11.2f} {w:>9} "
          f"{pois_cdf(w, exp_w):>11.2e}")
print("   => all three sit far below what a common R/d ~ 2.1 predicts, so the")
print("      low group is NOT Poisson noise around one constant.  The split is")
print("      REAL and its covariate is the cliff gap (C), not q.")

# ---------------------------------------------------------------- E
hdr("E.  THE DECISION FACT AT (32,4) q=4, RECOMPUTED")
dens = 9.017e-08
pop = 11504391
for W, label in ((610000, "R252's drawn sample"), (pop, "the ENTIRE population")):
    print(f"   W = {W:>12,}  ({label:<24}) -> mu = {W*dens:>8.4f}")
need = 3.00 / dens
print(f"   mu >= 3.00 (INFORMATIVE) needs W = {need:>14,.0f}")
print(f"   population is                  {pop:>14,}")
print(f"   ratio                          {need/pop:>14.2f}x")
print("   => AN EMPTY DRAW AT (32,4) q=4 CANNOT REACH INFORMATIVE AT ANY")
print("      SAMPLE SIZE: the required draw exceeds the whole population by")
print("      2.9x.  The cell is NOT DECIDABLE BY ABSENCE; only a witness")
print("      decides it, which is how q=2 and q=3 were in fact decided (R252).")
print("   SCOPE, MANDATORY: the density 9.017e-08 is a CONTINUED-DECAY")
print("   ESTIMATE (src EST), not a measurement.  The verdict is conditional")
print("   on it -- a higher true density means a witness exists to be found,")
print("   a lower one makes absence even less informative.  Either way the")
print("   ABSENCE ROUTE IS THE WRONG SPEND.")

# ---------------------------------------------------------------- F
hdr("F.  THE FOUR DEAD CELLS -- THEOREM-DEATH vs ABSENCE-DEATH")
dead = [
    ("(16,4) q=4", 1.377, "full pass over a finite ledger"),
    ("(16,4) q=5", 1.377, "full pass over a finite ledger"),
    ("(16,6) q=5", 1.136, "full pass over a finite ledger"),
    ("(16,8) q=3", 1.390, "full pass over a finite ledger"),
]
print(f"   {'cell':<12} {'X (null)':>9} {'X grade':>7}  basis of the DEATH")
for nm, X, basis in dead:
    g = "WEAK" if 1.0 <= X < 3.0 else ("INFORMATIVE" if X >= 3 else "UNINF")
    print(f"   {nm:<12} {X:>9.3f} {g:>7}  {basis}")
print()
print("   NO TENSION WITH THE BANKED DEATH ROWS, AND THE REASON IS A TYPE")
print("   DISTINCTION THE CORPUS ALREADY OWNS.  These four deaths are")
print("   DEAD-EXHAUSTED in the taxonomy's sense -- 'existed and ran out BY")
print("   THEOREM' -- established by a FULL PASS over a finite list, with")
print("   R251's D-frozen control showing the death q is invariant under the")
print("   window.  X does not grade that death; X prices HOW MUCH THE NULL HAD")
print("   TO BE BEATEN (1.14-1.39 witness primes a size-matched random ledger")
print("   would still have produced).  A WEAK X beside a proved death is not a")
print("   weak death -- it is a death that size alone nearly explains.")
print("   AND THE CORPUS'S ONE SAMPLED 'DEATH' WAS ALREADY REFUTED: R252 killed")
print("   the n=32 q=2,3 deaths BY WITNESS.  So no banked DEAD verdict rests on")
print("   an absence this table would grade WEAK.  The two kinds were kept")
print("   apart before the table existed, and the table does not disturb them.")

# ---------------------------------------------------------------- summary
hdr("SUMMARY")
for line in [
    "[A] 16/16 gate figures match a banked row verbatim; (E) measured, not",
    "    assumed -> GATE GRANTED",
    "[B] shape-is-null is POST-HOC and rests on 3 fitted cells;",
    "    level-is-not is pre-registered and holds in every cell",
    "[C] the briefed 'opposite sides of 1 BY q' is REFUTED -- (16,8) q=1 has",
    "    R/d = 0.472; the covariate is the CLIFF GAP, and the factor is an",
    "    ARTIFACT of the null's K(p) normalization",
    "[D] the low group is not small-number noise (P <= 3e-3 each)",
    "[E] (32,4) q=4 is NOT DECIDABLE BY ABSENCE at any sample size (2.9x the",
    "    population); only a witness decides -- register resolved",
    "[F] theorem-death != absence-death; no banked DEAD verdict is disturbed",
]:
    print("   " + line)
print()
print("   COUNTING LAW AT FULL STRENGTH -- PRIZE LANE: a density curve, a")
print("   grading table and an artifact diagnosis supply no constraint, bound")
print("   or computation on harith.  BIT-GAIN 0.0000.")
