#!/usr/bin/env python3
"""R286 -- adjudicating the LEH toy (builder 524d065): is the null repair
FORCED BY THEOREM or FITTED?

  A  THE FORCED-RATE DERIVATION, re-derived and matched against NULL-C
  B  THE FITTED-VS-FORCED TEST: free parameters, counted
  C  THE POWER AUDIT -- what the CONSISTENT verdict actually rests on
  D  THE GATE IS BANKED (R269 item d), not invented for this round
  E  THE ASYMMETRY, stated explicitly, and the incentive it must survive
"""

import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()
out = open(os.path.join(ROOT, "experiments", "leh_toy_frobenius_out.txt"),
           encoding="utf-8").read()


def st(cid):
    return L[cid]["statement"] if cid in L else ""


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<54} got={str(got):<17} want={str(want):<17} "
          f"CONSISTENT={got == want}")


# ---------------------------------------------------------------------------
rule("A  THE FORCED RATE, RE-DERIVED HERE AND MATCHED AGAINST NULL-C")

print("  THE DERIVATION, from the SAME abelian-splitting theorem that gives")
print("  R282's T1/T2 -- nothing new is assumed:")
print("    Q(zeta_n)/Q is abelian; an odd p is unramified with residue")
print("    degree f = ord_n(p); there are EXACTLY phi(n)/f primes above p,")
print("    each of absolute norm p^f.  For an ideal drawn 'fairly', the")
print("    chance a GIVEN prime P above p divides it is 1/N(P) = p^-f, so")
print("    the chance SOME prime above p divides it is (phi/f) * p^-f.")
print("  THE RATE IS THEREFORE A FUNCTION OF (n, p) ALONE.  Re-derived and")
print("  checked against the builder's exhibited NULL-C column at")
print("  (16,4) q=1, f = 4, classes {3,5,11,13} (one prime per class):")

phi, f = 8, 4
primes = [3, 5, 11, 13]
rate = [(phi / f) * p ** (-f) for p in primes]
tot = sum(rate)
nullC_builder = [695.7, 90.2, 3.8, 2.0]
scale = sum(nullC_builder)
pred = [r / tot * scale for r in rate]
print()
print("      p    (phi/f)p^-f      predicted here   builder NULL-C   ratio")
ok = True
for p_, r_, pr_, bd_ in zip(primes, rate, pred, nullC_builder):
    rr = pr_ / bd_
    ok &= abs(rr - 1) < 0.03
    print(f"    {p_:>3}   {r_:>13.8f}   {pr_:>14.1f}   {bd_:>14.1f}   "
          f"{rr:>5.3f}")
row("re-derived NULL-C matches the builder's to <3%", ok, True)
row("the 3-vs-13 spread the builder calls '350-fold'",
    round(rate[0] / rate[3]), 353)
print("  THE COLUMN REPRODUCES FROM THE THEOREM ALONE.  NULL-A treats these")
print("  four classes as EQUAL; the splitting theorem says they differ by")
print("  348x; and the observed counts (720, 48, 0, 0) follow the THEOREM,")
print("  not the pool.  NULL-A was pricing the splitting theorem -- exactly")
print("  the failure mode R279's rule names.")

# ---------------------------------------------------------------------------
rule("B  THE FITTED-VS-FORCED TEST -- free parameters, counted")

print("  THE TEST THAT DECIDES THE ROUND: a repair is FORCED if it")
print("  introduces NO quantity chosen after seeing the data.  Counting the")
print("  free parameters of each added conditioning:")
print()
print("   REPAIR 1 -- the forced rate (phi/f) p^-f:")
print("     inputs: n (the cell), p (the prime).  Both fixed before any")
print("     measurement.  FREE PARAMETERS: 0.  It is the same theorem as")
print("     T1/T2, applied to the RATE rather than to the multiplicity and")
print("     the class -- and T1/T2 were already IN the registered null, so")
print("     omitting the rate was an INCOMPLETE application of a theorem the")
print("     null already invoked, not a new assumption.")
print()
print("   REPAIR 2 -- the support unit (count distinct primes, not")
print("     incidences):")
print("     the incidence unit multiplies one arithmetic event by the number")
print("     of orbits sharing it -- measured here at 16x to 1700x -- and")
print("     R246 banks that block structure as super-Poisson.  The support")
print("     unit is the SAMPLING-UNIT correction R279 itself made (pairs ->")
print("     distinct delta -> orbits) and R285 re-made.  FREE PARAMETERS: 0.")
row("the builder measured the orbits-per-prime inflation",
    "orbits per prime" in out, True)
row("  and it spans 16x to 1700x", "1700.0" in out and "16.0" in out, True)
print()
print("  BOTH REPAIRS HAVE ZERO FREE PARAMETERS AND BOTH ARE INSTANCES OF")
print("  RULES THE CORPUS ALREADY BANKS.  VERDICT: FORCED, NOT FITTED.")

# ---------------------------------------------------------------------------
rule("C  THE POWER AUDIT -- what the CONSISTENT verdict rests on")

row("testable (mu >= 3) classes, builder's count",
    "TESTABLE (mu >= 3.00) non-split classes: 4 of 164" in out, True)
row("f-groups with >= 2 testable classes",
    "f-groups with >= 2 testable classes: 1" in out, True)
row("the single surviving group is (32,4) q=1, f=2",
    "(32,4) q=1   2           [15, 17, 31]   0.341" in out, True)
print()
print("  SO THE REPAIRED TEST'S POSITIVE VERDICT RESTS ON ONE f-GROUP OF")
print("  THREE CLASSES AT ONE CELL, WITH D = 0.341 AGAINST A BAND OF 0.50.")
print("  4 of 164 classes clear the informativeness gate; 160 are absences")
print("  the program's own rule declares UNINFORMATIVE.  THE TOY HAS ALMOST")
print("  NO POWER, and the builder says so ('a WEAK leg').  GRADED HERE:")
print("  E1's first measured leg is ONE GROUP -- consistent with the")
print("  hypothesis, and consistent with a great many other hypotheses.")
print("  IT IS NOT EVIDENCE FOR E1; IT IS THE ABSENCE OF EVIDENCE AGAINST")
print("  IT, AT ONE PLACE.  The distinction is the whole grade.")

# ---------------------------------------------------------------------------
rule("D  THE GATE IS BANKED, NOT INVENTED FOR THIS ROUND")

row("R269's threshold rule is banked in ROUTES",
    "mu >= 3.00 INFORMATIVE; 1.00 <= mu < 3.00 WEAK" in routes, True)
row("R269's rule is the program's STANDING rule for absences",
    "THE PROGRAM'S STANDING RULE FOR ABSENCE VERDICTS" in routes, True)
print("  THE GATE THAT MAKES 160 CLASSES UNTESTABLE IS R269's OWN, FIXED")
print("  LONG BEFORE THIS MEASUREMENT AND CALIBRATED THERE ON TWO")
print("  INDEPENDENT PRIOR VERDICTS.  Using it here is not a convenience:")
print("  it is the rule that FORBIDS reading 160 empty classes as bias, and")
print("  it cuts against the builder's own registered verdict.")

# ---------------------------------------------------------------------------
rule("E  THE ASYMMETRY, STATED EXPLICITLY")

print("  THE QUESTION: R279's rule killed R279's unit-part finding and")
print("  R285's witness finding by ADDING conditioning.  Here the same rule")
print("  RESCUES a finding, turning BIASED into CONSISTENT.  Is that")
print("  legitimate?")
print()
print("  YES, AND THE RULE WOULD NOT BE A RULE OTHERWISE.  R279's rule says")
print("  A NULL MUST CARRY THE STRUCTURE THE MEASUREMENT'S OBJECT IS FORCED")
print("  TO HAVE.  It is a statement about NULLS, not about hypotheses, and")
print("  it is indifferent to which way the correction moves the verdict.")
print("  In R279 and R285 the forced structure explained away an apparent")
print("  SIGNAL; here it explains away an apparent ANTI-SIGNAL.  SAME RULE,")
print("  OPPOSITE DIRECTION, AND A RULE THAT ONLY KILLED WOULD BE A BIAS.")
print()
print("  BUT THE INCENTIVE ASYMMETRY IS REAL AND MUST BE NAMED.  In R279 and")
print("  R285 the adjudicator added conditioning that DESTROYED a builder's")
print("  finding -- against the finder's interest.  Here the builder added")
print("  conditioning that RESCUES its own hypothesis -- with the interest.")
print("  A post-hoc repair aligned with the repairer's interest is exactly")
print("  what pre-registration exists to prevent, so it is licensed ONLY by")
print("  the forced-by-theorem test of section B, which this round ran")
print("  INDEPENDENTLY (section A re-derives the rate from the splitting")
print("  theorem without using the builder's numbers).  AND THE BUILDER'S")
print("  OWN DISCIPLINE IS WHAT MADE THAT AUDIT POSSIBLE:")
row("the builder REPORTED the registered verdict as firing",
    "(ii) BIASED" in out, True)
row("  and refused to renegotiate it",
    "pre-registration is not renegotiated" in out, True)
row("  and labelled the repair as a separate test",
    "TEST W-C" in out, True)
row("  and forbade the kill-reading of its own registered verdict",
    "may not be quoted as 'E1 IS KILLED AT TOY SCALE'"
    in out.replace("IT MAY NOT BE QUOTED AS", "may not be quoted as"), True)
print()
print("  THE STANDING FORM, MINTED: A NULL REPAIR MAY BE ACCEPTED ONLY IF IT")
print("  ADDS ZERO FREE PARAMETERS AND EVERY ADDED CONDITIONING IS FORCED BY")
print("  A THEOREM OR A BANKED MEASUREMENT -- AND THE TEST IS THE SAME")
print("  WHETHER THE REPAIR HELPS OR HURTS THE FINDING.  When a repair runs")
print("  WITH the repairer's interest, the registered verdict must still be")
print("  reported as firing and the repair carried as a separate, labelled")
print("  test -- which is what happened here.")
print()
print("  COUNTING LAW AT FULL STRENGTH: a toy-scale distributional")
print("  consistency at one f-group supplies no constraint, bound or")
print("  computation on harith; E2 remains harith-in-costume and F3's")
print("  technology gap travels with any LEH citation.  BIT-GAIN 0.0000.")
print("  NO ROUTE MINTED.")
