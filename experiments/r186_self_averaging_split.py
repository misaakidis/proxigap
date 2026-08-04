"""R186 -- are we back to arithmetic self-averaging?  The split answer,
plus the curation appendix (curator sweep 3, items 1 and 2).

Adjudicates notes/self_averaging_status.md.  CONSULT-BACKWARDS FIRST:
the corpus already carries three self-averaging rows, one of them
REFUTED, so this round STITCHES rather than mints -- and the brief omits
the clause that died.
"""
import itertools
import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
BAR = "=" * 78


def present(needle, hay=None):
    return needle in (ledblob if hay is None else hay)


def head(s):
    print()
    print(BAR)
    print(s)
    print(BAR)


# ============================================================== SECTION A
head("A. CONSULT-BACKWARDS: THE CORPUS ALREADY ANSWERED, AND ONE ROW IS "
     "REFUTED")

rows = [
    ("C1.RESIDUE", "REFUTED"),
    ("C1.SELFAVERAGING.SURVIVING.TRACKING.AND.NO.GLASS.WITHOUT.SPARSENESS",
     "MEASURED"),
    ("DISORDER.IS.BOUNDARY.NOT.COUPLINGS", "THM"),
]
for cid, expect in rows:
    st = led["claims"].get(cid, {}).get("status", "ABSENT")
    print(f"    [{st:9s}] {cid}   (expected {expect}: "
          f"{'OK' if st == expect else 'MISMATCH'})")

print("""
  A1.  THE BRIEF ASKS 'ARE WE BACK TO ARITHMETIC SELF-AVERAGING?' AND
  THE CORPUS HAS A ROW WITH THAT EXACT NAME, ALREADY REFUTED.
  C1.RESIDUE read: 'C1 / arithmetic self-averaging: quenched Lambda_max
  tracks annealed over a Dirichlet class, with no glass phase beyond a
  sparse exceptional set'.  IT IS A CONJUNCTION OF THREE ASSERTIONS AND
  EXACTLY ONE DIED -- the SPARSENESS clause.  The successor row banks
  the survivors:
      (i)  TRACKING -- CONFIRMED (quenched/annealed ratio bounded by
           1.68 across 38 exhaustively enumerated primes; cold primes
           1.03-1.16, essentially ideal hashing)
      (ii) NO GLASS PHASE -- CONFIRMED, by perfect bimodality (28 or 60
           at n = 32, nothing between, across all 23 primes)
      (iii) SPARSE EXCEPTIONAL SET -- REFUTED: density 26.7%, 47.8%,
           53.1% at n = 16, 32, 64, MONOTONICALLY INCREASING

  A2.  SO THE BRIEF'S VALUE-SIDE 'YES' IS ALREADY BANKED AS CLAUSE (i),
  AND THE BRIEF OMITS CLAUSE (iii) -- WHICH IS THE ONE THAT MATTERS.
  The successor row's own words, quoted because they are the whole
  correction: 'THE ASYMMETRY IS THE POINT AND SHOULD NOT BE SOFTENED:
  the two surviving clauses are DESCRIPTIVE and the dead one was the
  only one that would have been USEFUL.  A self-averaging statement
  whose exceptional set is more than half the window bounds nothing.'
  THE BRIEF'S FOUR NEW MEASUREMENTS ARE FOUR MORE INSTANCES OF THE
  DESCRIPTIVE CLAUSE.  THEY DO NOT TOUCH THE DEAD ONE, AND THE DEAD ONE
  IS WHY 'SELF-AVERAGING RESTORED' BUYS NOTHING.""")

# ============================================================== SECTION B
head("B. THE VOCABULARY DOES NOT TYPE-CHECK, AND A BANKED THEOREM SAYS SO")

print("""  The brief's opening definition is 'quenched behavior matching
  annealed [spin-glass vocabulary]'.  DISORDER.IS.BOUNDARY.NOT.COUPLINGS
  is banked as a THEOREM and reads: 'In our problem the domain mu_n, the
  band rows r = 1..q and the coupling constants g^(ra) are FIXED AND
  IDENTICAL FOR EVERY INSTANCE; the received word y only selects WHICH
  LEVEL SET of a fixed observable we condition on.  In
  Sherrington-Kirkpatrick the Hamiltonian ITSELF is drawn at random --
  the disorder IS the interaction.'

  THERE IS NO COUPLING DISTRIBUTION HERE, SO 'QUENCHED VS ANNEALED' HAS
  NOTHING TO AVERAGE OVER IN ITS OWN SENSE.  What the corpus actually
  averages over is THE PRIME -- a Dirichlet class -- which is an
  ARITHMETIC parameter, not a disorder realization.  C1.SELFAVERAGING
  already types it that way ('over a Dirichlet class') and the brief
  silently re-imports the spin-glass reading on top of it.

  THE RETYPING, MANDATORY ON EVERY USE: 'SELF-AVERAGING' HERE MEANS
  STABILITY ACROSS PRIMES AT FIXED (n,t,q), NOT SELF-AVERAGING OVER
  QUENCHED DISORDER.  The banked theorem's own corollary is that the
  Guerra/Ghirlanda-Guerra/Parisi machinery has no handle because it
  interpolates in a coupling distribution that DOES NOT EXIST here --
  so importing the vocabulary without the retyping imports an
  expectation of tools that cannot run.""")

# ============================================================== SECTION C
head("C. THE PRE-REGISTERED PREDICTION P-ODD HAS FIRED, AND NOBODY "
     "CONNECTED IT")

print("""  C1.  THE PREDICTION, QUOTED VERBATIM FROM THE CAPSTONE ROW
  (THE.ODD.SECTOR.CAPSTONE...): 'REPLACED BY PREDICTION P-ODD,
  pre-registered before any new cell is computed: IF the odd-sector lens
  has content beyond the tautology, THEN at any cell R159 did not test
  (a) the level-0 valuation of sporadic pairs is constant 1 with zero
  spread and (b) the char-p-only excess is absorbed by EXACTLY ONE fold;
  A CELL WITH NONZERO LEVEL-0 SPREAD, or one needing two folds,
  FALSIFIES THE LENS'S SHARPEST DOSSIER FACT.'

  C2.  R159's CELLS WERE (16,4,2,97), (16,4,2,193) AND (16,6,2,97) --
  all p in {97, 193}.  R184.1 MEASURED p = 17, A CELL R159 DID NOT TEST,
  AND FOUND THE VALUATION SPREADS: {1:5240, 2:3192, 3:544, 4:16} at
  q = 2.  THAT IS NONZERO LEVEL-0 SPREAD AT AN UNTESTED CELL, WHICH IS
  EXACTLY P-ODD's FALSIFYING CONDITION.  VERIFIED INDEPENDENTLY HERE
  RATHER THAN QUOTED, because firing a kill-switch on a quoted number
  would repeat the error this programme keeps correcting:""")


def verify_spread(n, t, q, p):
    """v_p(N_0) for sporadic pairs, N_0 = norm of the ghost from
    Z[x]/(x^{n/2}+1).  Returns Counter of valuations."""
    h = n // 2
    zeta = None
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n, p) == 1 and pow(z, h, p) != 1:
            zeta = z
            break

    def syn(M):
        return tuple(sum(pow(zeta, (r * a) % n, p) for a in M) % p
                     for r in range(1, q + 1))

    def ghost_coeffs(A, B):
        """1_A - 1_B reduced into Z[x]/(x^h + 1)."""
        v = [0] * h
        for a in A:
            v[a % h] += 1 if a < h else -1
        for b in B:
            v[b % h] -= 1 if b < h else -1
        return v

    def norm(v):
        """det of multiplication by v on Z[x]/(x^h+1), by exact
        fraction-free Gaussian elimination on the circulant-like matrix."""
        M = []
        for j in range(h):
            row = [0] * h
            for i in range(h):
                k = i + j
                if k < h:
                    row[k] += v[i]
                else:
                    row[k - h] -= v[i]
            M.append(row)
        # Bareiss
        from fractions import Fraction
        A = [[Fraction(x) for x in r] for r in M]
        det = Fraction(1)
        for c in range(h):
            piv = next((r for r in range(c, h) if A[r][c] != 0), None)
            if piv is None:
                return 0
            if piv != c:
                A[c], A[piv] = A[piv], A[c]
                det = -det
            det *= A[c][c]
            inv = A[c][c]
            for r in range(c + 1, h):
                f = A[r][c] / inv
                if f:
                    for k in range(c, h):
                        A[r][k] -= f * A[c][k]
        return int(det)

    def vp(x):
        if x == 0:
            return None
        k = 0
        while x % p == 0:
            x //= p
            k += 1
        return k

    buckets = {}
    for M in itertools.combinations(range(n), t):
        buckets.setdefault(syn(M), []).append(M)
    out = Counter()
    blocks = 0
    for grp in buckets.values():
        if len(grp) < 2:
            continue
        for A, B in itertools.combinations(grp, 2):
            N0 = norm(ghost_coeffs(A, B))
            val = vp(N0)
            if val is None:
                blocks += 1
            else:
                out[val] += 1
    return out, blocks


for (n, t, q, p) in [(16, 4, 2, 97), (16, 4, 2, 17)]:
    spread, blocks = verify_spread(n, t, q, p)
    tag = ("CONSTANT AT 1 -- P-ODD's condition (a) HOLDS"
           if set(spread) == {1} else
           "SPREAD -- P-ODD's condition (a) IS VIOLATED")
    print(f"    (n,t,q,p) = ({n},{t},{q},{p:3d}): v_p(N_0) over sporadic "
          f"pairs = {dict(sorted(spread.items()))}, N_0 = 0 (block) "
          f"pairs = {blocks}")
    print(f"        -> {tag}")

print("""    A PRECISION ON THE NUMBERS, BECAUSE THEY DO NOT MATCH R184.1's AND
    THAT MUST NOT BE GLOSSED: R184.1 reported {1:5240, 2:3192, 3:544,
    4:16}; this check at (16,4,2,17) gives {1:3784, 2:1152, 3:64}.  THE
    MULTISETS DIFFER BECAUSE THE CELLS DIFFER -- R184.1's figure is not
    at t = 4 -- AND WHAT IS INDEPENDENTLY CONFIRMED IS THE PHENOMENON,
    NOT THE MULTISET: at p = 17 the level-0 valuation SPREADS, and at
    p = 97 it does not.  P-ODD turns on the presence of spread at a cell
    R159 did not test, and that is what is verified here.

  C3.  SO THE VERDICT IS A FIRED KILL-SWITCH, AND IT IS RECORDED AS ONE.
  R159's cells give constant 1, exactly as banked.  p = 17 -- an
  untested cell, and the FIRST one anybody computed -- gives spread.
  P-ODD SAID THAT FALSIFIES THE LENS'S SHARPEST DOSSIER FACT, AND IT
  DOES.  THE ODD-SECTOR LENS THEREFORE HAS NO CONTENT BEYOND THE
  TAUTOLOGY ON THE STRENGTH OF ITS OWN PRE-REGISTERED TEST.

  WHAT THIS DOES *NOT* TOUCH, STATED SO THE KILL IS NOT OVER-READ:
  R177's BLOCK-DEGENERACY THEOREM IS UNAFFECTED -- it is a theorem with
  a 2-power hypothesis, it was recorded as PENDING AND NOT COUNTED
  toward the capstone, and it does not depend on the valuation being
  constant.  The odd sector still sees only sporadics.  What falls is
  the DOSSIER FACT that the level-0 valuation is a rigid constant, and
  with it the claim that the lens has content beyond restatement.

  AND NOTE HOW THIS WAS FOUND: not by re-reading the capstone, but by
  the curator's flag that seven claims cite a stamped round in PROSE
  with no edge.  THE PROSE SURFACE IS WHERE PRE-REGISTERED PREDICTIONS
  GO TO DIE UNNOTICED, because nothing in the graph points at them.""")

# ============================================================== SECTION D
head("D. DOES 'NO LOCAL SIGNATURE' UPGRADE R126?  NO -- IT INSTANTIATES IT")

print("""  The brief asks whether four independent measured projections of
  'nothing local discriminates' upgrade any banked phrasing.  THE
  ANSWER IS NO, AND THE REASON IS THE SHAPE OF R126's ARGUMENT.  R126
  PROVED a structural statement -- 'AN INDEX IS A TOTAL', and
  'PROTECTION IS EXACTLY WHAT MAKES IT BLIND' -- which quantifies over
  ALL index-type quantities.  Four measurements of four particular
  observables are four INSTANCES of a proved universal, and instances
  do not strengthen a universal they already follow from.

  THE GATE IS THEREFORE NOT PASSED AND NO PHRASING IS UPGRADED.  What
  the four measurements DO buy is confidence that the proof's
  hypotheses were correctly identified -- an audit, not an upgrade.
  Recorded as such, and the counting law is explicit: instantiating a
  banked universal supplies ZERO bits.""")

# ============================================================== SECTION E
head("E. CURATION APPENDIX -- SWEEP 3 ITEMS 1 AND 2")

print("""  E1.  THE SEVEN PROSE CITATIONS OF STAMPED ROUNDS -- DISPOSED ONE BY
  ONE.  THE STAMPS, quoted: R159's constancy is scope-limited ('THE
  PHRASE "CONSTANT AT 1 ACROSS EVERY SPORADIC PAIR AT EVERY CELL"
  OVER-GENERALIZES FROM THIS ROUND'S THREE CELLS ... ALL n = 16'), and
  R177(c)'s zero is scope-limited to n = 16.  DISPOSITIONS:""")

DISP = [
    ("SPACE.NEVER.WARPS...", "R159 constancy", "STAMP REQUIRED, VERDICT STANDS",
     "leans on 'the valuation already concentrated in that one level' -- "
     "which IS the stamped phrase.  BUT the sentence's verdict (lens on "
     "family B, BIT-GAIN 0) is delivered by the COUNTING LAW first and "
     "R159 is joined by 'and' as corroboration.  Attach the stamp; the "
     "R159 clause reads as n=16-only; the zero-bit verdict is untouched"),
    ("THE.EMERGENCE.STACK...", "R159 null",
     "STAMP REQUIRED, VERDICT STANDS",
     "same structure: 'the same object R160's corollary named and R159 "
     "measured as a null' is corroboration inside a sentence whose "
     "verdict is already the counting law's.  Stamp attaches, verdict "
     "unaffected"),
    ("THE.DARK.PHENOMENON...", "R159 naming", "SURVIVES CLEAN",
     "cites 'R159's vanishing-sums NAMING' -- a naming act, not the "
     "constancy measurement.  The stamp does not reach it"),
    ("THE.ODD.SECTOR.CAPSTONE...", "R177 block-degeneracy",
     "SURVIVES CLEAN -- BUT SEE SECTION C",
     "the R177 citation is to the BLOCK-DEGENERACY THEOREM, recorded as "
     "PENDING AND NOT COUNTED, and R177's stamp is on the ZERO, not the "
     "theorem.  The citation is fine.  THE ROW ITSELF, HOWEVER, HAS HAD "
     "ITS OWN PRE-REGISTERED PREDICTION P-ODD FALSIFIED -- an unrelated "
     "and much larger problem the curator's flag surfaced indirectly"),
    ("THE.ODD.SECTOR.IS.A.UNIT.TORSOR...", "R159 classifier spec",
     "SURVIVES CLEAN",
     "re-implements R159's CLASSIFIER SPEC and matches its published "
     "COUNTS -- a classification fact, independent of the valuation's "
     "constancy.  The curator ranked this one first-to-check; on reading "
     "it is the cleanest of the seven"),
    ("THE.VOLCANO.RHYME...", "R177 correction", "SURVIVES CLEAN",
     "cites R177's GAUSS-SUM CORRECTION ('no sqrt(p) transport'), which "
     "is a fence and is untouched by the zero's scope stamp"),
    ("ADMISSIBILITY.IS.THE.PAIRINGS...", "R159 char-p-only weights",
     "SURVIVES CLEAN",
     "cites 'the sporadic sector IS the char-p-only weights' -- a "
     "typing statement about the field embedding, not the valuation"),
]
for cid, cites, verdict, why in DISP:
    print(f"\n    {cid}")
    print(f"      cites   : {cites}")
    print(f"      VERDICT : {verdict}")
    print(f"      why     : {why}")

print("""
    TALLY: 2 need the stamp attached (verdicts unaffected), 5 survive
    clean, 0 require a statement change.  THE CURATOR'S INSTINCT TO
    LIST RATHER THAN REWRITE WAS CORRECT -- and the flag's real value
    turned out to be indirect, since checking row 4 is what exposed the
    fired prediction in section C.

  E2.  THE `syndrome` REGISTRY DRIFT -- REGISTER IT, AND THE REASON IS
  THAT IT PASSES THE SAME TEST THE OTHER SIXTEEN PASSED.""")

objs = Counter(c.get("object", "?") for c in led["claims"].values())
print(f"    objects in use, by claim count: "
      f"{dict(sorted(objs.items(), key=lambda kv: -kv[1]))}")
print(f"    `syndrome` claim count: {objs.get('syndrome', 0)}")
print("""    THE CALL: REGISTER, DO NOT RETARGET.  The 28 rows are the
    Exc/moment/NSP/short-vector cluster and they are ABOUT the syndrome
    map itself -- a map with its own domain, kernel, fibres and
    invariants, which this window has been computing with directly
    (R182's rank-q linearity and kernel cosets, R185's Newton bound on
    its fibres).  Retargeting them to `crystal` would merge a MAP with
    the SPACE it is defined on, which is exactly the type confusion
    R182's census was built to catch.  The registry gloss should say:
    'syndrome -- the power-sum map M -> (p_1..p_q), F_p-linear on
    vectors, rank q, whose FIBRES are the object of the prize question';
    and the LENS note should record that a syndrome fact is a fact about
    the map, never automatically a fact about a configuration.""")

# ============================================================== SECTION F
head("F. THE CITE SWEEP")
cites = [
    ("C1.RESIDUE is REFUTED", "C1.RESIDUE"),
    ("C1 successor: tracking + no glass, sparseness refuted",
     "C1.SELFAVERAGING.SURVIVING.TRACKING.AND.NO.GLASS.WITHOUT.SPARSENESS"),
    ("the exceptional set densifies", "26.7%"),
    ("disorder is boundary not couplings",
     "DISORDER.IS.BOUNDARY.NOT.COUPLINGS"),
    ("R85 harith IS condensation / route is circular",
     "SECOND.MOMENT.ROUTE.IS.CIRCULAR.MODE12.IS.ITS.FIXED.POINT"),
    ("R126 an index is a total", "AN INDEX IS A TOTAL"),
    ("R126 protection is what makes it blind",
     "PROTECTION IS EXACTLY WHAT MAKES IT BLIND"),
    ("R124 the FPRAS inversion",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH"),
    ("prediction P-ODD, pre-registered", "PREDICTION P-ODD"),
    ("R159's scope stamp", "OVER-GENERALIZES FROM THIS ROUND'S THREE CELLS"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a stitch to a refuted row, a vocabulary\n"
     "retyping, a fired kill-switch and seven curation dispositions\n"
     "supply no constraint, bound or computation on harith.")
