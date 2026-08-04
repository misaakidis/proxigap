"""R189 -- Riemann-Roch on the crystal, and the band's elasticity.

Adjudicates notes/riemann_roch_band_elasticity.md.  Two identifications
are REFUSED on statement mismatch, the q-axis modulus is CORRECTED to
R185's sufficiency form, and the genus grading is granted as a common
index rather than a shared mechanism.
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
head("A. RIEMANN-ROCH ON THE CRYSTAL -- THE UPGRADE IS REAL AND IS ONE FACT")

print("""  A1.  THE SETUP, AND IT IS STANDARD [OK, unscanned].  RS(n,k) is the
  evaluation code of L(D) with D = (k-1)*infinity, evaluated at the n
  points of mu_n on P^1.  P^1 HAS GENUS 0, so Riemann-Roch reads
  l(D) - l(K-D) = deg D + 1 - g = deg D + 1, and for deg D >= 0 the
  special term l(K-D) vanishes (deg K = -2 < 0), giving l(D) = k
  EXACTLY -- no correction, no special divisors in the relevant range.

  A2.  VERIFIED RATHER THAN QUOTED: the evaluation map L(D) -> F_p^n is
  injective for k <= n, so dim RS = k, and the minimum distance is
  n - k + 1 because a nonzero polynomial of degree < k has at most
  k - 1 roots.  COMPUTED EXHAUSTIVELY at small cells:""")


def rs_dim_and_distance(n, k, p, zeta):
    pts = [pow(zeta, a, p) for a in range(n)]
    seen = {}
    mind = n + 1
    for coeffs in itertools.product(range(p), repeat=k):
        w = 0
        vec = []
        for x in pts:
            v = 0
            for c in reversed(coeffs):
                v = (v * x + c) % p
            vec.append(v)
            if v:
                w += 1
        seen[tuple(vec)] = 1
        if any(coeffs) and w < mind:
            mind = w
    return len(seen), mind


def prim(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n, p) == 1 and pow(z, n // 2, p) != 1:
            return z
    raise RuntimeError


for (n, k, p) in [(4, 2, 5), (6, 2, 7), (4, 3, 13), (8, 2, 17)]:
    z = prim(n, p)
    size, d = rs_dim_and_distance(n, k, p, z)
    print(f"    RS(n={n},k={k},p={p:2d}): |C| = {size:6d} (= p^k = {p**k:6d}"
          f", so dim = k: {size == p ** k}) | d = {d} | "
          f"n-k+1 = {n - k + 1} | MDS: {d == n - k + 1}")

print("""    SO RR's EXACT DIMENSION COUNT AND THE SINGLETON EQUALITY ARE BOTH
    CONFIRMED.  ON A GENERAL AG CODE THE BOUND IS d >= n - k + 1 - g, SO
    THE GENUS IS PRECISELY THE DEFICIT FROM MAXIMAL DISTANCE
    SEPARABILITY: THE CRYSTAL IS MDS BECAUSE ITS CURVE HAS NO LOOP.

  A3.  AND THE BRIEF'S 'ONE STITCH FAMILY, NOT THREE MINTS' DISCIPLINE
  IS CORRECT AND IS ADOPTED.  Three banked-or-new consequences all
  follow from g = 0 alone: TIME CANNOT CLOSE (R178's periodization
  kill -- cycle rank 0), DIMENSION COUNTS ARE EXACT (RR with no
  correction term), and DISTANCE IS OPTIMAL (MDS, zero Singleton
  deficit).  ONE FACT, THREE FACES.  Banking them as three results
  would be the restatement-family error R176 catalogued.""")

# ============================================================== SECTION B
head("B. THE DUALITY STITCH -- REFUSED ON STATEMENT MISMATCH")

print("""  THE PROPOSAL: evaluation/residue duality is Serre duality on the
  curve, and that is 'the algebraic-geometry home' of the corpus's
  self-duality apparatus (R125's crystal xi).  THE BRIEF ITSELF
  REQUIRES AN EXACT STATEMENT MATCH BEFORE IDENTIFYING, AND THE MATCH
  FAILS:
    - SERRE DUALITY IS UNCONDITIONAL on the curve: for every divisor D,
      the dual of the evaluation code is the residue code, with no
      parity condition and no dependence on the ambient tower.
    - R125's SELF-DUALITY IS SCOPED AND COMPOSITE.  The banked row is
      'CRYSTAL.XI.IS.A.COMPOSITION.SELF.DUAL.SHELL.ONLY.AT.EVEN.V' --
      the crystal xi is a COMPOSITION, and the self-dual shell exists
      ONLY AT EVEN v.  A statement that holds only at even v cannot be
      an instance of one that holds unconditionally.
  SO THE IDENTIFICATION IS REFUSED AND THE CANDIDATE IS KEPT AS A
  CANDIDATE -- the honest form is 'the crystal's code has a Serre-dual
  in the AG sense, AND SEPARATELY R125's xi is self-dual at even v, and
  no derivation connects them'.  Refusing here costs nothing and
  prevents a scope condition from being laundered away by a rename.""")

for label, needle in [
    ("R125 self-dual shell ONLY at even v",
     "CRYSTAL.XI.IS.A.COMPOSITION.SELF.DUAL.SHELL.ONLY.AT.EVEN.V"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

# ============================================================== SECTION C
head("C. THE RESIDUE PLACEMENT -- THE DIRECTION IS RIGHT, THE REASON IS "
     "WRONG")

print("""  THE PROPOSAL: 'the sporadics live where Riemann-Roch's exact
  bookkeeping is mod-p-blind -- the geometry counts dimensions, the
  arithmetic hides coincidences.'

  THE CORRECTION, AND IT MATTERS BECAUSE THE WRONG REASON WOULD LICENSE
  WRONG INFERENCES: RIEMANN-ROCH IS NOT MOD-p-BLIND.  RR holds over
  every field, and l(D) = deg D + 1 - g is CHARACTERISTIC-INDEPENDENT --
  it computes the same dimension in char 0 and char p.  The residue
  theorem is likewise characteristic-independent.  NEITHER IS BLIND TO
  CHARACTERISTIC p; BOTH SIMPLY PRODUCE ONLY CHARACTERISTIC-INDEPENDENT
  RELATIONS.

  THE SHARPENED STATEMENT: the residue theorem and RR generate
  vanishing sums and dimension counts VALID IN EVERY CHARACTERISTIC, and
  the sporadics are vanishing sums valid ONLY MOD p.  So the geometry
  cannot account for sporadics not because it fails to see char p, but
  because IT ONLY EVER PRODUCES UNIVERSAL RELATIONS AND THE SPORADICS
  ARE NOT UNIVERSAL.  That is W_p strictly containing W in
  algebraic-geometry costume, and it is the same separation R159 banks.

  AND THE STRONGER SUB-CLAIM IS REFUSED PENDING A MATCH: 'the char-0
  side (the vacuum/antipodal theory) IS residue-theorem territory'
  IDENTIFIES the block family with the residue family, and no
  derivation is offered.  What is banked instead is
  PTE.TWOPOWER.RIGIDITY -- every char-0 move on a 2-power domain is a
  swap of unions of full blocks -- whose proof is CYCLOTOMIC
  TELESCOPING, not a residue computation.  TWO CLASSIFICATIONS OF THE
  SAME SET NEED A PROOF THAT THEY AGREE; NAMING IS NOT THAT PROOF.
  NAMING ONLY, ZERO BITS.""")

# ============================================================== SECTION D
head("D. THE GENUS GRADING -- A COMMON INDEX, NOT A SHARED MECHANISM")

print("""  THE PROPOSAL: the critical-line ladder (R178f) and the RR-deficit
  ladder are 'the SAME genus grading seen in magnitudes and in
  dimensions respectively'.

  D1.  THE PRECONDITION TEST.  Two ladders indexed by the same integer
  are not thereby the same ladder -- that is R174's angle-vs-label
  discipline, and R187 hit the same shape ('two routes to one
  extremality, and the agreement is a consistency check, not a
  result').  g is ONE INVARIANT OF ONE CURVE with two different
  consequences: a DIMENSION deficit (Singleton) and a MAGNITUDE bound
  (Hasse-Weil).  A common index is a common index.

  D2.  AND R89 IS BANKED AND MAKES THE MAGNITUDE SIDE WORSE THAN A
  MERE COINCIDENCE OF INDEX -- IT INVERTS.  R89 banks, verbatim: 'THE
  WEIL PRECEDENT INVERTS, and this is the round's sharpest output
  [EXACT].  Square-root cancellation is not what harith needs; it is
  what we ALREADY HAVE, as an IDENTITY ... Weil's |alpha| = sqrt(q) is
  the hard-won CONCLUSION of the function-field RH; our analogue of it
  is the free starting line.'  SO THE MAGNITUDE LADDER IS NOT A LADDER
  THIS PROGRAMME CLIMBS -- its bottom rung is free here and its
  content is elsewhere.  R89 ALSO KILLED the self-dual-axis reading of
  the critical line as 'COUNTING NUMEROLOGY', on a category error
  (a valuation is an integer, Re(s) = 1/2 is a continuous parameter).

  D3.  VERDICT: THE IDENTIFICATION IS REFUSED; THE COMMON INDEX IS
  GRANTED.  g = 0 / 1 / >= 2 indexes both a dimension deficit and a
  magnitude regime, and saying so is a bookkeeping convenience with no
  content.  Anyone quoting 'the same grading' must carry R89's
  inversion, without which the sentence suggests a ladder to climb
  where the programme has none.""")
for label, needle in [
    ("R89 the Weil precedent inverts", "THE WEIL PRECEDENT INVERTS"),
    ("R89 the 1/2 is counting numerology",
     "COUNTING NUMEROLOGY"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

# ============================================================== SECTION E
head("E. THE BAND'S ELASTICITY -- THREE AXES, AND ONE MODULUS IS CORRECTED")

print("""  E1.  THE GRAVITY PREMISE IS FENCED FIRST, AS THE BRIEF REQUIRES.
  'The gravity fabric is elastic' is a rendering-side premise; in-model
  gravity was adjudicated as CONTRACTION-NOT-CURVATURE (R160) with the
  GW row a standing liability.  THE PREMISE IS NOT ENDORSED and the
  band question is answered on its own terms.  'Elasticity' here means
  ONLY a measured response of the collision census to deformation.

  E2.  THE THREE AXES, WITH THE q-AXIS CORRECTED.
    THE eps-AXIS (strain).  The eps-family deforms configurations and
      the sporadic count CRASHES TO EXACTLY ZERO (banked at R103.4/#163:
      zero from k = 10 at n = 32, with eps_c and an exponent located).
      MEASURED, and it is the one axis with a genuine critical value.
    THE q-AXIS (constraint count).  THE BRIEF SAYS 'the rigidity edge
      is the PRONY BOUNDARY q = 2t'.  THAT IS THE SUPERSEDED FORM.
      R185 banked the correction: q >= t is SUFFICIENT for injectivity
      (the factor 2 was the unknown amplitudes, and a configuration is a
      SET whose amplitudes are known), THE CONVERSE IS FALSE, and the
      measured onset is q = 4 at t = 5, 6, 7 -- STRICTLY BELOW t and
      CELL-DEPENDENT.  So this axis has NO single modulus: it has a
      PROVED SUFFICIENT THRESHOLD (t) and a CELL-DEPENDENT ONSET (<= t),
      and the gap between them is where sporadics live.
    THE p-AXIS (field).  The threshold-approach curve, #139, still the
      standing frontier measurable; R112/R149's condensation data are
      its first points.  OPEN.

  E3.  SO THE 'ELASTIC MODULI' LIST IS CORRECTED FROM THE BRIEF'S
  (eps_c, 2t, p-threshold) TO: (eps_c WITH ITS EXPONENT -- measured;
  THE PAIR [t sufficient, onset cell-dependent] -- classical and
  measured, NOT a single number; THE p-THRESHOLD -- open).  ONE
  MEASURED, ONE A PAIR, ONE OPEN.  The correction matters for the
  elastic framing itself: a modulus that is not a single number is a
  weak modulus, and the q-axis's cell-dependence is exactly the kind of
  thing an elastic analogy hides.

  E4.  THE CROSS-RESPONSE INSTRUMENT IS REGISTERED, NOT COMMISSIONED,
  AND ITS NULL EXPECTATION IS STATED IN ADVANCE.  All banked
  measurements sweep ONE axis at fixed others; the off-diagonal question
  (does eps_c depend on q?  does the eps-response steepen as
  p -> threshold?) is natural and un-asked.  NULL EXPECTATION FROM THE
  WALLS: NO COUPLING -- the three deformations act on different
  structures, so the sporadic-count surface should factorize.  A
  MEASURED COUPLING WOULD BE NEWS; A MEASURED NULL PRICES THE ELASTIC
  LENS HONESTLY AND IS THE MORE LIKELY OUTCOME.  Pre-registering the
  null is what makes the instrument worth running either way.""")

# ============================================================== SECTION F
head("F. THE CITE SWEEP")
cites = [
    ("R178 genus one is absent at finite v / the crystal is the cusp",
     "GENUS.ONE.IS.ABSENT.AT.FINITE.V.BECAUSE.NOTHING.PERIODIZES.AND.THE"
     ".CRYSTAL.IS.THE.CUSP"),
    ("R125 self-dual shell only at even v",
     "CRYSTAL.XI.IS.A.COMPOSITION.SELF.DUAL.SHELL.ONLY.AT.EVEN.V"),
    ("R89 the Weil precedent inverts", "THE WEIL PRECEDENT INVERTS"),
    ("R89 the 1/2 is counting numerology", "COUNTING NUMEROLOGY"),
    ("PTE.TWOPOWER.RIGIDITY (char-0 moves are block swaps)",
     "EVERY PTE-q MOVE ON A 2-POWER DOMAIN IS A SWAP OF UNIONS OF FULL "
     "BLOCKS"),
    ("R185 the Prony threshold is t, sufficiency only",
     "THE.PRONY.THRESHOLD.IS.T.NOT.TWO.T.BECAUSE.AMPLITUDES.ARE.KNOWN"
     ".AND.SUFFICIENCY.IS.ALL.IT.GIVES"),
    ("R160 contraction, not curvature",
     "SPACE.NEVER.WARPS"),
    ("R188 the divisor reading is a lens",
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

head("BIT-GAIN 0.0000 -- an exact dimension count that was already\n"
     "exact, two refused identifications, a corrected modulus and a\n"
     "registered instrument supply no constraint, bound or computation\n"
     "on harith.")
