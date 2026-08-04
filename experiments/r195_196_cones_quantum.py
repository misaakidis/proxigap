"""R195+R196 (merged) -- cones, geodesics, and the quantum side.

Adjudicates notes/cones_geodesics_wormholes.md and
notes/qft_sm_ionization_wavefunction.md.  The R157 ray/tree fact is
adjudicated ONCE and carries both halves.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
BAR = "=" * 78


def present(needle):
    return needle in ledblob


def head(s):
    print()
    print(BAR)
    print(s)
    print(BAR)


# ============================================================== SECTION A
head("A. THE RAY/TREE FACT -- ADJUDICATED ONCE, LOAD-BEARING IN BOTH HALVES")

print("""  A1.  THE FACT, AND IT IS A CITE RATHER THAN A MINT.  R157 banks that
  "forward is a FUNCTION (the fold is deterministic, branching 1 at
  every step of every cell)" and that the PAST is the ambiguous
  direction.  So the FUTURE OF A CONFIGURATION IS A RAY -- one image at
  each step, a single path to the terminal object -- while its PAST IS
  A TREE, 2-branching at every level.  R179 re-verified the branching
  numbers directly (forward fan-out 1 at every point; every backward
  preimage of size exactly 2, at n = 8, 16, 32).

  A2.  IT CARRIES BOTH HALVES OF THIS MERGED ROUND, WHICH IS WHY THE
  MERGE WAS WORTH MAKING.  R195's cone reading IS this fact in
  spacetime vocabulary: the future cone degenerates to a LINE and the
  past cone opens as a TREE, so the cones are MAXIMALLY ASYMMETRIC --
  not a small deviation from the light-cone picture but its opposite at
  one end.  R196's direction correction IS THE SAME FACT: prediction
  runs along the ray and is deterministic; retrodiction runs into the
  tree and is 2^k-ambiguous at depth k.  ONE FACT, TWO VOCABULARIES,
  ADJUDICATED ONCE.  Any round quoting both must not count them twice.""")

for label, needle in [
    ("R157 forward is a function", "forward is a FUNCTION"),
    ("R157 the past is the ambiguous direction",
     "THE.PAST.IS.THE.AMBIGUOUS.DIRECTION"),
    ("R179 the two arrows typed and re-verified",
     "THE.DETERMINIZATION.BLOWUP.IS.THE.LEDGER.AT.THE.REACHABLE"
     ".GRANULARITY.AND.NOT.AT.THE.WORSTCASE.BOUND"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

# ============================================================== SECTION B
head("B. CHRONOLOGY PROTECTION IS NOT A FOURTH FACE -- R189's CHECK FIRES")

print("""  THE BRIEF PROPOSES chronology protection as a genus-0 theorem and
  instructs: "check R189's stitch-family before adding the fourth
  member."  THE CHECK FIRES AND THE ANSWER IS NO.

  R189 banked that g = 0 is ONE FACT WITH THREE FACES: TIME CANNOT
  CLOSE (R178's periodization kill, cycle rank 0), DIMENSION COUNTS ARE
  EXACT (Riemann-Roch with no correction term), DISTANCE IS OPTIMAL
  (MDS, zero Singleton deficit).  CHRONOLOGY PROTECTION IS THE
  STATEMENT THAT THERE ARE NO CLOSED TIMELIKE CURVES.  "NO CLOSED
  TIMELIKE CURVES" AND "TIME CANNOT CLOSE" ARE THE SAME STATEMENT IN
  TWO VOCABULARIES.

  SO IT IS NOT A FOURTH MEMBER OF THE FAMILY -- IT IS THE FIRST MEMBER
  IN PHYSICS VOCABULARY, AND BANKING IT AS A FOURTH WOULD BE EXACTLY
  THE RESTATEMENT-FAMILY ERROR R176 CATALOGUED, R189 PRE-EMPTED AND
  R193 AVOIDED AGAIN.  The family stays at THREE FACES; chronology
  protection is a RENDERING of face one and is recorded as such.
  R189's instruction did its job.""")

# ============================================================== SECTION C
head("C. ER=EPR AND WORMHOLES -- THE BANKED FORM GOVERNS AND IT IS A "
     "STIPULATION")

print("""  CONSULTED FIRST, AS THE BRIEF REQUIRES.  R63 is banked
  (WORMHOLE.RENAMING.EXACT.AND.CAUSALITY.IS.FOLD.COVARIANCE) and its
  pricing is explicit and binding: '"wormhole = PTE pair" is a
  STIPULATION defining the word by the census's existing relation, so
  the chain is a faithful TRANSLATION of the prize into physicists'
  vocabulary and NOT a derived correspondence with any gravitational
  object; mathematical gain 0.0000, communication gain real, and the
  sentence is good precisely because it renames rather than claims.'

  SO THE ER=EPR STITCH IS ADJUDICATED AS FOLLOWS: THE BANKED FORM
  GOVERNS AND MAY NOT BE UPGRADED.  What the corpus has is a renaming
  under which harith reads "no configuration of the crystal has more
  than 2^128 wormhole mouths" (mouths = Lambda_max - 1, an off-by-one
  that is immaterial in prose and LOAD-BEARING IN A THEOREM).  NOBODY
  MAY INFER FROM IT THAT THE MODEL CONTAINS GRAVITY'S WORMHOLES.

  AND TRAVERSABLE WORMHOLES ARE L5-FORBIDDEN, WHICH IS AN INDEPENDENT
  AND STRONGER STATEMENT: R169b's L5 forbids a coupling connecting
  DISJOINT ULTRAMETRIC BALLS, because such a dynamics "would not EXTEND
  the base object but REPLACE it".  A traversable wormhole is exactly a
  connection between disjoint regions.  SO THE MODEL DOES NOT MERELY
  LACK TRAVERSABLE WORMHOLES -- ADDING ONE WOULD REPLACE THE OBJECT.
  That is R193's dichotomy in another costume and is cited, not
  re-derived.""")

# ============================================================== SECTION D
head("D. THE IONIZATION STITCH -- AND THE A5-FIRED CAVEAT IS MANDATORY")

print("""  D1.  THE STITCH.  "Ionization at the knife edge" names the collapse
  of the sporadic count as a threshold is approached, and it stitches to
  the banked melting/phase-boundary apparatus rather than minting a new
  transition -- PHASE.DIAGRAM.IS.ONE.BOUNDARY banks that EIGHT OF THE
  NINE NAMED TRANSITIONS ARE THE SAME TRANSITION, so a ninth name needs
  a reason and this one does not have one.  NAMING, COUNTING LAW, ZERO
  BITS.

  D2.  AND THE A5 CAVEAT IS MANDATORY ON EVERY THRESHOLD SENTENCE,
  BECAUSE R187's APPENDIX FIRED A5 AND THE COLLAPSE IS NOT MONOTONE.
  MEASURED THERE, from the #139 slice at n = 16, t = 8, q = 1:
  N = 688, 128, 0, 32, 0, 0, 0, 0, 0, 0 across p = 17 ... 69697 -- the
  count reaches ZERO at p = 241 (E = 53.08) AND RETURNS TO 32 AT
  p = 577 (E = 22.17).  A NON-MONOTONE SERIES HAS NO THRESHOLD, so
  "ionization at the knife edge" MAY NOT BE WRITTEN AS A CLEAN ONSET.
  16 of 19 collapsed cells also violate the Frenkel biconditional
  outright.  WHAT SURVIVES IS THE SUFFICIENT DIRECTION ONLY (A < 1
  implies collapse, on THREE cells), and any ionization phrasing must
  carry both facts or not be written.

  D3.  THE FOURTH-ARRIVAL BOOKKEEPING FOR #139: name the four arrivals,
  keep ONE object.  #139 is the threshold-approach curve and it has now
  been reached from four directions -- the feasibility slice, R149's
  audit, the Frenkel-line disposition, and this ionization naming.
  FOUR ARRIVALS, ONE OBJECT, NO NEW MEASURABLE.  The frontier item is
  unchanged and is not advanced by being renamed a fourth time.""")

# ============================================================== SECTION E
head("E. THE DIRECTION CORRECTION AND THE TWO-OBJECTS GATE")

print("""  E1.  THE DIRECTION CORRECTION IS SECTION A's FACT AND IS ALREADY
  ADJUDICATED.  Prediction runs along the RAY and is deterministic;
  retrodiction runs into the TREE and is 2^k-ambiguous at depth k.  The
  brief's phrasing is correct and the correction is that this is R157's
  banked fact, not a new one -- quote R157, do not re-derive.

  E2.  THE RETRODICTIVE-STATE PLACEMENT carries R144's Petz inverse
  (conditioning on the fold image, recovery fidelity 2^{-B} exactly)
  and R168a's dyadic probabilities WITH THE HOLE CARRIED -- the hole is
  part of the citation and travels with it.  FORWARD PROBABILITY AS
  BUDGET is R174d's and is cited.

  E3.  THE TWO-OBJECTS SENTENCE: THE GATE DECIDES, AND IT DECIDES
  CONSOLIDATION.  The proposal is that the forward object and the
  retrodictive object are two different things.  R142 (Landauer),
  R144 (Petz) and R168a (dyadic probabilities) already carry every
  component of that statement; assembling them under one sentence
  ORGANIZES and does not MINT.  THE GATE IS NOT PASSED -- no new
  constraint, bound or computation appears -- SO IT BANKS AS A
  CONSOLIDATION AT ZERO BITS, exactly as R189's three-faces family did.
  Saying "two objects" is a bookkeeping convenience for three banked
  rows.""")

# ============================================================== SECTION F
head("F. THE CITE SWEEP")
cites = [
    ("R157 forward is a function", "forward is a FUNCTION"),
    ("R63 the wormhole renaming is a STIPULATION",
     "WORMHOLE.RENAMING.EXACT.AND.CAUSALITY.IS.FOLD.COVARIANCE"),
    ("R169b L5: coupling disjoint balls REPLACES the object",
     "would not EXTEND the base object but REPLACE it"),
    ("R189 genus zero is one fact with three faces",
     "GENUS.ZERO.IS.ONE.FACT.WITH.THREE.FACES.AND.THE.SERRE.AND.RESIDUE"
     ".IDENTIFICATIONS.ARE.REFUSED"),
    ("R187 appendix: A5's biconditional is dead",
     "A5.BICONDITIONAL.IS.DEAD.SIXTEEN.COLLAPSED.CELLS.VIOLATE.IT.AND"
     ".ONLY.THE.SUFFICIENT.DIRECTION.SURVIVES"),
    ("the phase diagram has one boundary",
     "PHASE.DIAGRAM.IS.ONE.BOUNDARY"),
    ("R144 Petz fidelity 2^{-B}",
     "per-member recovery fidelity = 2^{-B} exactly"),
    ("R193+R194 the merged GR verdict",
     "THE.CRYSTAL.DERIVES.GRS.EQUATION.OF.STATE.CONTENT.AND.REFUSES.THE"
     ".TENSOR.FORM.ON.FOUR.GROUNDS"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- one fact in two vocabularies, a refused fourth\n"
     "face, a stipulation held at its banked price and a consolidation\n"
     "supply no constraint, bound or computation on harith.")
