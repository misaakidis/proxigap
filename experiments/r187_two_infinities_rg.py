"""R187 -- self-averaging toward infinity (two limits), and what the
fold's minimization says about RG flow.

Adjudicates notes/self_averaging_infinity_rg.md.  CONSULT-BACKWARDS
FIRST: R168c already split the RG fence, and the brief's proposed names
INVERT the banked ones.
"""
import itertools
import json
import os
from math import comb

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
head("A. THE RG FENCE IS ALREADY TYPED -- AND THE BRIEF'S NAMES INVERT IT")

print("""  A1.  THE BRIEF PROPOSES A 'FENCE UPGRADE ... replacing a blanket
  prohibition with a typed one'.  THERE IS NO BLANKET PROHIBITION TO
  REPLACE.  R168c is banked and reads, verbatim: 'THE SPLIT IS RIGHT AND
  IS THE ITEM'S CONTENT: attached to COUPLINGS, renormalization dies
  (nothing runs); attached to the SCALE-DEPENDENCE OF THE EFFECTIVE
  DESCRIPTION, the crystal not only has it, THE FOLD IS IT.  THE MISFIT
  WAS A CONFLATION OF FLOW WITH RUNNING.'  THE TYPED FENCE EXISTS AND
  HAS EXISTED SINCE R168.

  A2.  AND THE BRIEF'S VOCABULARY INVERTS THE BANKED VOCABULARY, WHICH
  IS THE DANGEROUS PART.  Set the two cuts side by side:

     R168c (BANKED)          THE BRIEF (PROPOSED)
     ---------------------   ------------------------------
     FLOW    = scale-        BLOCKING = the coarse-graining
               dependence               map = the fold
               of the        ............................
               effective     FLOW     = the couplings
               description             running
             = THE FOLD
             = EARNED        (brief: 'the flow half the
                              crystal OWES')
     RUNNING = couplings
             = REFUSED

  THE CUT IS THE SAME CUT.  THE WORD 'FLOW' IS ON OPPOSITE SIDES OF IT.
  R168c banks FLOW as the earned half (the fold); the brief writes 'the
  FLOW half the crystal owes' for the refused half.  IF BOTH PHRASINGS
  ENTER THE CORPUS, 'RG FLOW' BECOMES AMBIGUOUS BETWEEN AN EARNED
  VOCABULARY ENTRY AND A REFUSED ONE.  THE NAMING IS THEREFORE REFUSED
  AND R168c's TERMS STAND: FLOW (earned, = the fold) and RUNNING
  (refused, = couplings).  The brief's 'blocking' is a fine SYNONYM for
  R168c's flow and may be used as one; it may not redefine 'flow'.

  A3.  AND R116's FENCE TRAVELS WHOLE, AS R168c REQUIRES: 'Phenomenon 2
  is an EARNED VOCABULARY entry, not new content -- it names the banked
  fold filtration and adds nothing to it; it may be used as language and
  MUST NOT BE CITED AS A RESULT.'  Every RG-flavored sentence below
  inherits that.""")

for label, needle in [
    ("R168c the split (flow vs running)",
     "THE MISFIT WAS A CONFLATION OF FLOW WITH RUNNING"),
    ("R116 earned vocabulary, not a result",
     "MUST NOT BE CITED AS A RESULT"),
    ("R168c refusal is at the precondition",
     "refused at the precondition, not at the computation"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

# ============================================================== SECTION B
head("B. 'BETA IS IDENTICALLY ZERO' IS THE WRONG STATEMENT")

print("""  The brief writes: 'the beta function is IDENTICALLY ZERO for the
  trivial reason that its argument is empty.'  THAT SENTENCE COMPUTES A
  VALUE WHERE THE BANKED FENCE REFUSES AT THE PRECONDITION.  R168c,
  verbatim: 'any import that needs a beta function, an anomalous
  dimension or a fixed point IN A COUPLING is REFUSED AT THE
  PRECONDITION, NOT AT THE COMPUTATION.'

  A FUNCTION WITH NO ARGUMENTS IS NOT THE ZERO FUNCTION -- IT IS NOT A
  FUNCTION.  'beta = 0' asserts a fact about a defined object and
  invites the inference 'so the theory is scale-invariant / at a fixed
  point', which is exactly the kind of conclusion R116's fence forbids
  drawing from RG language.  THE CORRECT SENTENCE: THERE IS NO BETA
  FUNCTION, BECAUSE THERE ARE NO COUPLINGS; the question is not posable,
  and R167e's precedent is quoted for the shape -- 'a running coupling
  needs a coupling and a scale to run in'.

  THE SAME CORRECTION APPLIES TO 'NO NONTRIVIAL FIXED POINTS'.  The
  brief is right that the dynamics is ABSORBING and terminates in
  exactly v steps (R174), and right to call that 'a terminus, not a
  fixed point with a basin'.  But that is a statement about the FOLD,
  which is the earned half; it must not be phrased as a statement about
  a coupling flow, which does not exist.""")

# ============================================================== SECTION C
head("C. THE CANONICITY IS REAL, AND THE BRIEF MISATTRIBUTES ITS SOURCE")

print("""  C1.  THE PROPOSED UPGRADE, GATED ON R179 AND NOW LIVE: 'the
  Myhill-Nerode quotient is universal/minimal ... THE crystal's RG
  blocking is CANONICAL (scheme-independence by universal property),
  where textbook real-space RG must choose a scheme.'  R179 banked the
  minimization placement as an exact partition equality, so the gate is
  open.  RUN THE PRECONDITION TEST ANYWAY.

  C2.  MYHILL-NERODE GIVES MINIMALITY *RELATIVE TO A FIXED TEST SET*.
  R179's theorem is that the fold-class partition EQUALS the partition
  induced by the surviving even rows.  But WHICH rows survive is
  determined BY THE FOLD.  So 'the fold is the minimal quotient for the
  observables the fold leaves standing' is, on its own, CIRCULAR: it
  cannot select the fold from among competing blocking schemes, because
  each scheme supplies its own surviving-test set and is minimal for it.
  THE UNIVERSAL PROPERTY IS THE WRONG WITNESS FOR SCHEME-INDEPENDENCE.

  C3.  BUT THE CANONICITY IS TRUE ANYWAY, FOR A DIFFERENT AND STRONGER
  REASON: EQUIVARIANCE FORCES THE SCHEME UNIQUELY.  A blocking that
  commutes with the domain's translation action must merge x with x + c
  for a single fixed c; being 2-to-1 and involutive forces 2c = 0 mod n;
  and c != 0 then leaves exactly one solution, c = n/2.  COUNTED
  DIRECTLY:""")


def equivariant_pairings(n):
    """c such that x -> x+c is a fixed-point-free involution on Z/n."""
    out = []
    for c in range(1, n):
        if all((x + c + c) % n == x for x in range(n)):
            out.append(c)
    return out


for v in (3, 4, 5, 6):
    n = 2 ** v
    cs = equivariant_pairings(n)
    # all 2-to-1 partitions (perfect matchings) of an n-set, for contrast
    dfact = 1
    for k in range(1, n, 2):
        dfact *= k
    print(f"    n = 2^{v} = {n:3d}: translation-equivariant involutive "
          f"pairings c = {cs}  ({len(cs)} of them, = n/2)   |   "
          f"unrestricted 2-to-1 pairings = {dfact:,}")

print("""    EXACTLY ONE EQUIVARIANT SCHEME EXISTS AT EVERY LEVEL, AND IT IS
    c = n/2 -- THE FOLD.  Against an astronomically large set of
    unrestricted pairings.  SO THE SCHEME IS FORCED, AND WHAT FORCES IT
    IS THE UNIQUENESS OF THE ORDER-2 SUBGROUP OF A CYCLIC GROUP, NOT A
    UNIVERSAL PROPERTY OF THE QUOTIENT.

  C4.  THE CORRECTED CLAIM, WHICH IS STRONGER THAN THE BRIEF'S BECAUSE
  IT SURVIVES THE CIRCULARITY OBJECTION: THE CRYSTAL'S BLOCKING IS
  CANONICAL BECAUSE IT IS THE UNIQUE EQUIVARIANT 2-TO-1 COARSE-GRAINING,
  AND MYHILL-NERODE THEN SAYS THAT THIS FORCED SCHEME IS ALSO MINIMAL
  FOR THE TESTS IT LEAVES.  TWO INDEPENDENT FACTS, IN THAT ORDER --
  equivariance selects the scheme, minimality certifies it.  The brief
  collapsed them into one and credited the wrong one.  'Textbook
  real-space RG must choose a scheme' is right, and the reason the
  crystal need not choose is GROUP THEORY.""")

# ============================================================== SECTION D
head("D. THE TWO INFINITIES -- THE DISAGREEMENT BANKS, WITH ONE STATUS "
     "CORRECTION")

print("""  D1.  LIMIT ONE, p -> infinity AT FIXED n.  The brief calls
  self-averaging here 'PROVABLE-ADJACENT' via Lang-Weil, and its own
  hedge is the correct one and must be kept: Lang-Weil delivers
  #V(F_p) ~ c p^d with error p^{d-1/2} ONLY ONCE ABSOLUTE
  IRREDUCIBILITY AND DIMENSION ARE ESTABLISHED, and in this corpus they
  are REGISTERED TARGETS, not established results.  THE STATUS ROW IS
  OPEN:""")
for cid in ["THE.VALUATION.GAP.AND.THE.INCREMENT.LEMMA.ARE.REGISTERED."
            "TARGETS.AND.THE.PRIMES.ANALOGY.IS.CLOSED"]:
    st = led["claims"].get(cid, {}).get("status", "ABSENT")
    print(f"      [{st}] {cid[:66]}...")
print("""    SO LIMIT ONE IS A CONDITIONAL EXPECTATION WITH A NAMED MISSING
    INPUT, NOT A THEOREM.  It is banked as 'the geometry WOULD restore
    self-averaging IF the irreducibility inputs land', and the
    conditional must travel.

  D2.  LIMIT TWO, n -> infinity AT THE KNIFE-EDGE.  Here the banked
  frame says the opposite is the conjecture's content: R85 banks that
  harith IS condensation and that a concentration result would disprove
  it; R124's inversion makes it operational ('PROVING THE ROUTE WORKS
  WOULD DISPROVE HARITH').  SO 'ARITHMETIC SELF-AVERAGING AT THE
  KNIFE-EDGE' IS THE REFUTATION LANE, NOT A GOAL.

  D3.  THE SENTENCE THE ROUND EARNS, AND IT IS THE BRIEF'S BEST:
  THE TWO INFINITIES DISAGREE, AND HARITH LIVES IN THE GAP.  Holding n
  fixed and letting p run off hands the problem to geometry, where
  equidistribution is the expected behaviour; the knife-edge holds the
  system at the exact joint scaling where condensation (conjecturally)
  survives.  THE PRIZE PARAMETERS ARE A PATH TO INFINITY CHOSEN SO THAT
  THE LANG-WEIL REGIME NEVER TAKES OVER.  R186's retyping is required
  here and is applied: 'self-averaging' means STABILITY ACROSS PRIMES,
  and in limit one that is exactly what runs off to infinity, while in
  limit two the prime and n move together.

  D4.  THE TWO-INFINITY-FAMILIES FENCE, CHECKED AND KEPT SEPARATE.  The
  reversed-scope-stamp family (R174 chaos, R175 wild solutions, R178
  genus 1 -- 'TRUE AT v = INFINITY, ABSENT AT FINITE v') is a TOWER
  limit, v -> infinity at fixed ensemble; the two limits here are
  ENSEMBLE limits.  NO BRIDGE IS CLAIMED and the default separation
  stands.  A bridge would need a statement true in both a tower limit
  and an ensemble limit, and this round found none.""")

# ============================================================== SECTION E
head("E. WHAT THE MINIMIZATION GENUINELY ADDS -- TWO LENSES, ANTECEDENTS "
     "CITED")

print("""  E1.  RELEVANCE IS QUANTIZED.  'Relevant vs irrelevant operator'
  becomes the v_2 grading: an observable's survival depth under blocking
  is exactly its shell index, an INTEGER.  No continuous scaling
  dimension and no anomalous part -- the anomalous part is a LAYER DEBT
  (R175c), absent-with-reason rather than zero.  CHECKED: the shells are
  the 2-adic valuation levels and survival depth is read off directly.""")
for v in (4, 6):
    n = 2 ** v
    print(f"    n = 2^{v}: an observable at row r survives exactly "
          f"v_2(r) folds --", end=" ")
    depths = {}
    for r in range(1, n):
        k = 0
        rr = r
        while rr % 2 == 0:
            rr //= 2
            k += 1
        depths.setdefault(k, 0)
        depths[k] += 1
    print(f"depth profile {dict(sorted(depths.items()))} (integers only, "
          f"no fractional dimensions)")

print("""
  E2.  THE IRRELEVANT SET IS THE DISCARDED TEST SET.  R179 banked that
  the odd sector is exactly the discarded distinguishing-test set, and
  R177's block-degeneracy theorem banked that block pairs are
  identically zero there, so the odd sector sees ONLY sporadics.  IN RG
  LANGUAGE: THE SPORADIC SECTOR IS PURE IRRELEVANT-OPERATOR CONTENT,
  invisible to every coarse-grained description and dying at the first
  blocking step.  ANTECEDENTS CITED AS THE BRIEF REQUIRES -- this is the
  R112/R140 descent kill in RG costume and mints nothing.  COUNTING LAW:
  A LENS ON FAMILY B, ZERO BITS.

  AND ONE FENCE THE BRIEF DOES NOT CARRY: R186 FIRED P-ODD, so the
  odd-sector lens has no content beyond the tautology.  THAT MAKES THIS
  RG PHRASING A RESTATEMENT OF A RESTATEMENT, and it must not be
  presented as an insight into where sporadics live.  R177's
  block-degeneracy THEOREM is untouched and is what carries the
  content.""")

# ============================================================== SECTION F
head("F. THE CITE SWEEP")
cites = [
    ("R168c the flow/running split", "CONFLATION OF FLOW WITH RUNNING"),
    ("R168c refusal at the precondition",
     "refused at the precondition, not at the computation"),
    ("R116 earned vocabulary, not a result", "MUST NOT BE CITED AS A RESULT"),
    ("R167e a running coupling needs a coupling",
     "a running coupling needs a coupling and a scale to run in"),
    ("R85 second-moment route is circular",
     "SECOND.MOMENT.ROUTE.IS.CIRCULAR.MODE12.IS.ITS.FIXED.POINT"),
    ("R124 the FPRAS inversion",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH"),
    ("R174 absorbing / absent at finite v",
     "CHAOS.IS.THE.RENDERED.FACE.OF.ULTRAMETRIC.DESCENT.BUT.IT.IS.ABSENT"
     ".AT.FINITE.V"),
    ("R179 the fold IS the Myhill-Nerode quotient",
     "THE.FOLD.IS.EXACTLY.THE.MYHILL.NERODE.QUOTIENT.BY.THE.SURVIVING."
     "EVEN.ROWS.AND.THE.ODD.SECTOR.IS.THE.DISCARDED.TEST.SET"),
    ("R177 the odd sector sees only sporadics",
     "THE ODD SECTOR SEES ONLY SPORADICS"),
    ("R186 P-ODD has fired",
     "PREDICTION.P.ODD.HAS.FIRED.THE.LEVEL.ZERO.VALUATION.SPREADS.AT.P.17"
     ".SO.THE.ODD.SECTOR.LENS.IS.TAUTOLOGY.ONLY"),
    ("R186 the average is over primes, not disorder",
     "SELF.AVERAGING.IS.ALREADY.BANKED.AND.REFUTED.ON.ITS.USEFUL.CLAUSE"
     ".AND.THE.AVERAGE.IS.OVER.PRIMES.NOT.DISORDER"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- two disagreeing limits, a re-attributed\n"
     "canonicity and a refused renaming supply no constraint, bound or\n"
     "computation on harith.")
