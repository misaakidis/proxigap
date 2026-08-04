"""R201 -- the one-precondition family, and the price.

Adjudicates notes/bell_and_paradoxes.md.  R49 is consulted FIRST as
instructed, and the reasoner's own flagged "new debt category" claim is
TESTED rather than assumed.
"""
import itertools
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
head("A. THE CONSULT: R49 ALREADY BANKED THE DISPOSITION, ON A DIFFERENT "
     "GROUND")

print("""  A1.  SAID PLAINLY, AS THE BRIEF ASKS: THIS ROUND IS LARGELY A
  CONSOLIDATION OF R49 PLUS THE NEW COMMUTATIVITY SPINE.
  OPEN.PROBLEMS.SURVEY.REVISED.THREE.CATEGORIES banks the measurement
  problem as moved "DISSOLVED -> NOT STATABLE IN THE MODEL", with the
  reason given verbatim: "a paradox needs two conflicting evolutions
  and this model has one, which is a property of our definition rather
  than a resolution of anyone's conflict."

  A2.  AND THE TWO GROUNDS ARE INDEPENDENT, WHICH IS WORTH RECORDING
  RATHER THAN COLLAPSING.  R49's ground is an EVOLUTION COUNT: one
  evolution, so no conflict to resolve.  R198/R199's ground is an
  ALGEBRA FACT: the observable algebra is commutative, measured at
  zero, so every observable has a definite value and nothing selects.
  NEITHER IMPLIES THE OTHER -- a model could have one evolution and a
  noncommutative algebra, or two evolutions and a commutative one.
  THE DISPOSITION IS THEREFORE OVER-DETERMINED, WITH TWO INDEPENDENT
  BANKED GROUNDS, AND THAT IS STRONGER THAN EITHER ALONE.

  A3.  AND R49's FENCE IS THE ONE THIS ROUND MOST NEEDS AND IS ADOPTED
  VERBATIM: the row "belongs with 'quasicrystals are impossible':
  STATEMENTS MADE TRUE BY STRUCTURE, NOT PARADOXES RESOLVED."  SO THE
  WHOLE FAMILY BELOW IS A FAMILY OF NON-STATEMENTS, NOT OF SOLUTIONS,
  AND NO ROUND MAY PRESENT THE CRYSTAL AS HAVING RESOLVED ANYTHING.""")

for label, needle in [
    ("R49: measurement problem NOT STATABLE IN THE MODEL",
     "NOT STATABLE IN THE MODEL"),
    ("R49: statements made true by structure, not paradoxes resolved",
     "statements made true by structure, not paradoxes resolved"),
    ("R198: the observable algebra commutes",
     "HARD.CORE.IS.NOT.PAULI.AND.BELL.VIOLATION.IS.IMPOSSIBLE.BECAUSE"
     ".THE.OBSERVABLE.ALGEBRA.COMMUTES"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

# ============================================================== SECTION B
head("B. THE ONE-PRECONDITION FAMILY -- ONE DISSOLUTION IN FOUR COSTUMES")

print("""  BELL, KOCHEN-SPECKER, GHZ AND HARDY ALL REQUIRE THE SAME MISSING
  PRECONDITION, AND THE COUNTING LAW IS EXPLICIT: THIS IS *ONE*
  DISSOLUTION, NOT FOUR RESULTS.
    BELL          needs incompatible measurement settings, i.e. a
                  NONCOMMUTATIVE algebra; with a joint distribution
                  every inequality is satisfied.
    KOCHEN-SPECKER needs contextuality -- an observable's value
                  depending on which commuting set it is measured
                  with.  IN A COMMUTATIVE ALGEBRA THERE IS ONLY ONE
                  CONTEXT, so there is nothing for a value to depend on.
    GHZ           needs a deterministic contradiction among
                  incompatible observables; with all observables
                  simultaneously definite there is no contradiction to
                  derive.
    HARDY         needs a nonzero-probability event forbidden by a
                  local-realist model; a commutative algebra IS a
                  local-realist model, so no such event exists.
  FOUR COSTUMES, ONE PRECONDITION, ONE DISSOLUTION.  BANKED AS ONE ROW
  AND COORDINATED WITH R198: R198 OWNS THE BELL ROW AND ITS
  MEASUREMENT; THIS ROW OWNS THE FAMILY AND CITES IT RATHER THAN
  RE-DERIVING IT.  Counting the four separately would be the
  restatement-family error R176 catalogued and R195 caught one round
  ago in the chronology-protection item.""")

# ============================================================== SECTION C
head("C. THE PRICE -- THE ROUND'S REAL CONTENT, NOTHING SOFTENED EITHER "
     "WAY")

print("""  C1.  THE HARD HALF, STATED FIRST AND NOT SOFTENED: NATURE VIOLATES
  BELL INEQUALITIES AND THE CRYSTAL CANNOT.  This is not a gap in the
  model's development but a STRUCTURAL IMPOSSIBILITY -- R198 measured
  the commutativity, and a commutative algebra satisfies every Bell
  inequality identically.  IF THE CRYSTAL IS OFFERED AS A MODEL OF
  NATURE, THIS IS THE SHARPEST DISAGREEMENT IN THE QUANTUM SECTOR, AND
  IT IS SHARPER THAN AN UNEXPLAINED VALUE BECAUSE IT IS A PROHIBITION.

  C2.  AND THE SOFT HALF IS NOT A SOFTENING BUT A PRECONDITION, WHICH
  R199's ROW TWO ALREADY SETTLED IN GENERAL FORM.  A Bell violation is
  a statement about correlations between OUTCOMES OF LABORATORY
  MEASUREMENTS ON SPATIALLY SEPARATED SYSTEMS.  THE CRYSTAL'S
  OBSERVABLES ARE FUNCTIONS ON CONFIGURATIONS, AND NO RENDERING MAP
  SENDS ONE TO THE OTHER -- R165a banks the missing map, R188 makes it
  a law.  SO THE DISAGREEMENT IS NOT COMMENSURABLE TODAY: it cannot be
  scored, because the two sides are not statements about one object.

  C3.  THE DISPOSITION, TWO-SIDED AND REGISTERED:
    NOW      -- NOT A LIVE REFUTATION, because the comparison cannot be
                made.  Registering it as one would claim exactly the
                commensurability R188's law denies.
    WHEN A MAP EXISTS -- THE SHARPEST FALSIFIER IN THE QUANTUM SECTOR,
                and it fires immediately: no fitting, no parameter, no
                regime.  A single confirmed violation of a Bell
                inequality by an observable the map covers would kill
                the crystal-as-nature reading outright.
  THAT IS THE PRICE.  IT IS NOT PAID AND IT IS NOT FORGIVEN; IT IS
  OWED, AND THE MAP IS WHAT WOULD PRESENT THE BILL.""")

# ============================================================== SECTION D
head("D. THE NEW-DEBT-CATEGORY CLAIM -- I FLAGGED IT AND IT FAILS AS "
     "STATED")

print("""  D1.  WHAT I FLAGGED, TWO ROUNDS AGO: if noncommutativity were routed
  to the unopened layer, it would open a NEW DEBT CATEGORY, because
  "noncommutativity is BILINEAR, not nonlinear, so it is genuinely not
  a row in 'everything nonlinear'" -- meaning R175's one-debt
  consolidation would need AMENDING rather than extending.  THE
  COORDINATOR ASKED THAT THIS BE TESTED RATHER THAN ASSUMED.  TESTED,
  AND IT FAILS AS STATED.

  D2.  THE BILINEARITY HALF IS CORRECT: a commutator [A,B] = AB - BA is
  BILINEAR in (A,B), and R175's listed debts -- oscillation baselines,
  the -5/3 exponent, strong-force flesh, GW propagation, activations --
  are NONLINEAR.  So on that axis noncommutativity is indeed a
  different kind of object.

  D3.  BUT THE LAYER ALREADY CONTAINS A BILINEAR DEBT, WHICH IS WHAT MY
  FRAMING MISSED.  R168d banks the interaction energy as the
  INTERFERENCE TERM: H(A u B) - H(A) - H(B) = sum_r 2 Re(p_r(A)
  conj(p_r(B))), WHICH IS BILINEAR IN THE TWO CONFIGURATIONS'
  SPECTRA.  CHECKED:""")


def interaction_bilinear(n, q, p):
    """I(A,B) = sum_r 2 Re(p_r(A) conj(p_r(B))) -- test bilinearity in
    the first slot over integer-combination indicator vectors."""
    import cmath
    zeta = [cmath.exp(2j * cmath.pi * a / n) for a in range(n)]

    def psums(v):
        return [sum(v[a] * zeta[(r * a) % n] for a in range(n))
                for r in range(1, q + 1)]

    def I(u, v):
        return sum(2 * (pu * pv.conjugate()).real
                   for pu, pv in zip(psums(u), psums(v)))
    worst = 0.0
    import random
    random.seed(11)
    for _ in range(200):
        u1 = [random.randint(-2, 2) for _ in range(n)]
        u2 = [random.randint(-2, 2) for _ in range(n)]
        w = [random.randint(-2, 2) for _ in range(n)]
        c1, c2 = random.randint(-3, 3), random.randint(-3, 3)
        lhs = I([c1 * a + c2 * b for a, b in zip(u1, u2)], w)
        rhs = c1 * I(u1, w) + c2 * I(u2, w)
        worst = max(worst, abs(lhs - rhs))
    return worst


for (n, q, p) in [(8, 3, 17), (16, 4, 97)]:
    w = interaction_bilinear(n, q, p)
    print(f"    (n,q) = ({n:2d},{q}): max |I(c1 u1 + c2 u2, w) - "
          f"c1 I(u1,w) - c2 I(u2,w)| over 200 trials = {w:.2e}")

print("""    BILINEAR TO MACHINE PRECISION.  SO THE LAYER ALREADY HOLDS A
    BILINEAR OBJECT, AND IT HELD ONE BEFORE NONCOMMUTATIVITY WAS
    PROPOSED.

  D4.  THE CORRECTED FINDING, WHICH IS A CORRECTION OF MY OWN CLAIM:
  NONCOMMUTATIVITY WOULD NOT OPEN A NEW DEBT CATEGORY -- IT WOULD JOIN
  AN IMPRECISION THAT WAS ALREADY THERE.  R175's "every debt is a
  nonlinearity" IS ALREADY INEXACT, because R168d's interaction energy
  is bilinear and sits in the same layer.  THE AMENDMENT OWED IS
  THEREFORE SMALLER AND OLDER THAN I CLAIMED: not "add a new category
  for noncommutativity" but "the consolidation's word NONLINEARITY was
  always doing duty for SOMETHING-BEYOND-THE-FREE-OBJECT, and the layer
  has held a bilinear member since R168d".  MY FRAMING WAS TOO GLIB AND
  THE TEST IS WHAT CAUGHT IT.""")

# ============================================================== SECTION E
head("E. THE CITE SWEEP")
cites = [
    ("R49 the paradox survey, three category changes",
     "OPEN.PROBLEMS.SURVEY.REVISED.THREE.CATEGORIES"),
    ("R49 statements made true by structure",
     "statements made true by structure, not paradoxes resolved"),
    ("R198 the observable algebra commutes",
     "HARD.CORE.IS.NOT.PAULI.AND.BELL.VIOLATION.IS.IMPOSSIBLE.BECAUSE"
     ".THE.OBSERVABLE.ALGEBRA.COMMUTES"),
    ("R199 a shape is not an agreement",
     "THE.MODELS.ANSWER.TO.DOES.IT.AGREE.IS.A.FALSIFIABLE.SHAPE.AND.A"
     ".SHAPE.IS.NOT.AN.AGREEMENT"),
    ("R188 the rendering-map law",
     "NO.OBSERVED.EXPONENT.MAY.BE.ROUTED.WITHOUT.A.RENDERING.MAP.SO.N.S"
     ".IS.ABSENT.AT.THE.PRECONDITION"),
    ("R168d the interaction energy is the interference term",
     "INTERACTION ENERGY WITHOUT INTERACTION DYNAMICS"),
    ("R175 the layer's debts are one debt five times",
     "THE.INTERACTION.LAYERS.DEBTS.ARE.ONE.DEBT.FIVE.TIMES.AND.EVERY.ONE"
     ".IS.A.NONLINEARITY"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a consolidation, one dissolution in four\n"
     "costumes, an owed price and a corrected self-claim supply no\n"
     "constraint, bound or computation on harith.")
