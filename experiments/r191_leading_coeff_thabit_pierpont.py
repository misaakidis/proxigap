"""R191 -- the leading coefficient of L, and the universe prime's
Thabit/Pierpont memberships.

Adjudicates notes/leading_coefficient_thabit_pierpont.md.  THE NULL
MODEL RUNS FIRST, per R134's discipline: how often is F(v) of
multiplier 3, and how often is F(v) Pierpont, across the corpus's own
table?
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


def is_prime(m):
    if m < 2:
        return False
    for f in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % f == 0:
            return m == f
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def F_multiplier(v):
    """Least ODD c with c*2^v + 1 prime (depth-exactness forces odd c)."""
    c = 1
    while True:
        if is_prime(c * (1 << v) + 1):
            return c
        c += 2


def is_three_smooth(c):
    while c % 3 == 0:
        c //= 3
    while c % 2 == 0:
        c //= 2
    return c == 1


# ============================================================== SECTION A
head("A. THE TAUTOLOGY FENCE, THEN THE NULL -- R134's DISCIPLINE FIRST")

print("""  A1.  THE FENCE LEADS, BECAUSE WITHOUT IT THE ITEM IS EMPTY.  The
  corpus banks that F(408) = 3*2^408 + 1 and that THE MULTIPLIER 3 IS
  DERIVED, NOT CHOSEN: c = 1 is composite at v = 408 (2^408 + 1 is
  divisible by 257), c must be odd for depth-exactness, so c = 3 is the
  next candidate and it is prime.  "THABIT PRIME OF THE SECOND KIND"
  MEANS 3*2^n + 1.  SO "p* IS THABIT-II" IS A NAME FOR THE k = 3
  OUTCOME AND NOTHING ELSE -- any F(v) with multiplier 3 is Thabit-II
  BY DEFINITION.  The membership supplies classical homes, not facts.

  A2.  AND THE NULL MODEL IS THE CORPUS'S OWN TABLE, AS THE COORDINATOR
  SHARPENED IT: not how many Thabit numbers exist in mathematics, but
  HOW OFTEN THE CORPUS'S OWN F(v) LANDS ON MULTIPLIER 3.  The banked
  table (v = 1..20) is re-derived here rather than quoted:""")

banked = [1, 1, 5, 1, 3, 3, 5, 1, 15, 13, 9, 3, 5, 7, 5, 1, 9, 3, 11, 7]
mine = [F_multiplier(v) for v in range(1, 21)]
print(f"    banked multipliers : {banked}")
print(f"    re-derived here    : {mine}")
print(f"    AGREE: {banked == mine}")

# extend the table
EXT = 46
ext = [F_multiplier(v) for v in range(1, EXT + 1)]
three = [v for v in range(1, EXT + 1) if ext[v - 1] == 3]
pier = [v for v in range(1, EXT + 1) if is_three_smooth(ext[v - 1])]
print(f"""
    EXTENDED to v = 1..{EXT} (same definition, computed here):
      multipliers: {ext}
      MULTIPLIER-3 (i.e. THABIT-II) at v = {three}
        -> hit rate {len(three)}/{EXT} = {100*len(three)/EXT:.1f}%
      3-SMOOTH MULTIPLIER (i.e. PIERPONT) at v = {pier}
        -> hit rate {len(pier)}/{EXT} = {100*len(pier)/EXT:.1f}%""")

print(f"""
  A3.  SO BOTH MEMBERSHIPS ARE ORDINARY, AND ONE IS BARELY A COINCIDENCE
  AT ALL.  Thabit-II lands about one v in five; PIERPONT LANDS ABOUT
  HALF THE TIME, because a Proth prime c*2^v + 1 is Pierpont exactly
  when c is 3-smooth, and small odd multipliers are 3-smooth remarkably
  often (c = 1, 3, 9, 27 all qualify, and c = 1 alone accounts for the
  Fermat-prime cases).  A PROPERTY HELD BY {100*len(pier)/EXT:.0f}% OF
  THE TABLE IS NOT EVIDENCE ABOUT THE ONE MEMBER THAT HAS IT.
  R134's verdict on 408 -- "THE NULL MODEL PRICES IT AS ORDINARY" --
  applies verbatim to both memberships, and this round adds a second
  instance of the same discipline rather than a new fact.""")

# ============================================================== SECTION B
head("B. THE ONE STRUCTURAL FACT -- AND IT IS REAL")

pstar_minus_1_factored = "3 * 2^408"
n = 1 << 20
print(f"""  B1.  PIERPONT-NESS IS EQUIVALENT TO p - 1 BEING {{2,3}}-SMOOTH, AND
  AT p* THAT IS THE WHOLE STORY: p* - 1 = {pstar_minus_1_factored}, so
  the multiplicative group F_p*^* is cyclic of order 3*2^408.  THE
  UNIVERSE PRIME'S FIELD IS TOTALLY SMOOTH: its entire multiplicative
  group is fold-computable -- 408 binary levels and a single ternary
  layer.  THIS EXTENDS R182's SMOOTHNESS LAW from the crystal to the
  AMBIENT group: at p* not merely mu_n but all of F_p*^* is
  cheap-decomposable, so the discrete log is easy in the whole field
  and not only on the crystal.

  B2.  THE COFACTOR ARITHMETIC, VERIFIED: (p* - 1)/n with n = 2^20.""")
print(f"      (3 * 2^408) / 2^20 = 3 * 2^{408 - 20} = 3 * 2^388  "
      f"-> exponent check: {408 - 20 == 388}")
print(f"      so the crystal sits 388 binary levels PLUS the ternary "
      f"layer below the full group")

print("""
  B3.  AND THE TERNARY LAYER'S "SEAT" QUESTION IS DECIDED BY TYPE, NOT
  LEFT OPEN -- WHICH IS THE ROUND'S ONE SUBSTANTIVE CORRECTION TO THE
  BRIEF.  The brief registers two readings (accident, or "the first
  non-2 structure with a seat") and asks for no verdict.  BUT THE
  PRECONDITION TEST SETTLES IT: the order-3 subgroup of F_p*^* has
  order coprime to n = 2^20, so it MEETS mu_n TRIVIALLY:""")
print(f"      gcd(3, n) = gcd(3, 2^20) = {__import__('math').gcd(3, n)}"
      f"  ->  the order-3 subgroup intersects mu_n in the identity alone")
print("""    A CONFIGURATION IS A SUBSET OF mu_n.  THE TERNARY LAYER ACTS ON
    F_p*^* BUT NOT ON mu_n, SO IT CANNOT TAKE A CONFIGURATION AS AN
    ARGUMENT AND HAS NO ACTION ON THE CRYSTAL AT ALL.  THE "FIRST
    NON-2 STRUCTURE WITH A SEAT" READING IS THEREFORE REFUSED AT THE
    PRECONDITION: there is no seat, because the seat would have to be
    an action on configurations and the group element does not reach
    them.  What remains is the accident reading -- the 3 is
    multiplier-minimality's outcome, living in the cofactor, invisible
    to the crystal.

    THIS IS THE SIXTH CONSECUTIVE PLACEMENT DECIDED BY ARGUMENT TYPE
    (R181d, R182, R188, R189, R190, now R191), and it is worth noting
    that the type test keeps arriving BEFORE the interesting question
    rather than after it.""")

# ============================================================== SECTION C
head("C. 577, AND THE STITCH THAT DOES NOT REOPEN")

print(f"""  577 = 3^2 * 2^6 + 1 = {9 * 64 + 1}, so 577 IS PIERPONT with
  (u, v) = (6, 2) -- verified: 9*64+1 = {9*64+1}, prime: {is_prime(577)}.
  AND IT CHANGES NOTHING.  R173 killed the 577 <-> p* silhouette BY
  MECHANISM -- forced versus chosen -- and a shared classical
  membership is exactly the kind of coincidence that kill anticipated.
  Section A prices it: PIERPONT-NESS IS A ~50% PROPERTY OF THIS FAMILY,
  so two members sharing it is the expected case.  THE STITCH IS CITED
  AND THE SILHOUETTE STAYS DEAD.""")

# ============================================================== SECTION D
head("D. THE LEADING COEFFICIENT -- A REGISTERED MEASURABLE, HONESTLY "
     "TYPED")

print("""  D1.  THE TRANSFER THE BRIEF PROPOSES IS THE ROUND'S BEST IDEA AND IT
  IS REGISTERED RATHER THAN BANKED, BECAUSE NOTHING IS MEASURED YET.
  BSD's refined form puts the content BEYOND the order of vanishing
  into a leading coefficient [OK, UNSCANNED].  The corpus's order
  analogue is banked -- v_p(N_0), which R184 made the master quantity,
  with its forced part a theorem.  THE LEADING-COEFFICIENT ANALOGUE IS
  THEREFORE THE UNIT PART, N_0 / p^{v_p(N_0)} mod p, AND IT HAS NEVER
  BEEN MEASURED: R184's arc divided out the forced valuation and
  stopped exactly there.

  D2.  THE DICHOTOMY IS PRE-REGISTERED BEFORE ANY MEASUREMENT, WHICH IS
  WHAT MAKES THE INSTRUMENT WORTH RUNNING: across sporadic pairs at a
  cell, is the unit part EQUIDISTRIBUTED in F_p^* -- the prediction of
  the self-averaging pattern, whose value-side null R186 confirmed is
  banked and whose useful clause is refuted -- OR STRUCTURED, which
  would be news?  A follow-up is registered behind it: IF structured,
  does it factor into typed pieces?

  D3.  AND THE Sha KINSHIP IS NAMING ONLY.  Sha is the "trivial at
  every local place yet globally nontrivial" sector; the sporadics are
  the "invisible in char 0 and to every deformation-invariant probe"
  sector (R126).  BOTH ARE LOCAL-GLOBAL FAILURE OBJECTS WHOSE SIZE IS
  THE HARD CONTENT.  NAME, DO NOT IDENTIFY -- and by R190's discipline
  this kinship is NOT a further confirmation of anything, because Sha
  does not take a configuration as an argument either.  COUNTING LAW,
  ZERO BITS.""")

# ============================================================== SECTION E
head("E. THE CITE SWEEP")
cites = [
    ("the F-table, v = 1..20", "Multipliers c = 1, 1, 5, 1, 3, 3, 5, 1, 15",
     routes),
    ("the multiplier 3 is DERIVED, not chosen",
     "THE MULTIPLIER 3 IS DERIVED, NOT CHOSEN", routes),
    ("R134's null model prices 408 as ordinary",
     "WHY.408.THE.NULL.MODEL.PRICES.IT.AS.ORDINARY.AND.V.IS.AN.EXPONENT"
     ".NOT.A.MAGNITUDE", None),
    ("R184 the valuation identity / master quantity",
     "THE.VALUATION.IDENTITY.FORCES.EXACTLY.THE.CUT.SO.IT.IS.A.COROLLARY"
     ".AND.THE.NEW.CONTENT.IS.FIRST.ORDERNESS", None),
    ("R182 the cusp keeps no computational secret",
     "THE.CUSP.KEEPS.NO.COMPUTATIONAL.SECRET.BECAUSE.TWO.SMOOTHNESS.MAKES"
     ".ITS.DISCRETE.LOG.FREE.AND.THE.FOLD.IS.NOT.ONE.WAY", None),
    ("R186 the average is over primes",
     "SELF.AVERAGING.IS.ALREADY.BANKED.AND.REFUTED.ON.ITS.USEFUL.CLAUSE"
     ".AND.THE.AVERAGE.IS.OVER.PRIMES.NOT.DISORDER", None),
    ("R190 BSD kinship is not a sixth confirmation",
     "THE.TREE.IS.WHERE.BSD.IS.EASY.SO.IT.CANNOT.BE.WHERE.BSD.IS.HARD"
     ".AND.THE.KINSHIP.IS.NOT.A.SIXTH.CONFIRMATION", None),
    ("R126 an index is a total", "AN INDEX IS A TOTAL", None),
]
bad = 0
for label, needle, hay in cites:
    ok = present(needle, hay)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- two ordinary memberships, one real smoothness\n"
     "fact, a refused seat and a registered measurable supply no\n"
     "constraint, bound or computation on harith.")
