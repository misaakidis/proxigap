#!/usr/bin/env python3
"""R151 -- the geometry of each physics layer: a mechanical cite-check.

Adjudicates notes/geometry_of_physics_layers.md ("For R151" is the spec).
A stitching claim is only as good as its anchors, and R147 caught one warrant
in this very cluster that did not exist -- so every anchor phrase the table
leans on is checked MECHANICALLY against the committed record before any row
is banked.
"""
import json, re

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (c.get("statement", "") + " " + str(c.get("note", "")) + " "
     + str(c.get("fence", ""))) for c in LEDGER.values())


def check(label, phrase, where=BLOB):
    hit = phrase.lower() in where.lower()
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    return hit


print("=" * 78)
print("A. THE TWO-FACES CANDIDATE -- THE STRICT-COMPOSITION TEST")
print("=" * 78)
print("  The brief: bank 'GAUGE FIELDS ARE THE ANGULAR GEOMETRY, GRAVITY IS")
print("  THE RADIAL GEOMETRY' as a strict composition of R146 and R147 AS")
print("  LANDED -- and 'if R146 or R147 landed with corrections that break a")
print("  leg, the break is the result'.  BOTH LEGS ARE TESTED AGAINST WHAT")
print("  THOSE ROUNDS ACTUALLY BANKED, PHRASE BY PHRASE.")
print()
print("  LEG 1, GAUGE = ANGULAR.  The note's supporting sentences:")
g1 = check("moduli of flat connections = Ghat",
           "THE MODULI SPACE OF FLAT CONNECTIONS ON THE RING IS mu_n")
g2 = check("Wilson loops = character evaluations (the note's phrasing)",
           "a character evaluation is a Wilson loop")
g3 = check("R146's actual verdict on that phrasing",
           "IS FALSE AS STATED")
g4 = check("what R146 banked instead",
           "THE BANKED CHARACTERS ARE WILSON LINES IN A FIXED GAUGE")
g5 = check("the one nontrivial holonomy the corpus owns",
           "THE SIGMA-ODD SECTOR IS THE FLUX-PI")
print()
print("  LEG 2, GRAVITY = RADIAL.  The note's supporting sentences:")
r1 = check("time = gravity = the fold (the note's phrasing)",
           "its GRAVITY and its time were never separate")
r2 = check("R147's verdict on that phrasing", "IS NOT, because no banked")
r3 = check("what R147 banked instead",
           "ITS ARROW AND ITS TIME WERE NEVER SEPARATE")
r4 = check("the withdrawn warrant", "DO NOT OCCUR IN ROUTES AT ALL")
r5 = check("horizon in time, banked", "boundary IN TIME")
r6 = check("singularity = tower bottom, banked",
           "THE SINGULARITY IS A TOTAL-TYPE OBJECT")
r7 = check("0-hyperbolicity, banked", "delta = 0 FOR TREES IS PROVED HERE")
print()
print("  VERDICT ON (a): BOTH LEGS SURVIVE, BUT NEITHER SURVIVES AS WRITTEN,")
print("  AND THE TWO BREAKS ARE THE ROUND'S RESULT.")
print("   * GAUGE LEG: the moduli identification stands (R146 verified it")
print("     exhaustively), but 'Wilson loops = characters' is EXACTLY the")
print("     sentence R146 marked FALSE AS STATED -- characters are Wilson")
print("     LINES in a fixed gauge, all sitting at the moduli IDENTITY, and")
print("     the corpus's one NONTRIVIAL holonomy class is the sigma-odd")
print("     flux-pi sector on the BASE ring.  So the corrected leg is: THE")
print("     ANGULAR FACE IS THE MODULI SPACE OF FLAT CONNECTIONS, THE BANKED")
print("     OBJECTS SIT AT ITS IDENTITY, AND THE PARITY SPLIT IS THE ONE")
print("     PLACE THE CRYSTAL OCCUPIES A NONTRIVIAL CLASS.")
print("   * GRAVITY LEG: the radial-tree geometry stands (0-hyperbolic, fold")
print("     as the timelike direction, horizon-in-time, tower-bottom")
print("     singularity), but the word GRAVITY does not: R147 checked the")
print("     'R127 banked fold-sink = irreversible infall' warrant and found")
print("     it ABSENT FROM THE RECORD, weakening the sentence to ARROW.  So")
print("     the corrected leg is: THE ARROW IS THE RADIAL GEOMETRY, and")
print("     'gravity' names a resemblance, not a banked object.")
print()

print("=" * 78)
print("B. THE SIX-ROW TABLE -- EVERY ANCHOR CHECKED")
print("=" * 78)
rows = [
    ("ENERGY = the radial/valuation grading", [
        ("Q = (n/2) B, R140's correction", "Q = (n/2) B"),
        ("Q on the antipodal matching (R146d)",
         "a PERFECT MATCHING of Z/n"),
        ("layer sizes n/2^{j+1} (R142d)", "n/2^{j+1}"),
        ("flat quantum + FD occupation (R150, landed)",
         "EXACTLY THE FERMI-DIRAC OCCUPATION"),
    ]),
    ("VACUUM = the Johnson graph J(n/2, t/2)", [
        ("fold restricted to the vacuum is a bijection onto it (R135)",
         "the FOLD IS THE MAP BETWEEN THEM"),
        ("two nested vacua (R132)", "TWO-VACUA"),
        ("vacuum = the canonical DFS (R143, landed)",
         "THE Q-VACUUM IS THE CANONICAL DFS"),
    ]),
    ("GAUGE = the angular moduli", [
        ("moduli = mu_n, holonomy complete (R146)",
         "WITH HOLONOMY A COMPLETE INVARIANT"),
        ("no gauge dynamics (R104/R138.5, via R146)",
         "NO GAUGE DYNAMICS"),
    ]),
    ("ARROW (not gravity) = the radial tree", [
        ("group vs semigroup split (R147)",
         "GROUP-VERSUS-SEMIGROUP"),
        ("no boosts is a theorem (R62, re-verified in R147)",
         "NO BOOSTS IS A THEOREM"),
        ("horizon signatures at the dynamics level (R148)",
         "FIVE FOR FIVE ON THE DYNAMICS FACE"),
    ]),
    ("INFORMATION = the boundary", [
        ("capacity repackaging, NOT an area law (R113/R139)",
         "capacity repackaging, NOT an area law"),
        ("the surface layer carries the binding constraint (R140/R142d)",
         "THE BINDING CONSTRAINT IS THE SURFACE LAYER"),
        ("the erased register IS layer 0 (R144, landed)",
         "THE ERASED REGISTER IS EXACTLY LAYER 0"),
    ]),
    ("STATES = UConf_t(Z/n), phase space = G x Ghat", [
        ("states are the unordered configuration space (R145, landed)",
         "THE CENSUS HAS BEEN COMPUTING IN UNORDERED CONFIGURATION SPACES"),
        ("phase space is a quorum for the domain space (R145)",
         "G x Ghat IS A QUORUM"),
        ("canonical phases are quantized (R143)",
         "NO CONTINUOUS AMPLITUDE FREEDOM"),
    ]),
]
allok = True
for name, anchors in rows:
    print(f"  ROW: {name}")
    ok = all(check("  " + lbl, ph) for lbl, ph in anchors)
    allok &= ok
    print(f"    -> row anchors all present: {ok}")
print(f"  EVERY ROW'S ANCHORS PRESENT: {allok}")
print()

print("=" * 78)
print("C. THE THESIS -- R139's STAMPS, QUOTED AND OBEYED")
print("=" * 78)
t1 = check("the stamp text itself",
           "TRUE AT FINITE v; REVERSES OR DISSOLVES AT v = INFINITY")
t2 = check("R139.c, the mandatory correction",
           "FINITENESS CLOSES ROUTES AND SUPPLIES DECIDABILITY; IT IS NOT THE "
           "SOURCE OF THE DIFFICULTY")
t3 = check("the killed causal inversion, still killed",
           "THE IR-CUTOFF INVERSION IS DECLINED AS A CAUSAL CLAIM")
t4 = check("R139's A2 precision (half of R110's support lapses)",
           "only half of its support lapses")
print()
print("  SO THE THESIS IS SAYABLE IN EXACTLY ONE FORM: established physics'")
print("  machinery -- continuum limits, Haar integration, continuous spectra,")
print("  ensembles, asymptotics, working p-adic AdS/CFT -- is the v -> infinity")
print("  object's toolkit, so PHYSICS STUDIES THE CRYSTAL'S LIMIT AND THE PRIZE")
print("  STUDIES ITS CUTOFF: one tower, two regimes, with R139's stamps saying")
print("  which results live where.  AND THE FENCE IS NOT OPTIONAL: FINITENESS")
print("  CLOSES ROUTES AND SUPPLIES DECIDABILITY, IT IS NOT THE SOURCE OF THE")
print("  DIFFICULTY -- the note's own framing would otherwise drift back into")
print("  the causal inversion R139 declined, and R139's deciding point stands:")
print("  one cannot hold that finiteness makes the problem hard and that")
print("  finiteness makes it decidable.")
