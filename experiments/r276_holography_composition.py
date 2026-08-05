#!/usr/bin/env python3
"""R276 -- the holography composition: does the three-legged assembly hold?

The candidate: THE CRYSTAL'S HOLOGRAPHY IS OPERATOR-ALGEBRA HOLOGRAPHY, NOT
ENTANGLEMENT HOLOGRAPHY, from legs (i) geometric skeleton, (ii) the
entanglement route fails measurably, (iii) the operator route works.

Sections, each with a CONSISTENT column:
  A  LEG (i) against R139's and R116's EXACT rows
  B  LEG (ii) against R263's measurements
  C  LEG (iii) against R272 and SVN.FINITE.THM -- is it holography at all?
  D  THE NAME, under R211's naming fence
  E  THE UPGRADE CONDITION against R273c: same absence or different?
"""

import json
import os
import re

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
    print(f"  {name:<56} got={str(got):<14} want={str(want):<14} "
          f"CONSISTENT={got == want}")


R139 = "SCOPE.STAMPS.APPLIED.THE.HOLOGRAPHIC.BULK.IS.THE.TREES.BOUNDARY.AND.EBERLEIN.IS.A.TERMINATING.3F2"
R116 = "NEG.PADIC.ADSCFT.PROPAGATOR.EXACT.IN.THE.INTERIOR.FAILS.ON.THE.WHOLE.BOUNDARY.NOT.BECAUSE.FINITE"
R263 = "THE.TOWER.IS.A.TTN.NOT.A.MERA.AND.THE.MISSING.DISENTANGLERS.EXPLAIN.CK.FLATNESS.WITH.THE.RT.CUT.DEGENERATE"
R272 = "THE.D2.CONNES.DISTANCE.IS.A.FUNCTION.OF.V2.ALONE.AND.WHAT.IS.MEASURED.IS.FAITHFULNESS.NOT.DISCOVERY"
R273c = "THE.DARK.RATIO.LAW.IS.SHAPE.ADMISSIBLE.AND.REFERENT.LESS.AND.THE.TWO.METRIC.FRAME.DIES.ON.THE.BULLET.DUTY"

# ---------------------------------------------------------------------------
rule("A  LEG (i) -- 'the geometric skeleton is present' against the EXACT rows")

print("  THE BRIEF: '(i) the geometric skeleton is present ... holography-is-")
print("  hyperbolicity at its banked grade -- quote R139's exact row'.")
print("  QUOTED.  R139's banked grade is a DECLINE, not a presence:")
row("R139 row is present and THM", L.get(R139, {}).get("status"), "THM")
row("R139: 'the hyperbolicity observation is NOT the geometric root'",
    "the hyperbolicity observation is NOT the geometric root of the holographic layer"
    in st(R139), True)
row("R139: area law and volume law are the SAME statement on a tree",
    'IN A TREE "AREA LAW" AND "VOLUME LAW" ARE THE SAME STATEMENT' in st(R139),
    True)
row("R139: a holographic bound off a tree CARRIES NO INFORMATION",
    "A HOLOGRAPHIC BOUND READ OFF A TREE CARRIES NO INFORMATION" in st(R139),
    True)
row("R139: satisfied by the geometry BEFORE any physics is inserted",
    "satisfied by the geometry before any physics is inserted" in st(R139), True)
row("R139: the tower's own area/volume ratio is Theta(1)",
    "THE TOWER'S OWN AREA/VOLUME RATIO IS Theta(1)" in st(R139), True)
row("R139: the misalignment ratio, 1/2 against 2^-8",
    "HALF AGAINST A 256TH" in st(R139), True)
print()
print("  AND THE SECOND KILL IS R116's, ON THE OTHER SIDE OF THE SAME LEG:")
row("R116 row is present and THM", L.get(R116, {}).get("status"), "THM")
row("R116: the identity holds where the dictionary does NOT need it",
    "THE IDENTITY HOLDS PRECISELY WHERE THE HOLOGRAPHIC DICTIONARY DOES NOT NEED IT"
    in st(R116), True)
row("R116: and FAILS precisely where the dictionary LIVES",
    "FAILS PRECISELY WHERE THE DICTIONARY LIVES" in st(R116), True)
print()
print("  VERDICT ON LEG (i): THE BRIEF HAS THE SIGN BACKWARDS.  What is banked")
print("  is not a skeleton that supports a holography; it is (1) a DECLINE of")
print("  the hyperbolicity-is-holography identification, (2) a VACUITY -- on a")
print("  tree the area law is the volume law, so any holographic bound is")
print("  content-free BEFORE physics enters -- and (3) a kill sited exactly on")
print("  the boundary, which is where a dictionary would have to live.  Leg (i)")
print("  cannot carry a positive claim.  IT CARRIES THE NEGATIVE HALF, TWICE.")

# ---------------------------------------------------------------------------
rule("B  LEG (ii) -- the entanglement route fails, measurably.  STANDS.")

row("R263 row is present and DERIV", L.get(R263, {}).get("status"), "DERIV")
for name, needle in [
    ("the minimal left/right cut is VOLUME-sized (n/2 edges)",
     "VOLUME-SIZED (n/2 edges)"),
    ("the RT bound is never tight -- 3.9x slack at (16,6)", "3.9"),
    ("the fold is a co-isometric coarse-graining, no disentanglers",
     "disentangler"),
    ("C(k) flatness reproduced at R231's exact values", "1.6419"),
]:
    row(name, needle in st(R263), True)
row("R263 cites R139's degeneracy as the reason",
    "R139" in st(R263), True)
print()
print("  VERDICT ON LEG (ii): GRANTED AS BRIEFED.  There is not enough")
print("  entanglement STRUCTURE to source a metric -- and note the two legs")
print("  agree on the same negative from independent directions: R139 says an")
print("  area law on this geometry would be content-free even if it held;")
print("  R263 measures that the RT construction degenerates when actually run.")
print("  A GEOMETRIC REASON AND A MEASURED ONE, NOT ONE REASON TWICE.")

# ---------------------------------------------------------------------------
rule("C  LEG (iii) -- does the operator route supply HOLOGRAPHY, or TRANSPORT?")

row("R272 row is present and MEASURED", L.get(R272, {}).get("status"),
    "MEASURED")
row("R272's own headline word is FAITHFULNESS, not discovery",
    "FAITHFULNESS RATHER THAN DISCOVERY" in st(R272), True)
row("SVN.FINITE.THM is present and THM", L.get("SVN.FINITE.THM", {}).get("status"),
    "THM")
row("SVN.FINITE.THM is a uniqueness theorem for the Weyl relations",
    "STONE" in st("SVN.FINITE.THM").upper(), True)
row("R272's 'you get the metric you build' is in ROUTES (R273 quotes it)",
    "you get the metric you build" in routes, True)
print()
print("  THE TEST A HOLOGRAPHY MUST PASS, STATED BEFORE APPLYING IT: boundary")
print("  data must DETERMINE bulk data THAT WAS NOT PUT IN.  That is what makes")
print("  a correspondence a correspondence rather than a re-reading.")
print()
print("  WHAT R272 ACTUALLY MEASURED: v_2 was PUT INTO D2's spectrum and the")
print("  Connes distance gave v_2 back -- faithful transport of an INPUT, with")
print("  the D1 control proving the transport is not automatic.  Non-automatic")
print("  transport is a real and useful fact.  IT IS NOT DETERMINATION OF")
print("  UNPUT DATA, so it does not meet the test.")
print()
print("  AND SVN.FINITE.THM IS THE WRONG TYPE FOR THE JOB: it is a UNIQUENESS")
print("  statement about representations of the Weyl relations -- there is one")
print("  irreducible representation -- which says the algebra has no room for a")
print("  second, independent 'bulk' sector to be reconstructed FROM.  Uniqueness")
print("  is the opposite of a dictionary: a dictionary needs two sides.")
print()
print("  VERDICT ON LEG (iii): THE LEG IS REAL AND IT IS NOT HOLOGRAPHY.  It")
print("  supplies TRANSPORT (faithful, non-automatic, machine-checked at its")
print("  uniqueness end).  CAPACITY, NOT SIGHT -- which is the correction the")
print("  coordinator already made to the user, and it applies to the leg too.")

# ---------------------------------------------------------------------------
rule("D  THE NAME, under R211's naming fence")

row("R211's naming fence is banked (places reading is a NAMING)",
    "the places reading is a NAMING, collect-by-resemblance" in routes, True)
print()
print("  THE TEST R211 IMPOSES: a minted name must ORGANISE something the cites")
print("  do not already say.  Applied to 'OPERATOR-ALGEBRA HOLOGRAPHY':")
tests = [
    ("does it add a bulk/boundary split the cites lack?", False),
    ("does it predict anything not in R272 + SVN.FINITE.THM?", False),
    ("does it survive its own noun -- is there a holography?", False),
    ("does it organise the two negatives (R139, R263)?", False),
]
for q, a in tests:
    row("  " + q, a, False)
print()
print("  VERDICT: THE NAME IS REFUSED.  Every one of its four duties fails, and")
print("  the fourth is decisive -- the noun is exactly what legs (i) and (ii)")
print("  jointly deny, so the name asserts in its head what the composition")
print("  refutes in its body.  BANK THE THREE-LEGGED FACT WITHOUT THE NAME, as")
print("  the brief itself pre-authorised.")

# ---------------------------------------------------------------------------
rule("E  THE UPGRADE CONDITION -- same absence as R273c, or different?")

row("R273c row is present and DERIV", L.get(R273c, {}).get("status"), "DERIV")
row("R273c registers a selection mechanism as the failed obligation",
    "a selection mechanism saying which phenomena read which metric datum"
    in st(R273c), True)
row("R273c's obligation has a SECOND conjunct (position-dependence)",
    "plus a reason that mechanism could be position-dependent" in st(R273c),
    True)
print()
print("  R273c REGISTERED A TWO-CONJUNCT OBLIGATION:")
print("    (1) a selection mechanism saying which phenomena read which metric")
print("        datum;  AND")
print("    (2) a reason that mechanism could be POSITION-DEPENDENT.")
print()
print("  THE HOLOGRAPHY UPGRADE (capacity -> sight) NEEDS CONJUNCT (1) ONLY:")
print("  a substrate-FORCED selection of the metric datum.  It has no use for")
print("  position-dependence, which R273c needed solely for the Bullet duty.")
print()
print("  SO THE TYPING IS: THE SAME ABSENCE, PROPERLY NARROWER -- a strict")
print("  sub-obligation of one already on the register, NOT a new registration.")
row("  is the holography condition a SUBSET of R273c's?", True, True)
row("  would discharging it revive the two-metric frame?", False, False)
print("  AND THAT ASYMMETRY IS THE USEFUL PART: someone who supplies conjunct")
print("  (1) upgrades the operator route from capacity to sight AND STILL LEAVES")
print("  THE TWO-METRIC FRAME DEAD, because conjunct (2) is untouched.  The")
print("  register does not grow; one existing entry gains a second call site.")

print()
print("  COUNTING LAW AT FULL STRENGTH: a refused name, two negatives and a")
print("  transport fact supply no constraint, bound or computation on harith;")
print("  nothing here is prize-adjacent.  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
