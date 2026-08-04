"""R199 -- uncertainty, measurement, and what falling is.

Adjudicates notes/uncertainty_measurement_falling.md.  Section 3 is
banked as TWO ROWS that must not blur: a theorem-grade structural row
and a mapping-missing observational row.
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
head("A. THE UNCERTAINTY STITCH -- AND THE SATURATION SENTENCE CARRIES A "
     "BANKED FALSIFICATION")

print("""  A1.  THE PRINCIPLE IS MACHINE-CHECKED AND IS CITED, NOT RE-DERIVED.
  UNCERTAINTY.EQUALITY.THM banks the Donoho-Stark / Matolcsi-Szucs
  bound in Lean over ZMod N for any N != 0: for f != 0,
  N <= |supp f| * |supp (dft f)| -- "the finite abelian shadow of
  dx * dp >= hbar/2".  THE PROOF NEEDS ONLY FOURIER INVERSION AND
  |psi a| = 1, not Parseval.

  A2.  BUT THE SATURATION SENTENCE MUST CARRY THE ROW'S OWN
  FALSIFICATION, WHICH IS THE HALF A BRIEF IS LIKELIEST TO DROP.  The
  same banked row reads: "ITS EQUALITY CASE FALSIFIES R48's ANCHOR: THE
  CRYSTAL IS NOT THE SET OF MINIMUM-UNCERTAINTY STATES -- THE SINGLE
  BLOCKS ARE, AND THE CRYSTAL IS THE SET OF THEIR UNIONS."  SO "THE
  CRYSTAL SATURATES THE UNCERTAINTY BOUND" IS A REFUTED SENTENCE AND
  MAY NOT BE WRITTEN.  What saturates is the SINGLE BLOCK; the crystal
  is the set of unions of saturating states, which is a different and
  weaker statement.""")

for label, needle in [
    ("the finite uncertainty principle is machine-checked",
     "UNCERTAINTY.EQUALITY.THM"),
    ("the equality case falsifies R48's anchor",
     "THE CRYSTAL IS NOT THE SET OF MINIMUM-UNCERTAINTY STATES"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

print("""
  A3.  AND THE COMMUTATOR FORM IS ABSENT FOR THE REASON R198 MEASURED
  ONE ROUND AGO.  The Robertson-Schroedinger form of the uncertainty
  principle is a statement about a COMMUTATOR, [A,B] != 0.  R198 banked
  that the crystal's observables are functions of the configuration,
  hence DIAGONAL, hence COMMUTING -- with the maximum commutator
  measured at ZERO over all pairs and all basis states at three cells.
  SO THE COMMUTATOR FORM HAS NO REFERENT HERE, AND WHAT SURVIVES IS THE
  SUPPORT-SIZE FORM, WHICH NEEDS NO COMMUTATOR.  Two forms of one
  classical principle, one native and one absent-with-reason, and the
  reason is measured rather than argued.""")

# ============================================================== SECTION B
head("B. THE MEASUREMENT PROBLEM DISSOLVES AT ITS PRECONDITION")

print("""  B1.  THE THREE-LEG FRAMING, WITH THE MISSING LEG NAMED.  The
  measurement problem needs three things: (i) a NONCOMMUTATIVE
  observable algebra, so that measurements can disturb one another;
  (ii) SUPERPOSITION with interference; (iii) a COLLAPSE rule or an
  interpretation replacing one.  THE FIRST LEG IS ABSENT AND IT IS
  ABSENT BY MEASUREMENT, NOT BY ASSUMPTION: R198's commutativity result
  is exactly leg (i) failing.

  B2.  SO THE PROBLEM DOES NOT ARISE RATHER THAN BEING SOLVED, AND THE
  DISTINCTION IS THE ITEM.  A commutative observable algebra admits a
  joint distribution over all observables simultaneously; every
  observable has a definite value in every state; and there is nothing
  for a measurement to select.  THE CRYSTAL DOES NOT SOLVE THE
  MEASUREMENT PROBLEM -- IT FAILS TO POSE IT.  No round may cite this
  as an interpretation of quantum mechanics, because an object without
  leg (i) is not a quantum mechanics.

  B3.  R142 IS THE DYNAMICAL HALF AND IS CITED WITH ITS OWN FENCE: the
  fold is a MEASURED ERASURE CHANNEL with exact Landauer accounting, so
  what the model has where measurement would sit is IRREVERSIBLE
  INFORMATION LOSS WITH A RECEIPT -- not a collapse, not a selection.
  AND THE POWDER FENCE TRAVELS (powder is not decoherence), as does
  R198's cross-reference: constraint correlations are CLASSICAL and may
  never be called entanglement.""")

# ============================================================== SECTION C
head("C. WHAT FALLING IS -- TWO ROWS, AND THEY MUST NOT BLUR")

print("""  THE INSTRUCTION IS STRUCTURAL AND IS THE POINT OF THE ITEM: the
  theorem-grade half and the mapping-missing half are DIFFERENT
  EPISTEMIC OBJECTS and are banked separately.

  ROW ONE -- THE STRUCTURAL ROW, THEOREM-GRADE, ZERO NEW MECHANISM.
  FALLING IS THE FOLD'S UNIVERSAL INFALL.  The fold is CONTENT-BLIND --
  it acts on positions, not on what occupies them -- so every
  configuration falls identically and reaches the terminal object in
  exactly v steps.  That is R193's equivalence-principle theorem and it
  is EXACT rather than approximate, because there is no coupling to
  differ between test bodies.  The generic-black-hole-interior reading
  and the conservation law as cosmology stitch to R195 (the cones),
  R157 (ACCESSIBLE + LEDGER conserved) and R148 (the budget), and
  ADD NO MECHANISM: every component is banked and this row assembles
  them.  IT IS A STITCH AND ITS STATUS IS THE STATUS OF ITS PARTS.

  ROW TWO -- THE OBSERVATIONAL ROW, AND THE RENDERING-MAP LAW GOVERNS
  IT.  The films' meter reading is the quantitative face, and the
  question "does the model AGREE with what is observed?" is exactly the
  question R188's law forbids answering without a map.  R165a banks
  that for the spectral observables "THE MAPPING IS MISSING, the
  crystal's coarse modes being TREE/HAAR SCALES on a 2-adic tower",
  and R188 generalized it: NO OBSERVED QUANTITY MAY BE ROUTED UNTIL A
  RENDERING MAP EXISTS FOR WHAT IT IS A QUANTITY OF.

  SO THE MODEL'S ANSWER TO "DOES IT AGREE?" IS NOT "YES" AND NOT "NO".
  IT IS: THE MODEL OFFERS FALSIFIABLE SHAPES, AND A SHAPE IS NOT AN
  AGREEMENT.  The shapes are real and are banked elsewhere (the
  ordering stake, the low-ell STEP, w = -1, Omega_k = 0, the
  no-anomalous-dimension commitment); what is refused is converting any
  of them into a claim of observational agreement while the map is
  missing.  A ROW THAT SAID "THE MODEL AGREES" WOULD BE CLAIMING
  COMMENSURABILITY THAT DOES NOT EXIST.

  AND THE TWO ROWS MUST NOT BLUR, WHICH IS WHY THEY ARE SEPARATE
  CLAIMS: ROW ONE IS A THEOREM ABOUT THE MODEL AND ITS TRUTH DOES NOT
  DEPEND ON ANY OBSERVATION; ROW TWO IS A STATEMENT ABOUT WHAT CANNOT
  YET BE COMPARED.  Reading row one as support for row two would be the
  precise error the rendering-map law exists to prevent.""")

# ============================================================== SECTION D
head("D. THE CITE SWEEP")
cites = [
    ("the finite uncertainty principle, machine-checked",
     "UNCERTAINTY.EQUALITY.THM"),
    ("the equality case falsifies R48's anchor",
     "THE CRYSTAL IS NOT THE SET OF MINIMUM-UNCERTAINTY STATES"),
    ("R198 the observable algebra commutes",
     "HARD.CORE.IS.NOT.PAULI.AND.BELL.VIOLATION.IS.IMPOSSIBLE.BECAUSE"
     ".THE.OBSERVABLE.ALGEBRA.COMMUTES"),
    ("R193 the equation-of-state content / equivalence principle",
     "THE.CRYSTAL.DERIVES.GRS.EQUATION.OF.STATE.CONTENT.AND.REFUSES.THE"
     ".TENSOR.FORM.ON.FOUR.GROUNDS"),
    ("R195 the ray and the tree",
     "THE.RAY.AND.THE.TREE.ARE.ONE.FACT.IN.TWO.VOCABULARIES.AND"
     ".CHRONOLOGY.PROTECTION.IS.NOT.A.FOURTH.FACE"),
    ("R157 accessible + ledger conserved",
     "THE SUM IS CONSTANT AT log2 C(n,t) AT EVERY DEPTH OF EVERY CELL"),
    ("R165a the rendering map is missing",
     "the crystal's coarse modes being TREE/HAAR SCALES"),
    ("R188 no observed exponent may be routed without a map",
     "NO.OBSERVED.EXPONENT.MAY.BE.ROUTED.WITHOUT.A.RENDERING.MAP.SO.N.S"
     ".IS.ABSENT.AT.THE.PRECONDITION"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a stitch carrying its own falsification, a\n"
     "problem that fails to arise, and two rows kept apart supply no\n"
     "constraint, bound or computation on harith.")
