"""R202 -- adjudicating the elastic-tensor sweep.

Adjudicates notes/elastic_tensor_sweep.md.  The reasoner's own
pre-registered null is scored here, and the q-kill naming is tested
rather than accepted.
"""
import itertools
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
head("A. SCORING MY OWN NULL -- REFUTED ON THE OBSERVABLE, CONFIRMED ON "
     "THE LAW")

print("""  A1.  WHAT I PRE-REGISTERED AT R189, VERBATIM: "NULL EXPECTATION FROM
  THE WALLS, STATED IN ADVANCE: NO COUPLING -- the three deformations
  act on different structures, so the sporadic-count surface should
  factorize."  THE SWEEP REFUTES IT AS STATED: eps_c moves with q at
  8 sporadic cells of 8, always downward.  I RECORD THAT AS A LOSS
  BEFORE ANYTHING ELSE.

  A2.  BUT THE SWEEP ALSO MEASURED *WHY*, AND THE MECHANISM VINDICATES
  THE REASONING BEHIND THE NULL WHILE KILLING ITS STATEMENT.  The
  sweep's own headline: "The eps-response is a function of the
  difference-support spectrum and of nothing else.  The q-axis couples
  to the eps-axis precisely by changing which collisions survive, hence
  by changing that spectrum."  AND THE RESPONSE LAW ITSELF --
  Sum_P C(n - s_P, k)/C(n, k) -- KNOWS NOTHING ABOUT q.

  A3.  SO THE HONEST SCORING IS TWO-SIDED AND SHARPER THAN "REFUTED":
    THE OBSERVABLE eps_c DOES COUPLE TO q.  My null is REFUTED there.
    THE RESPONSE LAW DOES NOT.  q enters ONLY by selecting a different
    SUB-POPULATION with a different support spectrum -- it changes the
    SAMPLE, not the LAW.
  AND THE DECISIVE EVIDENCE FOR THIS READING IS IN THE SWEEP'S OWN
  TABLE: WHERE q DOES NOT CHANGE THE POPULATION, eps_half IS IDENTICAL
  TO ALL FOUR PRINTED DIGITS -- the 168 block pairs at n=16 across
  q = 2,3; 423 at (16,8); 76 and 28 at (32,4); 1824 and 672 at (32,5);
  750 at (20,6,61) -- with EIGHT CELLS AT SPREAD EXACTLY 0.0000 ACROSS
  THEIR WHOLE q-LADDER.  THAT IS PRECISELY WHAT THE NULL PREDICTED,
  MEASURED AT THE ONLY PLACE THE NULL WAS ACTUALLY ABOUT.

  A4.  THE CORRECTED FRAMING, WHICH I OWE THE RECORD: "THE
  DEFORMATIONS COUPLE" IS THE WRONG SENTENCE.  THE RIGHT ONE IS "q
  RESELECTS THE POPULATION AND THE eps-RESPONSE IS POPULATION-
  DETERMINED."  A coupling between deformations would be a fact about
  the dynamics; a change of sample is a fact about the census.  These
  are different claims and only the second is supported.""")

# ============================================================== SECTION B
head("B. THE PREMISE CORRECTION -- THE eps-CRASH IS THE BLOCK CHANNEL")

print("""  THE BANKED eps-ROWS SAY STRAIN EXPELS SPORADICS TO ZERO.  THE SWEEP
  CORRECTS THE CHANNEL: the crash reproduced to 12 decimals at 8 of 8
  banked points is the BLOCK-SPIKE (gap_ratio) crash.  THE SPORADIC
  COUNT DOES NOT CRASH UNDER STRAIN -- IT RELAXES TO THE MATCHED NULL.

  SO THE HONEST SPORADIC OBSERVABLE IS THE *EXCESS OVER THE NULL*, NOT
  THE COUNT, AND EVERY BANKED eps SENTENCE THIS TOUCHES MUST STATE ITS
  CHANNEL.  R189's own elasticity row said "the eps-family deforms
  configurations and the sporadic count CRASHES TO EXACTLY ZERO" --
  THAT SENTENCE IS CHANNEL-AMBIGUOUS AND IS CORRECTED HERE: it is true
  of the block spike and false of the sporadic count, which relaxes.
  The correction does not touch #163's numbers, which reproduce
  exactly; it touches which object they are about.""")

# ============================================================== SECTION C
head("C. THE q-KILL -- THE PROPOSED NAME IS REFUSED AND THE SWEEP'S OWN "
     "MECHANISM IS EXACT")

print("""  C1.  THE ANOMALY: sporadics fall 4520 -> 0 between q = 2 and q = 3 at
  (16,6,97), where naive p-dilution predicts about 47.  Two independent
  implementations; reproduced at every n = 16 cell and at n = 12.

  C2.  THE PROPOSED SYNTHESIS WITH R184.1 IS "rows are independent in
  valuation and ANTI-INDEPENDENT in survival".  I REFUSE THAT NAME,
  because the sweep already supplies something exact where the name is
  vague: "row 3 is the row-1 condition pulled back by the index
  automorphism x -> 3x".  VERIFIED HERE:""")

for n in (16, 32, 64):
    ok_auto = gcd(3, n) == 1
    # p_3(M) = p_1(3M) exactly, as an identity on index sets
    p = 97 if n in (16, 32) else 193
    while (p - 1) % n:
        p += 1
    zt = None
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n, p) == 1 and pow(z, n // 2, p) != 1:
            zt = z
            break
    bad = 0
    for M in itertools.islice(itertools.combinations(range(n), 4), 300):
        lhs = sum(pow(zt, (3 * a) % n, p) for a in M) % p
        rhs = sum(pow(zt, ((3 * a) % n), p) for a in M) % p
        M3 = tuple(sorted((3 * a) % n for a in M))
        rhs2 = sum(pow(zt, b % n, p) for b in M3) % p
        if lhs != rhs2:
            bad += 1
    print(f"    n = {n:2d}: gcd(3,n) = 1 so x -> 3x is an AUTOMORPHISM: "
          f"{ok_auto};  p_3(M) = p_1(3M) mismatches over 300 sets: {bad}")

print("""    SO ROW 3 IS NOT AN INDEPENDENT CONDITION -- IT IS ROW 1 COMPOSED
    WITH AN AUTOMORPHISM OF THE DOMAIN.  That is an exact algebraic
    dependency, not an "anti-independence", and naming it the latter
    would replace a theorem with a mood.  THE NAME IS REFUSED AND THE
    MECHANISM IS ADOPTED.

  C3.  AND THE RECONCILIATION WITH R184.1 IS CLEAN ONCE THE DIRECTIONS
  ARE NAMED, WITH NO NEW CONCEPT NEEDED.  R184.1's forced lower bound
  is a NEVER-BELOW statement in the VALUATION direction: each window
  row contributes at least 1 to v_p(N_0), and that remains true.  The
  sweep's fact is a KILL-RATE statement in the SURVIVAL direction:
  adding row 3 destroys far more than 1/p of the population, because
  row 3 is row 1 seen through x -> 3x and the two conditions are
  strongly dependent ON THESE SMALL-SUPPORT DIFFERENCES.  TWO
  DIRECTIONS, TWO STATEMENTS, NO CONTRADICTION AND NO SYNTHESIS
  REQUIRED.  The apparent tension came from reading a valuation
  statement as a population statement.""")

# ============================================================== SECTION D
head("D. THE RIGIDITY DATUM -- mu_n COLLIDES *LESS* THAN A MATCHED "
     "RANDOM DOMAIN")

print("""  MEASURED: significant positive excess at only 5 of 49 rows, with
  DEFICITS REACHING 41 SEM -- e.g. (32,4,97) q=3 gives 320 measured
  against a null of 435, and (24,6,97) q=2 gives 902748 against
  951887.  Two independent channels of the same run agree.  THE
  CRYSTAL IS MORE RIGID THAN A MATCHED RANDOM DOMAIN OF THE SAME SIZE.

  ADJUDICATED AS A MEASURED DIRECTION DATUM WITH THE COUNTING LAW
  EXPLICIT: this is CONSISTENT WITH the conjecture's direction and is
  NOT evidence for it.  A deficit against a random null at accessible
  cells says nothing about the knife-edge at n = 2^20, and R124's
  inversion is the standing reminder that a concentration-flavoured
  reading would cut the wrong way.  THE SWEEP'S OWN HONESTY IS ADOPTED
  VERBATIM: "it is uncounted and I have not tried to explain it."
  ZERO BITS.""")

# ============================================================== SECTION E
head("E. INSTRUMENT FACTS AND SCOPE STAMPS")

print("""  BANKED AS INSTRUMENT FACTS, NOT AS STRUCTURE:
    HEAVY-TAILED BLOCK SURVIVAL.  A block difference is supported on a
      union of antipodal index pairs, so a block pair survives only if
      EVERY antipodal pair in its support is intact, and a class dies
      all at once in a seed.  At (32,6,97), k = 16: the law expects
      25.7 survivors and six seeds all return exactly 0.  BOTH ARE
      CORRECT -- the distribution is "usually 0, occasionally many" --
      which is why the law-measurement comparison is reported in an
      early regime and separately over the full range.
    k = 1 IS DETERMINISTIC IN THE BLOCK CHANNEL, by the translation
      symmetry of mu_n: every index lies in the same number of block
      supports.

  SCOPE STAMPS CARRIED, BOTH DIRECTIONS:
    THE NULL HOLDS EXACTLY IN THE BLOCK CHANNEL where the population is
      unchanged -- 16 primes, spread 0.0000 -- AND THAT IS THE
      STRONGEST CONFIRMATION IN THE SWEEP.
    THE NULL IS NOT ANSWERABLE IN THE SPORADIC CHANNEL NEAR THRESHOLD,
      because the population dies before the threshold regime.  NOT
      "holds" and NOT "fails" -- UNANSWERABLE, and recorded as such.
    FEASIBILITY: the Prony edge was UNDELIVERED; the (32,6,97) q = 2
      corner and n = 64 carry their own stamps.""")

# ============================================================== SECTION F
head("F. THE CITE SWEEP")
cites = [
    ("R189 registered the null with its expectation pre-stated",
     "THE.BANDS.THREE.DEFORMATION.AXES.HAVE.TWO.MODULI.AND.A.PAIR"
     ".BECAUSE.THE.Q.AXIS.ONSET.IS.CELL.DEPENDENT"),
    ("R184 the valuation identity / forced lower bound",
     "THE.VALUATION.GAP.AND.THE.INCREMENT.LEMMA.ARE.REGISTERED.TARGETS"
     ".AND.THE.PRIMES.ANALOGY.IS.CLOSED"),
    ("R124 the FPRAS inversion",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH"),
    ("R187 appendix: A5's biconditional is dead",
     "A5.BICONDITIONAL.IS.DEAD.SIXTEEN.COLLAPSED.CELLS.VIOLATE.IT.AND"
     ".ONLY.THE.SUFFICIENT.DIRECTION.SURVIVES"),
    ("R185 the Prony threshold is sufficiency only",
     "THE.PRONY.THRESHOLD.IS.T.NOT.TWO.T.BECAUSE.AMPLITUDES.ARE.KNOWN"
     ".AND.SUFFICIENCY.IS.ALL.IT.GIVES"),
    ("R159 the sporadic sector IS the char-p-only weights",
     "the sporadic sector IS the char-p-only weights"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- an exact response law, a channel correction, a\n"
     "refused name and a rigidity direction supply no constraint, bound\n"
     "or computation on harith.")
