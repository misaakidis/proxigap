"""R190 -- Birch-Swinnerton-Dyer and the underlying tree.

Adjudicates notes/bsd_and_the_tree.md.  CONSULT FIRST, as the brief
requires: R103's Millennium batch DID reach BSD, and recorded it as
NO CONTACT -- which is absence-of-mention, not a structural kill.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()
BAR = "=" * 78


def present(needle, hay=None):
    return needle in (ledblob if hay is None else hay)


def head(s):
    print()
    print(BAR)
    print(s)
    print(BAR)


# ============================================================== SECTION A
head("A. THE CONSULT THE BRIEF ORDERED -- R103 DID REACH BSD")

print("""  A1.  THE BRIEF ASKS: 'did R103's Millennium batch place BSD?  If yes,
  stitch to its row; if no, this round is the placement.'  IT REACHED
  IT AND RECORDED AN ABSENCE.  R103 item 5 banks a 5-OF-7 MILLENNIUM
  DIAGNOSTIC whose BSD row reads, verbatim:""")
i = routes.find("Birch-S-D")
print("      " + routes[i:i + 70].split("\n")[0].strip())
print(f"    row present in ROUTES: {present('Birch-S-D', routes)}")
print("""
  A2.  AND THE DISTINCTION MATTERS, BECAUSE IT SETS THIS ROUND'S BAR.
  'ZERO OCCURRENCES IN Domain/' IS ABSENCE-OF-MENTION, NOT A STRUCTURAL
  KILL.  R103 did not argue that no contact could exist; it recorded
  that nobody had made one.  So this round is ENTITLED to attempt the
  placement -- but it must not present a contact as surprising when the
  prior round simply had not looked, and if the placement banks THE
  DIAGNOSTIC TABLE'S BSD ROW CHANGES from NO CONTACT to SHAPE.
  RECORDED AS A TABLE UPDATE, appended not rewritten.

  A3.  AND THE TABLE'S OWN VERDICT CONSTRAINS WHAT A NEW CONTACT CAN
  BE.  R103's pattern sentence is banked: 'THE PATTERN IS NEGATIVE AND
  UNIFORM: exactly ONE of the five supplies an instrument, and it is
  the one whose content is a BARRIER.  The other four supply shape
  only.'  A BSD CONTACT THEREFORE ENTERS AS SHAPE UNLESS IT SUPPLIES AN
  INSTRUMENT, AND THIS ROUND SUPPLIES NONE.""")
for label, needle in [
    ("R103's pattern: exactly one supplies an instrument",
     "exactly ONE of the five supplies an"),
    ("R103: Hodge is the sibling, the other two are cousins",
     "Hodge is the sibling; the other two are"),
]:
    print(f"    [{'PRESENT' if present(needle, routes) else 'MISSING':7s}] "
          f"{label}")

# ============================================================== SECTION B
head("B. THE INGREDIENT ROUTING -- THREE TYPES, ONE OF THEM TREE-NATIVE")

print("""  B1.  TREE-NATIVE: THE LOCAL MULTIPLICATIVE DATA.  At a prime of
  multiplicative reduction E is a Tate curve G_m/q_E^Z, the component
  group is cyclic of order v_p(q_E), and the Tamagawa number c_p reads
  that valuation off [OK, UNSCANNED].  THE SCAN BATCH DOES NOT COVER
  THIS: it resolved the isogeny-volcano structure theorem ('level =
  valuation of the conductor f') and Pizer's Ramanujan graphs, and
  Tate-curve component groups were not in the batch.  SO THE
  TREE-NATIVE ROUTING IS ASSERTED ON OWN-KNOWLEDGE AND IS FLAGGED AT
  EVERY USE.  What it says, if it holds: the tree supplies BSD's local
  factors at exactly the places where the curve degenerates toward the
  crystal -- a DEPTH is read as a component order.

  B2.  INTERIOR-GLOBAL: THE RANK AND THE REGULATOR.  The rank is a
  Mordell-Weil object over Q and the regulator is an archimedean height
  pairing.  NEITHER LIVES ON ANY ONE TREE.  This is the interior's
  global content and the crystal has no access to it.

  B3.  ANALYTIC: THE a_p.  L(E,s) is assembled from local counting
  factors, and the a_p are precisely the Frobenius freedom the interior
  keeps and the crystal FREEZES -- which is R182's secrecy law seen
  from the other side (2-smoothness makes the crystal's arithmetic
  free of exactly the freedom that carries this content).

  B4.  SO THE ROUTING IS 1 OF 3 TREE-NATIVE, AND THE TWO THAT ARE NOT
  ARE THE TWO THE CONJECTURE IS ABOUT.  That is the round's honest
  shape and it is stated before any pattern claim.""")

# ============================================================== SECTION C
head("C. THE TOTALS/SPLIT READING -- A SHAPE KINSHIP, AND *NOT* A SIXTH "
     "CONFIRMATION")

print("""  C1.  THE READING.  An L-function's order of vanishing is an ANALYTIC
  TOTAL, assembled from counting data.  A rank is a SPLIT-type object,
  a basis of generators -- which points, not how many local counts.
  R126 banks that identities and totals NEVER supply the split.  SO BSD
  IS A CONJECTURED BRIDGE ACROSS THE TOTALS/SPLIT DIVIDE, and the model
  recognizes it as its own kind of hard.

  C2.  BUT THE PRECONDITION TEST FIRES, AND IT IS THE SAME ONE R181d
  RAN.  R126's DIAGNOSTIC IS A STATEMENT ABOUT QUANTITIES DEFINED ON
  CONFIGURATIONS -- it discriminates among things that take a t-subset
  of mu_n as an argument.  BSD's RANK TAKES AN ELLIPTIC CURVE OVER Q AS
  ITS ARGUMENT.  THE DIAGNOSTIC CANNOT BE APPLIED TO BSD AT ALL; what
  is happening is that TWO STATEMENTS HAVE THE SAME SHAPE.

  C3.  SO THE RECORD MUST NOT MOVE, AND R181d SET THE PRECEDENT
  EXPLICITLY: 'THIS ROUND ADDS NOTHING TO THE 5-FOR-5 RECORD AND MUST
  NOT BE COUNTED AS A SIXTH CONFIRMATION.'  THE SAME APPLIES HERE.  The
  totals/split diagnostic remains 5-for-5; BSD is a SHAPE KINSHIP and
  is not a test of it, because a statement the diagnostic cannot take
  as an argument cannot confirm it.  NAMING, COUNTING LAW, ZERO BITS.""")
for label, needle in [
    ("R181d: not a sixth confirmation",
     "5-for-5 record and must not be counted as a sixth confirmation"),
    ("R126: an index is a total", "AN INDEX IS A TOTAL"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

# ============================================================== SECTION D
head("D. THE TWO-WORLDS PATTERN -- THIRD INSTANCE, WITH TWO RIDERS")

print("""  THE PATTERN: on the geometric/function-field side the statement is
  theorem or theorem-adjacent; on the archimedean/Q side it is open.
  THREE INSTANCES CLAIMED -- critical lines, RR exactness, BSD.  BOTH
  EARLIER INSTANCES CARRY BANKED RIDERS THAT THE BRIEF OMITS:

    INSTANCE 1, CRITICAL LINES.  R89 banks 'THE WEIL PRECEDENT INVERTS
    ... Square-root cancellation is not what harith needs; it is what
    we ALREADY HAVE, as an IDENTITY ... Weil's |alpha| = sqrt(q) is the
    hard-won CONCLUSION of the function-field RH; our analogue of it is
    the FREE STARTING LINE.'  So the geometric side being 'solved' does
    not mean the programme inherits a solved problem -- it means the
    geometric side's prize is our starting point and our difficulty is
    elsewhere.  THE RIDER IS MANDATORY.

    INSTANCE 2, RR EXACTNESS.  R189 banks that g = 0's three
    consequences are ONE FACT WITH THREE FACES and that the genus
    grading is A COMMON INDEX, NOT A SHARED MECHANISM.  So 'exact
    bookkeeping at g = 0' is not an independent instance of a pattern;
    it is the same vanishing invariant again.

    INSTANCE 3, BSD.  Function-field BSD is theorem-adjacent via
    Tate/Artin-Tate [OK, UNSCANNED -- the scan batch did not cover it];
    the Q side is open.

  VERDICT: THE PATTERN IS REAL AS A DESCRIPTION AND IS NOT EVIDENCE.
  Three statements being easier on the geometric side than at the
  archimedean place is a well-known feature of arithmetic geometry, not
  a discovery of this programme, and with R89's inversion attached the
  pattern does not even point in a helpful direction -- it says the
  side we resemble is the side where the problems are already solved,
  and that our content sits at the place we do not resemble.""")

# ============================================================== SECTION E
head("E. THE ANSWER TO THE QUESTION ASKED")

print("""  'Is BSD a property arising from the underlying tree?'  NO, AND THE
  SHAPE OF THE NO IS THE ROUND'S PRODUCT:

    THE TREE SUPPLIES BSD's LOCAL INGREDIENTS -- the multiplicative-
    reduction data, where a valuation is read as a component order
    [OK, unscanned] -- AND IN THE TREE'S OWN GEOMETRIC WORLD NEARLY THE
    WHOLE THEOREM.  WHAT DOES NOT ARISE FROM THE TREE IS EXACTLY THE
    CONJECTURE'S OPEN CONTENT: the archimedean/global bridge from
    counting totals to a rational basis.  THE MYSTERY IS NOT IN THE
    TREE; IT IS IN THE RENDERING.

  AND THE ONE SENTENCE THAT MAKES IT MORE THAN A RESTATEMENT: THE TREE
  IS WHERE BSD IS EASY, WHICH IS WHY THE TREE CANNOT BE WHERE BSD IS
  HARD.  A structure that supplies the computable local factors and the
  solved geometric case is, by that very fact, not the structure
  carrying the open content.  THE SAME SENTENCE IS TRUE OF harith WITH
  THE SIDES SWAPPED, AND THAT ASYMMETRY IS WHY THE KINSHIP IS A SHAPE
  AND NOT A TRANSFER.""")

# ============================================================== SECTION F
head("F. THE CITE SWEEP")
cites = [
    ("R103 BSD row: NO CONTACT", "Birch-S-D", routes),
    ("R103 pattern: exactly one supplies an instrument",
     "exactly ONE of the five supplies an", routes),
    ("R181d: not a sixth confirmation",
     "5-for-5 record and must not be counted as a sixth confirmation", None),
    ("R126 an index is a total", "AN INDEX IS A TOTAL", None),
    ("R89 the Weil precedent inverts", "THE WEIL PRECEDENT INVERTS", None),
    ("R189 genus zero is one fact with three faces",
     "GENUS.ZERO.IS.ONE.FACT.WITH.THREE.FACES.AND.THE.SERRE.AND.RESIDUE"
     ".IDENTIFICATIONS.ARE.REFUSED", None),
    ("R178 the crystal is the cusp",
     "GENUS.ONE.IS.ABSENT.AT.FINITE.V.BECAUSE.NOTHING.PERIODIZES.AND.THE"
     ".CRYSTAL.IS.THE.CUSP", None),
    ("R182 the cusp keeps no computational secret",
     "THE.CUSP.KEEPS.NO.COMPUTATIONAL.SECRET.BECAUSE.TWO.SMOOTHNESS.MAKES"
     ".ITS.DISCRETE.LOG.FREE.AND.THE.FOLD.IS.NOT.ONE.WAY", None),
]
bad = 0
for label, needle, hay in cites:
    ok = present(needle, hay)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a routing, a shape kinship that is not a\n"
     "confirmation, and a pattern that is a description supply no\n"
     "constraint, bound or computation on harith.  Nothing about\n"
     "harith gains or loses probability from BSD's status.")
