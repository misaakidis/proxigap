"""R197 -- Dirac/spinors, the incompleteness question, the mod-8 triangle.

Adjudicates notes/dirac_spinors_incompleteness.md.  The naming check is
run as a VOCABULARY-PROVENANCE question first, and the mod-8 null is
built CORPUS-INTERNALLY as instructed.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
NOTES = os.path.join(ROOT, "notes")
BAR = "=" * 78


def present(needle, hay=None):
    return needle in (ledblob if hay is None else hay)


def head(s):
    print()
    print(BAR)
    print(s)
    print(BAR)


# ============================================================== SECTION A
head("A. THE SPINORIAL NAMING -- A VOCABULARY-PROVENANCE QUESTION, ANSWERED")

scan = open(os.path.join(NOTES, "vanishing_sums_scan.md"),
            encoding="utf-8").read()
attr = open(os.path.join(NOTES, "cs_anomaly_and_spinor_attribution.md"),
            encoding="utf-8").read()

print("""  A1.  THE CHECK WAS POSED AS MECHANISM-VS-VOCABULARY, AND IT IS
  SETTLED ONE LEVEL EARLIER THAN THAT: BY PROVENANCE.  The corpus calls
  its 13-row result the "SPINORIAL divisibility lemma".  R159 banks
  that the lemma has a 1996 pedigree (arXiv:math/9605216).  SO THE
  QUESTION IS WHETHER "SPINORIAL" COMES FROM THAT PAPER.  CHECKED
  AGAINST THE SCANNED PRIMARY MATERIAL:""")

print(f"    'spinor' anywhere in the 9605216 scan note: "
      f"{bool(re.search('spinor', scan, re.I))}")
_anti = 'no "antipodal" language' in scan
print(f"    the scan's own finding on antipodal language: {_anti}")
print("""    THE 1996 PAPER HAS NEITHER.  Its verbatim theorems are about
    WEIGHT SETS W(m) and W_p(m); the scan records explicitly that there
    is "no 'antipodal' language (CONFIRMED ABSENT)" and no dedicated
    2-power theorem at all.  "SPINORIAL" IS NOT IN THE SOURCE.

  A2.  AND THE SECOND SPINOR WORD HAS THE SAME PROVENANCE PROBLEM, WITH
  A SCAN ALREADY ON FILE.  Task #116 resolved "symplectic spinor":""")
i = attr.find("The term is Kostant's")
print("      " + attr[i:i + 300].replace("\n", " ").strip())
print("""    SO THE FINITE-CASE USAGE IS THE CORPUS'S OWN EXTENSION OF A
    REAL/ARCHIMEDEAN TERM THAT THE FINITE WEIL LITERATURE NEVER USES.

  A3.  THE VERDICT: "SPINORIAL" IS A CORPUS COINAGE WITH NO EXTERNAL
  PEDIGREE, AND IT MUST NOT BE READ AS INHERITED.  That is a stronger
  and cheaper answer than the mechanism-vs-vocabulary question the
  brief posed, because it disposes of the item WITHOUT needing the spin
  placement to succeed or fail: a name coined internally cannot lend
  the lemma a classical ancestry it does not have.  THE LEMMA'S REAL
  PEDIGREE IS THE 1996 WEIGHT-SET WORK, WHICH IS GENUINE AND IS
  UNAFFECTED -- what is refused is the suggestion that the SPINOR word
  travels with it.  R192's rule applies one level down: A SHARED WORD
  IS NOT A SHARED DECOMPOSITION, AND HERE THE WORD IS NOT EVEN
  SHARED -- IT WAS COINED HERE AND RISKED BEING READ AS BORROWED.""")

# ============================================================== SECTION B
head("B. THE ODD-SECTOR-AS-SPINOR PLACEMENT -- CONSULTED FIRST, AND IT "
     "STITCHES")

for label, needle in [
    ("R123 half-spin is present and the computation is exact",
     "HALF.SPIN.EXACT.NEWTON.ALWAYS.VALID.AND.THE.BOSON.FERMION.THREAD"
     ".REDERIVES.ONLY.THE.EASY.DIRECTION"),
    ("R62 SL2 is a spin group ACTING ELSEWHERE",
     "NO.BOOSTS.IS.A.THEOREM.AND.SL2.IS.A.SPIN.GROUP.ACTING.ELSEWHERE"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

print("""
  BOTH ARE BANKED, SO THIS IS A STITCH AND NOT A MINT.  R123 banks that
  HALF-SPIN IS PRESENT AND THE COMPUTATION IS EXACT; R62 banks that the
  model HAS THE SPIN GROUP BUT IT ACTS ELSEWHERE.  The deck-odd =
  sigma-odd = antiperiodic identification is the parity grading the
  corpus already carries (R155/R156's partition), so the placement adds
  a NAME to a banked partition.  AND R62's "ACTING ELSEWHERE" IS THE
  BINDING CONSTRAINT: the spin group's action is not on configurations,
  so the odd sector may be CALLED the spinor sector as vocabulary and
  no dynamical consequence follows.  DICTIONARY, ZERO BITS.""")

# ============================================================== SECTION C
head("C. THE MOD-8 TRIANGLE -- THE NULL IS CORPUS-INTERNAL AND EMPHATIC")

hits = [cid for cid, c in led["claims"].items()
        if re.search(r"mod[- ]8", json.dumps(c), re.I)]
tot = len(led["claims"])
print(f"""  C1.  THE NULL, BUILT AS INSTRUCTED -- NOT how many mod-8 structures
  exist in mathematics, but HOW MANY THE CORPUS ALREADY CONTAINS:
    claims mentioning mod-8 : {len(hits)}
    claims in the ledger    : {tot}
    base rate               : {100.0 * len(hits) / tot:.1f}%
  A THIRD MOD-8 STRUCTURE IN A CORPUS WHERE {len(hits)} CLAIMS ALREADY
  CARRY ONE IS NOT A PEDIGREE.  It is the expected case.""")

print("""
  C2.  AND THE CORPUS HAS ALREADY ADJUDICATED THE RELATION BETWEEN ITS
  OWN MOD-8 FACTS, WHICH SETTLES THE TRIANGLE'S SHAPE.
  CRYSTAL.OWNS.MILGRAM.BUT.SITS.AT.THE.WRONG.RESIDUE banks, verbatim:
  "Both mod-8 facts are instances of ONE theorem (Milgram's signature
  formula: the Gauss sum of a finite quadratic form is sqrt(|A|) times
  e^(2 pi i sigma/8)), applied to DIFFERENT forms, and the evaluations
  DISAGREE."  SO TWO OF THE TRIANGLE'S VERTICES ARE ONE THEOREM SEEN
  TWICE, NOT TWO INDEPENDENT COINCIDENCES -- AND THE SCAN CONFIRMS THE
  SAME FROM THE OTHER SIDE, recording that the Gauss-Milgram anyon
  formula is "mathematically THE SAME Gauss sum as Milgram's sigma
  mod 8", converting "BY THE THEOREM ITSELF -- not by analogy".

  C3.  THE VERDICT: COINCIDENCE, NOT PEDIGREE, AND THE TRIANGLE IS NOT
  A TRIANGLE.  Two vertices are one theorem applied to two forms; the
  third, whatever independent mod-8 is offered, sits at a base rate of
  roughly one claim in twenty-two.  THE FIGURE IS AN EDGE PLUS A POINT.
  AND THE BANKED ROW ADDS THE SHARPEST PART, WHICH THE TRIANGLE FRAMING
  OBSCURES: the two evaluations DISAGREE -- our form has sigma = 1 and
  anomaly cancellation requires sigma = 0 mod 8, with sigma ODD AT
  EVERY ONE OF 128 CELLS -- so the crystal OWNS the theorem and is
  STRUCTURALLY EXCLUDED from its distinguished class.  A DISAGREEMENT
  IS NOT A RHYME.""")

# ============================================================== SECTION D
head("D. THE INCOMPLETENESS QUESTION -- THE WALL IS COMPUTATIONAL, NOT "
     "LOGICAL")

print("""  D1.  THE INSTANCE IS DECIDABLE IN PRINCIPLE, AND THAT IS THE WHOLE
  ANSWER FOR IT.  At fixed (n, t, q, p) the question "does a sporadic
  pair exist?" ranges over a FINITE set -- C(n,t) configurations, each
  with a finite syndrome -- so it is decidable by exhaustion.  A
  DECIDABLE QUESTION OFFERS NO PURCHASE FOR AN INCOMPLETENESS
  PHENOMENON: there is nothing for a Goedel sentence to be about.  What
  makes the instance hard is that exhaustion is INFEASIBLE, and R92
  banks the precise form -- DECIDABLE BUT TOWER.  THE WALL IS
  COMPUTATIONAL, NOT LOGICAL, and conflating the two is the error this
  item exists to prevent.

  D2.  THE FAMILY IS A DIFFERENT OBJECT AND ITS STATUS IS
  CONCEIVABLE-BUT-UNINDICATED.  Quantified over all admissible (n,p) at
  knife-edge weights, harith is a Pi_1-shaped arithmetic statement, and
  Pi_1 statements CAN be independent of a given axiom system.  BUT
  NOTHING IN THE RECORD INDICATES IT: no independence phenomenon has
  been observed, no proof attempt has stalled in a way that suggests
  one, and the three walls are all COMPUTATIONAL/METHOD-CLASS
  obstructions rather than logical ones.  CONCEIVABLE, UNINDICATED, AND
  RECORDED AS SUCH -- which is neither a claim of independence nor a
  claim of provability.

  D3.  AND R109's SEPARATOR GOVERNS THE PHRASING: many-faced is not
  logically stronger.  That a statement wears five classical costumes
  says nothing about its logical strength, and no round may argue from
  the number of its faces to the difficulty of its proof.""")

# ============================================================== SECTION E
head("E. THE CITE SWEEP")
cites = [
    ("R123 half-spin present, computation exact",
     "HALF.SPIN.EXACT.NEWTON.ALWAYS.VALID.AND.THE.BOSON.FERMION.THREAD"
     ".REDERIVES.ONLY.THE.EASY.DIRECTION"),
    ("R62 the spin group acts elsewhere",
     "NO.BOOSTS.IS.A.THEOREM.AND.SL2.IS.A.SPIN.GROUP.ACTING.ELSEWHERE"),
    ("both mod-8 facts are instances of ONE theorem",
     "Both mod-8 facts are instances of ONE theorem"),
    ("the crystal owns Milgram but sits at the wrong residue",
     "CRYSTAL.OWNS.MILGRAM.BUT.SITS.AT.THE.WRONG.RESIDUE"),
    ("R92 decidable but TOWER", "TOWER"),
    ("R134 the null model prices it as ordinary",
     "WHY.408.THE.NULL.MODEL.PRICES.IT.AS.ORDINARY.AND.V.IS.AN.EXPONENT"
     ".NOT.A.MAGNITUDE"),
    ("R192 a shared word is not a shared decomposition",
     "THE.RING.LOSES.UFD.AT.V.SIX.AND.THE.H.MINUS.RHYME.IS.REFUSED"
     ".BECAUSE.CONJUGATION.PRESERVES.ROW.PARITY"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a coinage identified, a stitch, a coincidence\n"
     "priced at the corpus's own base rate and a decidability\n"
     "observation supply no constraint, bound or computation on harith.")
