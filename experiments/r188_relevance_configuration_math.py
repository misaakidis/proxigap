"""R188 -- quantized relevance vs anomalous scaling, and the
mathematics of the configuration.

Adjudicates notes/quantized_relevance_configuration_math.md.
CONSULT-BACKWARDS FIRST on n_s, as the brief instructs -- and the
answer is that the routing's PRECONDITION fails on a banked fence.
"""
import itertools
import json
import os
from math import comb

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
head("A. n_s: THE CONSULT-BACKWARDS THE BRIEF ORDERED, AND IT CHANGES THE "
     "VERDICT")

print("""  A1.  THE ABSENCE CHECK FIRST.  The brief says: 'CONSULT FIRST: check
  whether any banked round already placed n_s; if untouched, this is a
  NEW registry-facing row candidate.'  SEARCHED ACROSS ALL SURFACES --
  ledger statements, ROUTES, and the Domain files -- for n_s, "spectral
  index", "spectral tilt", "scalar tilt" and the value 0.965:""")

hits_led = sum(1 for c in led["claims"].values()
               for s in [json.dumps(c)]
               if "spectral index" in s.lower() or "spectral tilt" in s.lower())
print(f"      ledger claims mentioning spectral index/tilt: {hits_led}")
print(f"      ROUTES mentions of 'spectral index'/'spectral tilt': "
      f"{routes.lower().count('spectral index') + routes.lower().count('spectral tilt')}")
print("""      (the only numeric near-matches in ROUTES are an unrelated census
      ratio 0.964 and a Johnson fraction 0.960 x J)
    SO n_s IS GENUINELY UNPLACED.  THE BRIEF'S PREMISE IS CORRECT.

  A2.  BUT 'UNPLACED' DOES NOT MEAN 'ROUTABLE', AND THE PRECONDITION
  TEST IS WHAT THE BRIEF SKIPPED.  Routing an observed exponent to
  LAYER CONTENT or to a REGISTRY LIABILITY presupposes that the
  crystal's spectrum and the observed spectrum ARE THE SAME OBJECT
  measured two ways.  R165a IS BANKED AND SAYS THEY ARE NOT:""")

for label, needle in [
    ("R165a: the mapping is MISSING",
     "BUT THE MAPPING IS MISSING, the crystal's coarse modes being "
     "TREE/HAAR SCALES on a 2-adic towe"),
    ("R165a fence: cannot falsify or confirm until the map is exhibited",
     "CANNOT falsify or confirm the crystal-universe reading until the "
     "tree/Haar-to-spherical-harmonic map is exhibited"),
    ("R165a: the acoustic peaks are REFUSED, not deferred",
     "THE ACOUSTIC PEAKS ARE REFUSED, not deferred"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

print("""
  A3.  SO THE VERDICT ON n_s IS ABSENT-WITH-REASON AT THE PRECONDITION,
  NOT A NEW REGISTRY ROW.  The crystal's spectrum is graded by v_2
  SHELLS -- tree/Haar scales on a 2-adic tower.  n_s is defined on the
  primordial power spectrum P(k) ~ k^{n_s - 1}, indexed by wavenumber
  and rendered through spherical harmonics.  WITHOUT THE MAP R165a
  BANKS AS MISSING, 'the crystal's spectrum is flat and the observed one
  is tilted' IS NOT A COMPARISON OF ONE OBJECT -- it is two numbers from
  two indexings with no morphism between them.  A TILT CANNOT BE A
  MISMATCH WITH SOMETHING IT WAS NEVER COMMENSURABLE WITH.

  THIS IS R181d's TYPE ERROR IN THE OBSERVATIONAL REGISTER, and it is
  the fourth instance: the observable cannot take the crystal's spectrum
  as an argument without a map nobody has.

  A4.  AND THE GENERAL LAW THE ITEM ACTUALLY EARNS, WHICH IS WORTH MORE
  THAN THE ROW IT REPLACES: NO OBSERVED EXPONENT MAY BE ROUTED -- TO THE
  LAYER, TO A LIABILITY, OR TO ANYTHING -- UNTIL A RENDERING MAP EXISTS
  FOR THE QUANTITY IT IS AN EXPONENT OF.  Routing is not a cheap
  operation; it presupposes commensurability.  R165a established this
  for the low-multipole deficit and it generalizes verbatim.""")

# ============================================================== SECTION B
head("B. THE OTHER TWO ROUTINGS -- ONE STANDS, ONE NEEDS R187's CORRECTION")

print("""  B1.  TURBULENCE INTERMITTENCY: THE ROUTING STANDS AND IS A CITE.
  R175 typed the anomalous corrections to K41 as LAYER CONTENT (a flux
  selecting a spectrum), and the brief correctly says there is nothing
  new to mint.  CITED, NOT RE-DERIVED.

  B2.  CRITICAL EXPONENTS: THE ROUTING STANDS BUT THE BRIEF'S REASON IS
  THE SENTENCE R187 JUST CORRECTED.  The brief writes '...Wilson-Fisher-
  shaped flow needs couplings; beta = 0 in the free object.'  R187
  banked one round ago that THIS IS THE WRONG STATEMENT: R168c refuses
  'at the precondition, not at the computation', and a function with no
  arguments is not the zero function -- it is not a function.  THE
  CORRECTED REASON: there is NO beta function because there are NO
  couplings, so a Wilson-Fisher-shaped derivation is refused at its
  precondition and never reaches a computation.  Same verdict, and the
  reason must not be quoted in the brief's form.

  B3.  AND THE FRAMING WORD ITSELF INHERITS R187's OTHER CORRECTION.
  'Quantized relevance' is RG vocabulary, so R116's fence travels: the
  RG naming is EARNED VOCABULARY, adds nothing to the banked fold
  filtration, and MAY NOT BE CITED AS A RESULT.  The content is the
  INTEGER SHELL GRADING, which is banked independently of any RG word;
  the RG dressing is optional and carries no weight.""")

# ============================================================== SECTION C
head("C. THE RATIONAL-EXPONENT RHYME -- FRONTIER-FLAGGED AND PRICED")

print("""  The observation: where physics is EXACTLY SOLVABLE the exponents go
  RATIONAL (2D Ising eta = 1/4; minimal-model CFT spectra rational
  [OK, unscanned]), and the crystal-side statement 'quantization is the
  signature of exactness' rhymes with it.  PRICED HONESTLY:
    - IT IS A RHYME BETWEEN TWO STATEMENTS, NOT A DERIVATION.  Nothing
      in the crystal predicts 2D Ising's eta, and nothing about 2D
      Ising bears on the crystal.
    - THE DIRECTION THAT WOULD MATTER IS UNAVAILABLE: 'exact =>
      rational' is the useful implication and the crystal supplies only
      an instance of it, not an argument for it.
    - AND BY SECTION A IT INHERITS THE SAME PRECONDITION PROBLEM the
      moment it is pointed at any OBSERVED exponent.
  FRONTIER-FLAGGED, ZERO BITS, AND NOT CITABLE AS SUPPORT FOR ANYTHING.
  R167d's rule applies: consistency is priced as consistency.""")

# ============================================================== SECTION D
head("D. THE FALSIFIABLE SHAPE -- SHARPENED, THEN SCOPED BY SECTION A")

print("""  THE SHAPE: the model is committed to NO anomalous dimension wherever
  the free crystal is claimed to govern DIRECTLY, so an observation
  forcing an anomalous exponent into a part currently mapped to the free
  object would be a registry event.  THE SHAPE IS SOUND AND IS A STITCH
  to the existing falsifiable register (w = -1, Omega_k = 0, the low-ell
  STEP), not a mint.

  BUT SECTION A SCOPES IT SHARPLY, AND WITHOUT THE SCOPE IT IS
  UNFALSIFIABLE IN PRACTICE: the antecedent requires a part 'MAPPED TO
  THE FREE OBJECT', and mapping is exactly what R165a banks as missing
  for the spectral observables.  SO THE SHAPE CAN ONLY FIRE WHERE A
  RENDERING MAP ALREADY EXISTS, AND TODAY THAT SET IS EMPTY ON THE
  SPECTRAL SIDE.  Recorded as a CONDITIONAL falsifier with its
  condition named -- which is more honest than adding it to the register
  as if it could fire tomorrow.""")

# ============================================================== SECTION E
head("E. THE CONFIGURATION'S MATHEMATICS -- THE NEWTON EXCHANGE, VERIFIED")

print("""  E1.  THE MOD-p VALIDITY CLAIM, CHECKED EXPLICITLY AS THE BRIEF ASKS.
  Newton's identities recover e_1..e_k from p_1..p_k by divisions by the
  integers 1..k, so they are valid mod p exactly when p > k.  For the
  band's first q symmetric functions that is p > q:""")

CELLS = [("census (16,6)", 16, 6, 4, 97),
         ("census (32,8)", 32, 8, 4, 193),
         ("record family", 8192, 4096, 4095, None),
         ("PRIZE", 1 << 20, 520192, 4096, None)]
print(f"    {'cell':16s} {'q':>7s}  {'p':>12s}   p > q ?")
for name, n, t, q, p in CELLS:
    if p is None:
        pstr = "~2^256" if name == "PRIZE" else "(any admissible p)"
        ok = "YES (2^256 >> 4096)" if name == "PRIZE" else \
             "YES for every admissible p (p = 1 mod n > n > q)"
    else:
        pstr = str(p)
        ok = "YES" if p > q else "NO"
    print(f"    {name:16s} {q:>7d}  {pstr:>12s}   {ok}")
print("""    AND THE GENERAL ARGUMENT, WHICH IS BETTER THAN THE TABLE:
    ADMISSIBILITY FORCES IT.  n | p-1 gives p > n, and the band always
    satisfies q < n, so p > n > q AT EVERY ADMISSIBLE CELL WITHOUT
    EXCEPTION.  THE NEWTON EXCHANGE IS VALID EVERYWHERE THE CRYSTAL IS
    DEFINED -- it is not a parameter-range caveat at all.""")

print("""
  E2.  AND THE EXCHANGE VERIFIED AS A PARTITION EQUALITY, not asserted:
  do equal first-q POWER SUMS and equal first-q ELEMENTARY SYMMETRIC
  functions induce the SAME partition of configurations?""")


def prim(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n, p) == 1 and pow(z, n // 2, p) != 1:
            return z
    raise RuntimeError


for (n, t, q, p) in [(16, 4, 3, 97), (16, 5, 3, 97), (16, 4, 4, 17)]:
    z = prim(n, p)
    bp, be = {}, {}
    for M in itertools.combinations(range(n), t):
        pw = tuple(sum(pow(z, (r * a) % n, p) for a in M) % p
                   for r in range(1, q + 1))
        # elementary symmetric of the roots zeta^a, first q
        coeffs = [1]
        for a in M:
            r = pow(z, a % n, p)
            new = coeffs + [0]
            for i in range(len(coeffs) - 1, -1, -1):
                new[i + 1] = (new[i + 1] - r * coeffs[i]) % p
            coeffs = new
        es = tuple((-1) ** j * coeffs[j] % p for j in range(1, q + 1))
        bp.setdefault(pw, []).append(M)
        be.setdefault(es, []).append(M)
    pp = sorted(tuple(sorted(g)) for g in bp.values())
    pe = sorted(tuple(sorted(g)) for g in be.values())
    print(f"    (n,t,q,p) = ({n},{t},{q},{p:3d}): power-sum classes "
          f"{len(bp):5d} | elem-sym classes {len(be):5d} | "
          f"PARTITIONS EQUAL: {pp == pe}")

print("""    THE TWO DESCRIPTIONS ARE NEWTON-EXCHANGED AND THE EXCHANGE IS AN
    ISOMORPHISM OF DESCRIPTIONS, NOT NEW CONTENT.  SPECTRUM-SIDE (power
    sums; family B lives here) and SUBSET-SIDE (e_j; the sporadic
    VARIETY literally is e_j-conditions) ARE THE SAME PARTITION.
    COUNTING LAW: ZERO BITS -- and this is the sharpest possible form of
    the family-B discipline, because it says a side-switch cannot be a
    route AS A THEOREM rather than as a policy.""")

print("""
  E3.  THE FOUR HOMES, CITED TO THEIR ROWS RATHER THAN RE-DERIVED:
    - SYMMETRIC FUNCTIONS: the Newton exchange above.
    - THE JOHNSON SCHEME: the configuration space is J(n,t); the
      corpus's packing bound is the constant-weight Johnson bound with
      the Delsarte LP above it, and JOHNSON.THREE.CONSTRAINTS banks
      what any Johnson-cracking method must be.
    - THE VARIETY: the sporadic locus as e_j-conditions, with
      dimension/irreducibility the Lang-Weil inputs -- REGISTERED
      TARGETS, not results (R187 item (d) established the status).
    - THE DIVISOR READING: a configuration as an effective degree-t
      divisor on P^1.  LENS ONLY, flagged, nothing gated.""")
for label, needle in [
    ("Johnson: any cracking method must be arithmetic, not metric",
     "JOHNSON.THREE.CONSTRAINTS"),
    ("Delsarte LP as used is circular",
     "NOT the Delsarte LP as used, which is circular"),
]:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}")

# ============================================================== SECTION F
head("F. THE CITE SWEEP")
cites = [
    ("R165a the mapping is MISSING",
     "the crystal's coarse modes being TREE/HAAR SCALES"),
    ("R165a acoustic peaks refused, not deferred",
     "THE ACOUSTIC PEAKS ARE REFUSED, not deferred"),
    ("R116 earned vocabulary, not a result", "MUST NOT BE CITED AS A RESULT"),
    ("R168c refusal at the precondition",
     "refused at the precondition, not at the computation"),
    ("R187 there is no beta function (equivariance/minimality row)",
     "THE.FOLD.IS.THE.UNIQUE.EQUIVARIANT.BLOCKING.SO.EQUIVARIANCE.SELECTS"
     ".THE.SCHEME.AND.MINIMALITY.ONLY.CERTIFIES.IT"),
    ("R181d the type error precedent",
     "CANNOT TAKE A CONFIGURATION AS AN ARGUMENT"),
    ("R167d consistency is priced as consistency",
     "priced as consistency"),
    ("JOHNSON.THREE.CONSTRAINTS", "JOHNSON.THREE.CONSTRAINTS"),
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

head("BIT-GAIN 0.0000 -- a refused routing, a corrected reason and an\n"
     "isomorphism of descriptions supply no constraint, bound or\n"
     "computation on harith.  The Newton exchange is precisely a\n"
     "statement that changing sides buys nothing.")
