"""R198 -- Pauli exclusion, entanglement, and harith stated as a
conjecture with candidate names.

Adjudicates notes/pauli_entanglement_naming_harith.md.  CONSULT-
BACKWARDS reverses item (a): the brief's centrepiece sentence is the
one a banked row already identified as a CONFLATION.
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
head("A. THE EXCLUSION ITEM IS REVERSED -- THE BRIEF'S SENTENCE IS THE "
     "BANKED CONFLATION")

print("""  A1.  THE BRIEF'S ITEM (a): configurations exclude because they are
  SETS -- exclusion as a KINEMATIC, DEFINITIONAL type fact, with
  Fermi-Dirac occupation as the theorem half.

  A2.  BUT THAT SENTENCE IS ALREADY BANKED AS AN ERROR.
  PARTICLE.DICTIONARY.NO.FERMIONS.MASS.INVERSE.RAMIFICATION reads,
  verbatim: '"Pauli exclusion is the definition of the configuration
  space" CONFLATES HARD-CORE EXCLUSION (occupation numbers in {0,1}, a
  counting constraint) WITH FERMI STATISTICS (an exchange SIGN on the
  state vector).'  AND IT GIVES THREE INDEPENDENT REASONS THE OBJECT
  HAS NO FERMIONIC SECTOR:
    (i)   every configuration's state is 1_M/sqrt(|M|), entries in
          {0, |M|^{-1/2}}, NON-NEGATIVE -- and a non-negative vector
          CANNOT BE ANTISYMMETRIC;
    (ii)  the odd component of the governing exponential sum is
          IDENTICALLY ZERO, since -1 lies in mu_n, so no antisymmetric
          lift exists analytically either;
    (iii) composites are EXACT BOSONS, (-1)^D = +1, banked.
  AND THE VERDICT SENTENCE: 'The model is hard-core BOSONIC
  throughout.'""")

for label, needle in [
    ("the conflation is banked verbatim",
     "conflates HARD-CORE exclusion"),
    ("the model is hard-core BOSONIC throughout",
     "The model is hard-core BOSONIC throughout"),
    ("the fold's Z/2 is a PARITY grading of functions, not exchange",
     "not an exchange grading of particles"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

print("""
  A3.  SO THE ITEM IS REVERSED, NOT REFINED.  WHAT IS PRESENT IS
  HARD-CORE EXCLUSION -- a COUNTING constraint that follows from
  set-ness -- AND IT IS NOT PAULI EXCLUSION, WHICH IS AN EXCHANGE SIGN
  ON A STATE VECTOR.  The two coincide NUMERICALLY (occupation numbers
  in {0,1}) and differ STRUCTURALLY, and the numerical coincidence is
  exactly what makes the conflation tempting.  "FD occupation is the
  theorem half" IS THE SAME CONFLATION IN ITS SECOND COSTUME: {0,1}
  occupancy is the hard-core statement, not a Fermi-statistics
  statement.

  A4.  AND THE PHENOMENA-OVER-MECHANISMS VERDICT IS THEREFORE
  ABSENT-WITH-REASON RATHER THAN CRYSTAL-NATIVE.  The PHENOMENON
  "no two occupants of one site" is present and is definitional; THE
  PHENOMENON "fermionic statistics" IS ABSENT, at three independent
  levels, and its absence is a theorem rather than a gap.  The standard
  CAUSE (spin-statistics from Lorentz invariance plus microcausality)
  is also absent -- R62 banks no boosts -- so cause and effect are
  BOTH absent and the decoupling the brief wanted to observe does not
  arise: there is no orphaned phenomenon to relocate.""")

# ============================================================== SECTION B
head("B. THE BELL DISSOLUTION -- BANKED HERE, ON R119's DIAGONALITY")

print("""  B1.  THE ARGUMENT IN THREE STEPS, EACH ELEMENTARY.
    (1) THE CRYSTAL'S OBSERVABLES ARE DIAGONAL IN THE CONFIGURATION
        BASIS.  The energy Q and the band syndromes p_r are FUNCTIONS
        OF THE CONFIGURATION -- each assigns a number to each M -- so
        as operators on the configuration space they are diagonal.
    (2) DIAGONAL OPERATORS COMMUTE.  Verified directly below.
    (3) A COMMUTATIVE ALGEBRA OF OBSERVABLES ADMITS A JOINT
        DISTRIBUTION FOR ALL OF THEM SIMULTANEOUSLY -- one may simply
        take the distribution of the tuple of their values -- AND ANY
        FAMILY OF RANDOM VARIABLES WITH A JOINT DISTRIBUTION SATISFIES
        EVERY BELL INEQUALITY.  [The Fine-theorem shape; OK, UNSCANNED
        as an attribution, but the direction used here is the EASY one
        and is elementary: a joint distribution IS a local hidden-
        variable model.]""")


def check_commuting(n, t, q, p):
    """The syndromes as diagonal operators on the configuration space."""
    zeta = None
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n, p) == 1 and pow(z, n // 2, p) != 1:
            zeta = z
            break
    cfgs = list(itertools.combinations(range(n), t))
    diags = []
    for r in range(1, q + 1):
        diags.append([sum(pow(zeta, (r * a) % n, p) for a in M) % p
                      for M in cfgs])
    worst = 0
    for i in range(len(diags)):
        for j in range(len(diags)):
            for k in range(len(cfgs)):
                lhs = (diags[i][k] * diags[j][k]) % p
                rhs = (diags[j][k] * diags[i][k]) % p
                worst = max(worst, (lhs - rhs) % p)
    return len(cfgs), worst


for (n, t, q, p) in [(8, 4, 3, 17), (12, 4, 3, 13), (16, 4, 4, 97)]:
    ncfg, worst = check_commuting(n, t, q, p)
    print(f"    (n,t,q,p) = ({n:2d},{t},{q},{p:3d}): {ncfg:5d} "
          f"configurations, max |[O_i, O_j]| over all pairs and all "
          f"basis states = {worst}")
print("""    ZERO AT EVERY CELL.  THE OBSERVABLE ALGEBRA IS COMMUTATIVE.

  B2.  SO BELL VIOLATION IS ABSENT-WITH-REASON, AND THE REASON IS
  STRUCTURAL RATHER THAN UNMEASURED: THE CRYSTAL IS LOCAL-REALIST BY
  CONSTRUCTION, AND "ENTANGLEMENT" IN THE BELL SENSE HAS NO REFERENT
  HERE.  Not "no violation has been found" but "no violation is
  possible", which is a different and stronger statement.

  B3.  AND THE SPLIT THE BRIEF ASKS FOR IS REAL: CONSTRAINT
  CORRELATIONS ARE PRESENT AND ARE CLASSICAL.  Fixing the weight t
  correlates the occupancies -- knowing t-1 positions constrains the
  last -- exactly as a canonical ensemble's occupation numbers are
  correlated.  THAT IS A CLASSICAL CORRELATION WITH A JOINT
  DISTRIBUTION, and calling it entanglement would be the same
  conflation section A caught: a numerical correlation is not a
  nonclassical one.

  B4.  ER=EPR IS NOT RE-ADJUDICATED HERE.  R63's stipulation price and
  the merged cones/quantum round govern; this row cross-references and
  adds nothing.""")

# ============================================================== SECTION C
head("C. THE FIVE-REGISTER STATEMENT -- PREAMBLE INSIDE THE ROW")

print("""  THE PREAMBLE IS PART OF THE STATEMENT AND NOT AN APPENDIX TO IT:
  WHAT FOLLOWS IS ONE STATEMENT IN FIVE COSTUMES, NOT FIVE RESULTS.
  The registers are PRESENTATION, THEIR MULTIPLICITY IS NOT EVIDENCE,
  AND THE WHOLE ITEM IS WORTH ZERO BITS.  With that said first:
    ARITHMETIC        -- empty sub-d excess at the tuned cell; the
                         Lam-Leung / 1996 weight-set pedigree attaches
                         here and ONLY here
    ALGEBRAIC         -- dyadic mod-p PTE rigidity; and by R188's
                         partition-equality theorem this is EXACTLY the
                         arithmetic register, not a second one
    GEOMETRIC/CODING  -- proximity gap / vacuum uniqueness / fibre
                         transitivity, the deployed codename forms
    LOCAL-GLOBAL      -- split-place rigidity; R192's second classical
                         address
    STAT-MECHANICAL   -- I(0) > 0, condensation, with R124's FPRAS
                         inversion marking THIS face's negation as the
                         operational one

  AND THE UNIVERSALITY VERDICT IS TWO PROPERTIES AND ONE REFUSAL:
  MANY-FACED (five classical registers) AND WALL-PROTECTED (three
  method-class no-shortcut theorems), BUT *NOT LOGICALLY STRONGER*.
  R109's separator governs and is quoted as the fence: the number of a
  statement's costumes says nothing about its logical strength, and all
  five are ONE STATEMENT.  A round that argued from five faces to
  difficulty would be double-counting a single fact five times.""")

# ============================================================== SECTION D
head("D. THE NAMES -- RECOMMENDED WITH RATIONALE, THE USER DECIDES")

for name, why in [
    ("Dyadic Rigidity",
     "descriptive of the 2-power domain and the rigidity shape; no "
     "person, no programme; findable"),
    ("Knife-Edge Vacuum",
     "names the tuned-parameter condition and the vacuum-uniqueness "
     "content; evocative but less searchable"),
    ("mod-p PTE Rigidity",
     "maximally findable -- PTE is a standing literature term and the "
     "mod-p qualifier is exactly the char-p-only content; the most "
     "honest about pedigree"),
    ("Split-Place Rigidity",
     "names R192's second classical address; correct but presumes the "
     "local-global vocabulary"),
]:
    print(f"    {name:22s} -- {why}")
print("""    RECOMMENDATION, AS A RECOMMENDATION ONLY: "mod-p PTE RIGIDITY"
    for the literature-facing name, because it is the one a stranger
    could search and find the 1996 pedigree from; "DYADIC RIGIDITY" if
    a shorter working name is wanted.  harith STAYS THE WORKING
    CODENAME regardless.  NAMING DISCIPLINE OBSERVED: descriptive, no
    person or programme names, findable pedigree.""")

# ============================================================== SECTION E
head("E. THE CITE SWEEP")
cites = [
    ("the banked conflation (hard-core vs Fermi)",
     "conflates HARD-CORE exclusion"),
    ("the model is hard-core BOSONIC throughout",
     "The model is hard-core BOSONIC throughout"),
    ("R62 no boosts is a theorem",
     "NO.BOOSTS.IS.A.THEOREM.AND.SL2.IS.A.SPIN.GROUP.ACTING.ELSEWHERE"),
    ("R63 the wormhole renaming is a stipulation",
     "WORMHOLE.RENAMING.EXACT.AND.CAUSALITY.IS.FOLD.COVARIANCE"),
    ("R124 the FPRAS inversion",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH"),
    ("R188 the Newton exchange is a partition equality",
     "THE.NEWTON.EXCHANGE.IS.A.PARTITION.EQUALITY.VALID.AT.EVERY"
     ".ADMISSIBLE.CELL.SO.A.SIDE.SWITCH.CANNOT.BE.A.ROUTE"),
    ("R192 the second classical address",
     "THE.RING.LOSES.UFD.AT.V.SIX.AND.THE.H.MINUS.RHYME.IS.REFUSED"
     ".BECAUSE.CONJUGATION.PRESERVES.ROW.PARITY"),
    ("R197 many-faced is not logically stronger",
     "SPINORIAL.IS.A.CORPUS.COINAGE.THE.MOD.EIGHT.TRIANGLE.IS.ONE"
     ".THEOREM.TWICE.AND.THE.WALL.IS.COMPUTATIONAL"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a reversed item, a structural absence and one\n"
     "statement in five costumes supply no constraint, bound or\n"
     "computation on harith.  Five faces are one fact.")
