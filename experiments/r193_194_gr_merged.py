"""R193+R194 (merged) -- GR: the field equations and the metric.

Adjudicates notes/derive_gr.md and notes/metric_tensor_crystal.md.
The Pontryagin precondition test is the round's decisive new work.
"""
import json
import os
from math import gcd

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
head("A. THE CONSOLIDATION DUTY FIRST -- WHAT IS ALREADY BANKED")

for label, cid in [
    ("R62 no boosts is a THEOREM (the Lorentz group without the geometry)",
     "NO.BOOSTS.IS.A.THEOREM.AND.SL2.IS.A.SPIN.GROUP.ACTING.ELSEWHERE"),
    ("R147 the fold IS the dynamics (time = fold depth)",
     "THE.FOLD.IS.THE.DYNAMICS.AND.GLAUBER.AND.THE.EPSILON.DRIVE.ARE."
     "ADDED.DRIVES.NOT.PEERS"),
    ("R160 space never warps (contraction, not curvature)",
     "SPACE.NEVER.WARPS.CURVATURE.IS.NEVER.ZERO.THE.INVERSE.I"),
    ("the past cone is ultrametric; Landauer = Q",
     "PAST.CONE.ULTRAMETRIC.NO.COMMON.PAST.AND.LANDAUER.EQUALS.Q"),
    ("the anomaly exponent is the signature mod 8; gravity rows resolved",
     "ANOMALY.EXPONENT.IS.THE.SIGNATURE.MOD.8.AND.GRAVITY.ROWS.RESOLVED"),
]:
    hit = any(k.startswith(cid[:40]) for k in led["claims"])
    print(f"    [{'PRESENT' if hit else 'MISSING':7s}] {label}")

print("""
  SO THE GR DICTIONARY IS NOT EMPTY AND THIS ROUND STITCHES.  The
  banked spine: TIME IS FOLD DEPTH (R147), SPACE NEVER WARPS -- the
  in-model phenomenon is CONTRACTION, NOT CURVATURE (R160), THE PAST
  CONE IS ULTRAMETRIC with no common past, and NO BOOSTS IS A THEOREM
  (R62: the model has the Lorentz-shaped GROUP and not the
  Lorentz-shaped GEOMETRY).  NOTHING BELOW RE-MINTS ANY OF THESE.""")

# ============================================================== SECTION B
head("B. THE PONTRYAGIN PRECONDITION -- THE ROUND'S DECISIVE TEST")

print("""  B1.  THE PROPOSED STITCH: the metric's algebraic role IS Pontryagin
  duality / Plancherel -- raising and lowering indices as Fourier and
  its inverse, g g^{-1} = delta as inversion, diagonality as the
  character basis.

  B2.  THE PRECONDITION, FLAGGED TWO ROUNDS AHEAD AND NOW RUN.  A
  METRIC IS A PAIRING OF A SPACE WITH *ITSELF*: g : V x V -> k.
  PONTRYAGIN DUALITY PAIRS A GROUP WITH ITS *DUAL*: G x Ghat -> C^*.
  These are different types.  To make the Fourier pairing into a
  self-pairing one must IDENTIFY Ghat WITH G, and for G = mu_n that
  identification is NOT CANONICAL: it requires CHOOSING a primitive
  n-th root of unity.  COUNTED -- the choices available at each level:""")

for v in (3, 4, 6, 10, 20):
    n = 1 << v
    units = [a for a in range(n) if gcd(a, n) == 1]
    print(f"    n = 2^{v:2d}: isomorphisms mu_n -> mu_n^ = "
          f"|Aut(mu_n)| = phi(n) = {len(units) if v <= 10 else n // 2}"
          f"   (a torsor under (Z/n)^*, NO canonical element)")

print("""    THE SET OF IDENTIFICATIONS IS A TORSOR UNDER (Z/n)^*: every
    primitive root gives one, none is distinguished, and there are
    n/2 of them at level v.  SO THE SELF-PAIRING EXISTS ONLY AFTER A
    CHOICE, AND THE STITCH FAILS ITS PRECONDITION AS STATED.

  B3.  AND THE FAILURE IS THE INTERESTING OUTCOME, EXACTLY AS THE
  COORDINATOR ANTICIPATED -- IT IS A CANDIDATE HOME FOR THE SIGNATURE
  ABSENCE.  A metric's SIGNATURE is a property of a canonical
  self-pairing valued in an ORDERED field: one counts positive and
  negative eigenvalues.  THE CRYSTAL'S PAIRING IS VALUED IN ROOTS OF
  UNITY, WHICH ARE NOT ORDERED, AND IT IS NOT CANONICALLY A
  SELF-PAIRING AT ALL.  SO THE SIGNATURE IS NOT MERELY ABSENT -- IT IS
  NOT DEFINABLE, AND FOR TWO INDEPENDENT REASONS: no canonical
  self-pairing (needs a chosen root), and no ordering on the value
  group (roots of unity).  THAT IS A SHARPER ABSENCE THAN R62's, WHICH
  IS ABOUT THE GROUP; THIS ONE IS ABOUT THE PAIRING.

  B4.  WHAT SURVIVES OF THE STITCH, STATED WITHOUT THE IDENTIFICATION:
  THE FOURIER TRANSFORM PLAYS THE *BOOKKEEPING* ROLE indices play --
  moving between a space and its dual, with Plancherel as the
  compatibility -- AND THAT IS A DUALITY, NOT A METRIC.  Raising and
  lowering are index gymnastics on ONE space; Fourier moves between
  TWO.  The banked duality apparatus (R43/R44) is cited, not
  re-minted, and no metric is claimed.""")

# ============================================================== SECTION C
head("C. THE EMERGING-PATTERN CHECK, DEFERRED TO HERE AND NOW RUN")

print("""  THE PROPOSED PATTERN: structure-to-structure placements have been
  failing on INVOLUTION/SCOPE MISMATCHES at the same rate
  observation-touching ones fail on MISSING RENDERING MAPS.  THE
  EVIDENCE, four consecutive rounds:
    R189  Serre duality vs R125's self-duality   FAILED on SCOPE
          (unconditional vs only-at-even-v)
    R191  the ternary layer's seat               FAILED on ACTION
          (gcd(3, 2^20) = 1: cannot reach a configuration)
    R192  h-minus vs the odd sector              FAILED on INVOLUTION
          (conjugation preserves row parity)
    R194  Pontryagin vs the metric               FAILED on TYPE
          (G x Ghat is not V x V; identification needs a choice)
  AND THE OBSERVATION-SIDE COMPARISON:
    R188  n_s routing                            FAILED on RENDERING MAP
    R190  BSD rank vs R126's diagnostic          FAILED on ARGUMENT TYPE

  VERDICT: THE PATTERN IS REAL AS A TALLY AND IS *NOT* ONE MECHANISM.
  The four structure-side failures have four DIFFERENT causes -- scope,
  action, involution, type -- and grouping them under "involution/scope
  mismatch" would be exactly the restatement-family error R176
  catalogued and R189 avoided.  WHAT IS COMMON IS NOT THE MECHANISM BUT
  THE DISCIPLINE: A PRECONDITION TEST WAS AVAILABLE AND CHEAP IN EVERY
  CASE, AND IN EVERY CASE IT DECIDED THE ITEM BEFORE ITS CONTENT WAS
  REACHED.  THAT is the row-worthy statement, and it is a statement
  about METHOD, not about the objects.  BANKED AS METHOD, REFUSED AS
  MECHANISM.""")

# ============================================================== SECTION D
head("D. THE FIVE THEOREMS -- AND THE ONE THAT CARRIES A FENCE INSIDE IT")

print("""  D1-D5 ARE ADJUDICATED AS A STITCH FAMILY, and the banked antecedents
  carry them:
    (1) EQUIVALENCE PRINCIPLE, EXACT.  The fold is CONTENT-BLIND -- it
        acts on positions, not on what occupies them -- so infall is
        universal and the hitting time is v for every configuration.
        This is the couplings refusal seen kinematically, and it is
        exact rather than approximate BECAUSE there is no coupling to
        differ between test bodies.
    (2) FOCUSING, WITH THE SHEAR ABSENCE FLAGGED AS A DIFFERENCE.  Each
        fold step halves the cell count, so the expansion is
        theta = -ln 2 per step, UNIFORM.  THERE IS NO SHEAR TERM: the
        Raychaudhuri equation's sigma^2 has no referent because the
        contraction is isotropic by construction.  FLAGGED AS A
        DIFFERENCE, NOT AN APPROXIMATION -- a congruence with no shear
        is not a limiting case of one with small shear; the term is
        absent, not small.
    (3) CLAUSIUS, WITH R174c's FENCE *INSIDE* THE ROW AND NOT APPENDED.
        The Landauer accounting gives delta Q = T dS with exact
        constants.  THE FENCE IS PART OF THE STATEMENT: this is the
        BRANCH reading, in which the temperature is a property of a
        chosen branch of the fold history and NOT of the configuration
        alone -- so "T" here is not a state function of the crystal and
        the Clausius relation is exact ONLY along a branch.  Stating it
        any other way overstates it.
    (4) AREA LAW = HALF THE SPECTRUM (R142d) plus the budget boundary
        (R148).  The surface carries half the modes; the budget's
        exhaustion is the boundary.
    (5) CONSERVATION / BIANCHI = ACCESSIBLE + LEDGER = log2 C(n,t)
        (R157).  THE BIANCHI ROLE IS PLAYED BY AN ARITHMETIC IDENTITY,
        which is the cleanest of the five and the most clearly a
        dictionary row rather than a derivation.""")

# ============================================================== SECTION E
head("E. THE ASSEMBLY VERDICT, AND THE RENDERING-MAP LAW APPLIED")

print("""  E1.  THE ASSEMBLY.  By the equation-of-state argument-shape, five
  inputs of this kind are what Einstein's equations follow FROM when
  the tensor dressing exists.  THE DRESSING IS ABSENT THREE WAYS:
  R62's NO BOOSTS IS A THEOREM (the Lorentz-shaped group without the
  Lorentz-shaped geometry); the stress-tensor repair (R171b); and the
  three failed curvatures with R160's SPACE NEVER WARPS.  SO THE
  VERDICT IS: THE CRYSTAL DERIVES THE EQUATION-OF-STATE CONTENT AND
  REFUSES THE TENSOR FORM.  Section B now adds a FOURTH absence and it
  is the sharpest, because it is about the PAIRING rather than the
  group: THERE IS NO CANONICAL SELF-PAIRING AND NO ORDERED VALUE GROUP,
  SO A SIGNATURE IS NOT DEFINABLE.

  E2.  THE JACOBSON NAME IS HELD SEPARATE FROM THE ARGUMENT-SHAPE, as
  instructed: the ARGUMENT-SHAPE is adjudicated on its own structure
  here and the ATTRIBUTION is [OK] AND UNSCANNED, pending the scanner.
  If the attribution fails, the assembly verdict is unaffected.

  E3.  THE RENDERING-MAP LAW IS APPLIED TO THE TWO OBSERVATION-TOUCHING
  ROWS, AS THE STANDING AMENDMENT REQUIRES.
    LAPSE <-> BUDGET: the lapse N is a metric component of a spacetime
      rendering; the budget is a banked in-model quantity.  NO
      RENDERING MAP EXISTS between them -- the same missing map R165a
      banks on the spectral side.  THE PLACEMENT IS THEREFORE DECLINED
      AS A PHYSICAL IDENTIFICATION and kept ONLY as an in-model
      statement: the budget is exhausted at the boundary, which is
      R148's content and needs no lapse.
    THE NO-HAIR INVENTORY: "mass = weight" and "spin = filtered
      residue" are placements of OBSERVED quantities onto in-model
      ones.  NO RENDERING MAP IS EXHIBITED, so BOTH ARE DECLINED as
      identifications and kept as VOCABULARY.  The charge slot being
      structurally empty is an in-model statement and survives -- it
      says the model has no third label, which needs no map.""")

# ============================================================== SECTION F
head("F. THE CITE SWEEP")
cites = [
    ("R62 no boosts is a theorem",
     "NO.BOOSTS.IS.A.THEOREM.AND.SL2.IS.A.SPIN.GROUP.ACTING.ELSEWHERE"),
    ("R147 the fold is the dynamics",
     "DYNAMICS PROPER IS THE FOLD"),
    ("R160 space never warps", "SPACE.NEVER.WARPS"),
    ("R157 accessible + ledger conserved",
     "THE SUM IS CONSTANT AT log2 C(n,t) AT EVERY DEPTH OF EVERY CELL"),
    ("R165a the rendering map is missing",
     "the crystal's coarse modes being TREE/HAAR SCALES"),
    ("R188 no observed exponent may be routed without a rendering map",
     "NO.OBSERVED.EXPONENT.MAY.BE.ROUTED.WITHOUT.A.RENDERING.MAP.SO.N.S"
     ".IS.ABSENT.AT.THE.PRECONDITION"),
    ("R192 a shared word is not a shared decomposition",
     "THE.RING.LOSES.UFD.AT.V.SIX.AND.THE.H.MINUS.RHYME.IS.REFUSED"
     ".BECAUSE.CONJUGATION.PRESERVES.ROW.PARITY"),
    ("R176's restatement-family error",
     "THE.ODD.SECTOR.CAPSTONE.SURVIVES.REDUCED.TO.TWO.INDEPENDENT"
     ".INTERSECTIONS.AND.THREE.ENTRIES.HAVE.THE.WRONG.SIGN"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a dictionary assembly, a refused stitch whose\n"
     "failure locates an absence, and two declined placements supply no\n"
     "constraint, bound or computation on harith.")
