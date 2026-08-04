"""R192 -- primes, rings, places.

Adjudicates notes/primes_rings_places.md with notes/scan_class_numbers_weber.md
as the (c) input.  THE h-MINUS RHYME IS TESTED AT ITS PRECONDITION:
"odd" means two different things in the two gradings.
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
head("A. THE UFD THRESHOLD -- RESOLVED, PRIMARY, AND FAR BELOW THE PRIZE")

print("""  A1.  THE SCAN RESOLVES IT PRIMARY.  OEIS A005848 "Cyclotomic fields
  with class number 1" lists 2-power conductors 4, 8, 16, 32 and 64 IS
  ABSENT, so THE FIRST 2-POWER CONDUCTOR WITH h > 1 IS n = 64 (v = 6),
  attributed on the page to Masley-Montgomery (1976) and Washington
  p. 353.  The numeric VALUE of h(Q(zeta_64)) is UNRESOLVED (confirmed
  > 1 by absence only; no candidate value asserted).

  A2.  SO THE BANKED FACT IS SHARP AND THE DISTANCE IS ENORMOUS:""")
for v in (4, 5, 6, 20):
    n = 1 << v
    status = "h = 1 (UFD)" if v <= 5 else "h > 1 (NOT a UFD)"
    print(f"      n = 2^{v:2d} = {n:8d}: {status}")
print(f"""    THE CRYSTAL'S OWN RING LOSES UNIQUE FACTORIZATION AT v = 6,
    AND THE PRIZE SITS AT v = 20 -- FOURTEEN LEVELS ABOVE THE LOSS.
    From v = 6 upward "irreducible" no longer implies "prime" in
    Z[zeta_n], and Kummer's ideal theory is the classical repair for
    exactly these rings.  THE LOSS HAPPENS INSIDE THE TOWER, far below
    the prize, and every layer ring Z[zeta_{{n/2^l}}] for l <= v - 6 is
    likewise a non-UFD.""")

# ============================================================== SECTION B
head("B. THE h-MINUS RHYME -- REFUSED AT THE PRECONDITION, ON TWO "
     "DIFFERENT INVOLUTIONS")

print("""  B1.  THE PROPOSED RHYME.  The scan's structural combination is that
  h = h+ * h- with h+(zeta_64) = 1 and h(zeta_64) > 1, forcing
  h-(zeta_64) > 1: THE REAL SUBFIELD KEEPS UNIQUE FACTORIZATION
  (conjecturally forever, by Weber) WHILE THE FULL RING LOSES IT.  The
  tempting reading: h- is "the odd part", and the crystal's odd sector
  is where the sporadics live, so the failure sits in the odd half of
  both.

  B2.  THE PRECONDITION TEST: "ODD" NAMES TWO DIFFERENT INVOLUTIONS.
    - h+ / h- SPLITS BY COMPLEX CONJUGATION, sigma: zeta -> zeta^{-1}.
      h- is the MINUS EIGENSPACE of that involution -- "odd" in the
      EIGENVALUE sense (conjugation acts by -1).
    - THE FOLD'S EVEN/ODD SPLITS BY ROW PARITY: the pushforward
      annihilates chi_r for r ODD and halves the label for r EVEN.
      "Odd" here is the PARITY OF AN INTEGER INDEX.
  THESE ARE DIFFERENT GRADINGS OF DIFFERENT OBJECTS, AND THE DECISIVE
  CHECK IS WHETHER CONJUGATION EVEN MIXES THE PARITY CLASSES:""")

for v in (4, 6, 10, 20):
    n = 1 << v
    bad = [r for r in range(n) if (r % 2) != ((-r) % n) % 2]
    print(f"    n = 2^{v:2d}: rows r with parity(r) != parity(-r mod n): "
          f"{len(bad)}  ->  conjugation PRESERVES row parity: {not bad}")

print("""    CONJUGATION ACTS *WITHIN* EACH PARITY CLASS, because n is even so
    -r has the same parity as r.  THE TWO GRADINGS ARE INDEPENDENT:
    conjugation cannot carry an even row to an odd one, so the minus
    eigenspace is NOT the odd sector and does not sit inside it.

  B3.  SO THE RHYME IS REFUSED AT ITS PRECONDITION.  h- is not "the odd
  part" in the crystal's sense of odd; it is the -1 eigenspace of a
  DIFFERENT involution that is blind to the crystal's parity grading.
  A shared English word is not a shared decomposition.  THIS IS R174's
  ANGLE-VS-LABEL DISCIPLINE AGAIN -- two things called "odd", living on
  different structures, and neither sentence may be quoted for the
  other.

  B4.  AND WHAT SURVIVES IS WORTH KEEPING, STATED WITHOUT THE RHYME:
  THE REAL SUBFIELD KEEPS UFD (Weber, unconditional through v = 7 per
  the scan, with the v = 8 sourcing tension carried) WHILE THE FULL
  RING LOSES IT AT v = 6.  That is a genuine asymmetry of the
  coefficient ring under conjugation.  IT IS NOT THE CRYSTAL'S
  EVEN/ODD ASYMMETRY, and no round may cite one as evidence for the
  other.""")

# ============================================================== SECTION C
head("C. THE CLASS-GROUP-BLINDNESS QUESTION -- REGISTERED, WITH ITS "
     "ANSWER CONSTRAINED IN ADVANCE")

print("""  C1.  THE QUESTION, AS THE BRIEF SETS IT: does the class group of the
  layer rings enter any banked structure -- is some measured quantity
  secretly h-sensitive -- or is the model CLASS-GROUP-BLIND, which
  would itself be a clean absence?  REGISTERED, NOT ANSWERED, as
  instructed.

  C2.  BUT ONE CONSTRAINT CAN BE STATED NOW AND IT NARROWS BOTH
  BRANCHES: h IS A GLOBAL CLASS INVARIANT -- A SINGLE NUMBER ATTACHED
  TO A FIELD -- WHICH IS A TOTAL IN R126's SENSE.  R126 banks that
  identities and totals NEVER supply the split.  SO EVEN ON THE BRANCH
  WHERE A BANKED QUANTITY TURNS OUT TO BE h-SENSITIVE, h CANNOT SUPPLY
  THE COLLISION SPLIT, and the discovery would be a structural
  curiosity rather than a route.  THE BLINDNESS BRANCH IS THEREFORE THE
  MORE INFORMATIVE ONE, and it would match the totals/split pattern
  exactly: everything banked is valuation-level and character-level,
  i.e. BELOW where h lives.

  C3.  THE FENCE THE BRIEF DEMANDS IS KEPT AND IS NOW DOUBLY EARNED: NO
  CLAIM THAT SPORADICS "ARE" FAILURES OF UNIQUE FACTORIZATION.  The
  shapes rhyme -- both are phenomena invisible to naive element-level
  reasoning -- but the objects differ, and section B showed the one
  proposed bridge between them fails at its precondition.  NAMING
  REQUIRES AN EXACT STATEMENT OR STAYS OUT.""")

# ============================================================== SECTION D
head("D. LOCAL-NOT-GLOBAL -- THE SECOND CLASSICAL ADDRESS")

print("""  D1.  THE NAMING, AND IT IS CLEAN BECAUSE EVERY WORD IS BANKED.
  W_p STRICTLY CONTAINING W says there are vanishing sums AT the place
  p that do not come from char-0 solutions -- so THE SPORADIC SECTOR IS
  LOCAL-NOT-GLOBAL CONTENT, the failure shape the local-global
  principle's obstructions measure.  R189 reached the same separation
  from the geometry side ("the geometry produces only relations valid
  in EVERY characteristic, and the sporadics are not universal"), so
  this is one fact with a second vocabulary rather than a new one.

  D2.  THE ONE USEFUL CONSEQUENCE: THE PRIZE QUESTION GETS A SECOND
  CLASSICAL ADDRESS, IN ONE SENTENCE WITH EVERY WORD BANKED --
  "BOUND THE LOCAL-NOT-GLOBAL CONTENT AT A COMPLETELY SPLIT PLACE OF A
  2-POWER CYCLOTOMIC FIELD AT KNIFE-EDGE WEIGHTS."  Admissibility
  n | p - 1 IS complete splitting in Q(zeta_n); the field is the
  2-power cyclotomic whose UFD failure section A dated at v = 6; the
  weights are the knife-edge the census measures.  PLACEABLE NEXT TO
  THE LAM-LEUNG PEDIGREE AS THE PROBLEM'S SECOND CLASSICAL ADDRESS.

  D3.  AND THE COUNTING LAW IS EXPLICIT: A SECOND ADDRESS IS A SECOND
  ADDRESS.  It supplies no constraint, bound or computation; it makes
  the problem findable by a second community, which is worth something
  and is worth exactly zero bits.  R191's Sha kinship is grounded by
  this vocabulary and remains NAMING ONLY for the same reason.""")

# ============================================================== SECTION E
head("E. THE CITE SWEEP")
cites = [
    ("R126 an index is a total", "AN INDEX IS A TOTAL"),
    ("R174's angle-vs-label discipline precedent",
     "CHAOS.IS.THE.RENDERED.FACE.OF.ULTRAMETRIC.DESCENT.BUT.IT.IS.ABSENT"
     ".AT.FINITE.V"),
    ("R189 the geometry produces only universal relations",
     "GENUS.ZERO.IS.ONE.FACT.WITH.THREE.FACES.AND.THE.SERRE.AND.RESIDUE"
     ".IDENTIFICATIONS.ARE.REFUSED"),
    ("R191 the Sha kinship is naming only",
     "THE.THABIT.AND.PIERPONT.MEMBERSHIPS.ARE.NULL.ORDINARY.AND.THE"
     ".TERNARY.LAYER.HAS.NO.SEAT.ON.THE.CRYSTAL"),
    ("R159 the sporadic sector IS the char-p-only weights",
     "the sporadic sector IS the char-p-only weights"),
    ("R188 a side-switch cannot be a route",
     "THE.NEWTON.EXCHANGE.IS.A.PARTITION.EQUALITY.VALID.AT.EVERY"
     ".ADMISSIBLE.CELL.SO.A.SIDE.SWITCH.CANNOT.BE.A.ROUTE"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a dated threshold, a refused rhyme, a\n"
     "registered question and a second address supply no constraint,\n"
     "bound or computation on harith.")
