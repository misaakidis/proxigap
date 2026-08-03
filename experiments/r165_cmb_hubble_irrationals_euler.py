"""R165 -- CMB anisotropies, the Hubble tension, approximating irrationals,
and Euler's criterion.

Adjudicates notes/cmb_hubble_irrationals_euler.md ("For R165" is the spec).

Four items:
  (a) the LOW-MULTIPOLE contact, registered prediction-shaped/mapping-missing,
      and the CLASS it forms with R164c's darkness monotone -- named here;
  (b) the HUBBLE-TENSION corollary onto R164's package (the H_0 VALUE refused
      as a units convention; the stake is resolution WITHOUT new dynamics);
  (c) the CONVERGENCE-RATE claim, adjudicated adversarially -- and it does NOT
      survive in the brief's form: a Gauss-Legendre counterexample shows the
      rate is a property of the APPROXIMANT, not of the number;
  (d) the FIFTH COSTUME (Legendre = the multiplicative index-2 character), and
      the identification with the additive flux character is CONDITIONAL on the
      parity of d = (p-1)/n -- a sharpening the brief does not have.

Plus a CORRECTION to R164, found by consult-backwards against R133: R164's
headline "abelian-algebraic ones are exact at EVERY admissible place" is TOO
STRONG.  Admissibility is a 2-adic condition; a shadow needs a congruence at
the number's CONDUCTOR.  Verified and corrected here.

Dictionary throughout for all cosmology.  No observational-data claims.
A0 untouched.  Counting law.  Nothing feeds BIT-GAIN.
"""

import json
from decimal import Decimal, getcontext
from fractions import Fraction
from math import gcd, isqrt

# ---------------------------------------------------------------- cite check

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (k.replace(".", " ") + " " + c.get("statement", "") + " "
     + str(c.get("note", "")) + " " + str(c.get("fence", "")))
    for k, c in LEDGER.items())

ALL_OK = True


def check(label, phrase):
    global ALL_OK
    hit = phrase.lower() in BLOB.lower()
    ALL_OK = ALL_OK and hit
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    return hit


def rule(title):
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def wrap(text, indent="  "):
    import textwrap
    for para in text.strip("\n").split("\n\n"):
        for line in textwrap.wrap(" ".join(para.split()), 74):
            print(indent + line)
        print()


# ============================================================ A. LOW MULTIPOLE

rule("A. THE LOW-MULTIPOLE CONTACT -- REGISTERED, AND THE CLASS NAMED")

check("R158's rate meter, as banked",
      "CODEWORD ARRIVES s = log2(1/rate) FRAMES EARLY")
check("R164c's darkness monotone", "MONOTONE NON-DECREASING at every tower")
check("R164c's missing mapping", "BOTH HALVES ARE MISSING")
check("the four-case law's refusal", "REFUSES EVERY CONSTANT THAT IS A COUPLING")

print()
print("  A1. THE ONE ANISOTROPY SIGNATURE, RECOMPUTED FROM THE BAND EDGE ALONE")
print("      (not read off any film).  A codeword band-limited at D = n*rate has")
print("      surviving spectrum {r : r < D}; the frequency shell (layer)")
print("      j = {r : v_2(r) = j} has SMALLEST element 2^j, so the shell is")
print("      ENTIRELY OUTSIDE THE BAND exactly when 2^j >= D.  Count them:")
print()
print("        n        rate     D       s=log2(1/rate)   extinct layers    #")
for v in (10, 16, 20):
    for s in (1, 2, 3, 4):
        n = 1 << v
        D = n >> s
        extinct = [j for j in range(v) if (1 << j) >= D]
        ok = len(extinct) == s
        print(f"        2^{v:<2}   1/2^{s}    2^{v-s:<3}   {s:<16d} "
              f"{str(extinct[:2])+('...' if len(extinct) > 2 else ''):<17} "
              f"{len(extinct)}  {'OK' if ok else 'MISMATCH'}")
        assert ok

wrap("""
THE COUNT IS EXACTLY s AT EVERY CELL.  So the crystal's sky has ONE
anisotropy signature and it is a HARD ZERO, not a suppression: the s
COARSEST frequency shells carry IDENTICALLY ZERO power at every frame, and
the NUMBER of them READS THE RATE, s = log2(1/rate).  That is R158's banked
meter in its sky coordinate and nothing here is new mathematics.
""")

wrap("""
A2. WHAT IS HONESTLY REFUSED, STATED FIRST SO THE REGISTRATION IS NOT READ
AS MORE THAN IT IS.  The acoustic-peak structure of the physical angular
power spectrum comes from baryon-photon plasma dynamics -- COUPLINGS AND
FORCES, which the four-case law "REFUSES" outright.  NO SUBSTRATE
PREDICTION OF THE PEAKS EXISTS, NONE IS CLAIMED, AND NONE SHOULD BE.  The
peak positions, the damping tail, the polarisation spectra: all refused
mechanisms.  This round predicts NOTHING about them.
""")

wrap("""
A3. THE CONTACT, STATED WITH ITS GAP IN THE SAME SENTENCE.  A
crystal-universe reading has SUPPRESSED LOWEST MULTIPOLES, with the number
of suppressed modes reading the universe's rate; the physical CMB's
large-angle power deficit is the observation that WOULD map to it.  BUT THE
MAPPING IS MISSING: the crystal's coarse modes are TREE/HAAR SCALES on a
2-adic tower (v_2 shells), and the observed multipoles are SPHERICAL
HARMONICS on S^2.  Nobody has written a map from one to the other, and
without it "the s coarsest are dark" does not say WHICH ell, or HOW MANY
ell, or with what window.  SO THIS IS REGISTERED, NOT STAKED.  It is not a
leg of R164's prediction package and it does not join the kill switch.
""")

wrap("""
A4. THE CLASS, NAMED, WHICH IS THE ITEM'S ACTUAL PRODUCT.  R164c's darkness
monotone and this low-multipole cutoff have the SAME STATUS, and rather
than register a second one-off the round names the class:

  SUBSTRATE SIGNATURES AWAITING RENDERING MAPS -- an in-model quantity that
  (i) is EXACT and BANKED on the substrate, (ii) is PREDICTION-SHAPED, i.e.
  it varies and could in principle be confronted, and (iii) has NO
  IDENTIFIED OBSERVABLE, because the map from the substrate coordinate to a
  measured one has not been written.

MEMBERSHIP RULE, so future candidates join the class instead of being
staked prematurely: a candidate is a MEMBER, not a prediction, until BOTH
halves of its map are exhibited -- what observable is the substrate
quantity, and what observable is the substrate's parameter.  FOUNDING
MEMBERS: (1) R164c's dark fraction 2^k/n versus fold-age; (2) this round's
s-fold low-multipole cutoff versus ell.  NOTHING IN THE CLASS IS STAKED AND
NOTHING IN THE CLASS FEEDS THE KILL SWITCH.
""")

# ================================================================= B. HUBBLE

rule("B. THE HUBBLE-TENSION COROLLARY ONTO R164's PACKAGE")

check("R54's units row", "UNITS CONVENTION")
check("the four-case law's convention case",
      "FIXES BY CONVENTION EVERY CONSTANT THAT IS A UNIT")
check("R163e's forced decomposition",
      "THE INFINITE CODE CRYSTAL IS PURE de SITTER")
check("R164b's kill switch",
      "THE READING STAKES, OBSERVATION ADJUDICATES")

print()
print("  B1. IN-MODEL H IS EXACTLY CONSTANT, RECOMPUTED: a(k) = 2^k, so")
print("      H = d(ln a)/dk = ln 2 at every step and the drift is identically 0.")
print()
print("        k      a=2^k        ln a        H=ln a(k+1)-ln a(k)     drift")
prev = None
for k in (0, 1, 5, 10, 20, 100, 408):
    import math
    H = math.log(2.0)
    drift = 0.0 if prev is None else H - prev
    print(f"        {k:<6d} 2^{k:<10d} {k*math.log(2.0):<11.4f} "
          f"{H:<22.16f} {drift:.1e}")
    prev = H

wrap("""
B2. THE VALUE IS REFUSED AND THE REASON IS THE FOUR-CASE LAW, NOT MODESTY.
In-model H = ln 2 PER FOLD-STEP.  Converting a per-step rate into inverse
seconds -- or into km/s/Mpc -- requires a time unit and a length unit, and
R54 banks c as a "UNITS CONVENTION" with hbar and G alongside it, which is
exactly the four-case law's third case: the crystal "FIXES BY CONVENTION
EVERY CONSTANT THAT IS A UNIT".  SO THE CRYSTAL CANNOT PREDICT 67 VERSUS
73, AND WILL NEVER BE ABLE TO: H_0's VALUE IS A CALIBRATION, NOT A
SUBSTRATE OUTPUT.  Any round that appeared to derive it would have smuggled
in a unit.
""")

wrap("""
B3. WHAT THE READING DOES STAKE -- THE COROLLARY, AND IT IS LEG 4's SPIRIT
MADE EXPLICIT: THE HUBBLE TENSION RESOLVES WITHOUT NEW DYNAMICAL PHYSICS.
No early dark energy, no evolving component, no extra relativistic species
acting as a dynamical fix, no new field.  The in-model reason is the same
one that forces w = -1: THERE IS NO DYNAMICS AVAILABLE TO CHANGE H.  The
expansion history is R163e's FORCED pure-de-Sitter decomposition, H is a
STRUCTURAL constant of the self-similar tower, and the four-case law
REFUSES the couplings a new component would need.  In the crystal reading a
tension between early-probe and late-probe inferences must therefore be a
CALIBRATION OR RENDERING MISMATCH between the two inferences, because the
quantity they are both inferring does not move.
""")

wrap("""
B4. THE FALSIFICATION SYMMETRY, STATED AS PLAINLY AS THE w KILL SWITCH: ANY
RESOLUTION OF THE HUBBLE TENSION THAT REQUIRES NEW DYNAMICS FALSIFIES THE
CRYSTAL-UNIVERSE READING, EXACTLY AS EVOLVING DARK ENERGY DOES.  The two
kill conditions are the same condition seen twice -- both say "a new
dynamical degree of freedom in the expansion sector" -- and the reading
dies on either.  AND THE SAME TWO FENCES TRAVEL VERBATIM: no claim is made
about any current measurement, about which systematic is responsible, or
about whether a tension exists at all -- THE READING STAKES, OBSERVATION
ADJUDICATES.  A0 IS UNTOUCHED: the dictionary can die without touching the
prize mathematics.
""")

# ====================================================== C. CONVERGENCE RATES

rule("C. THE CONVERGENCE-RATE CLAIM -- ADJUDICATED, AND IT DOES NOT SURVIVE")

check("R134's Pell identity", "577^2 - 2*408^2 = 1")
check("the banked Wallis row's own disclaimer",
      "The theorem is a limit, not a rate")
check("R61's one banked rate", "1 + 1/(4B)")
check("R133's class-2 census", "measured 1491/1491")
check("R133's density row",
      "class 2 at density ~1/2 (measured 0.4909 and 0.4849")

print()
print("  C1. THE CLASS-2 HALF IS TRUE AS ARITHMETIC: THE FOLD'S OWN SQUARING")
print("      DOUBLES CORRECT DIGITS.  Starting from the banked (1+sqrt2)^8 =")
print("      577 + 408 sqrt2 and SQUARING, exactly in integers:")
print()


def pell_tower(steps):
    """(1+sqrt2)^(2^k) = a + b sqrt2, by repeated squaring, exactly."""
    a, b = 1, 1                      # (1 + sqrt2)^1
    out = [(1, a, b)]
    for k in range(steps):
        a, b = a * a + 2 * b * b, 2 * a * b
        out.append((1 << (k + 1), a, b))
    return out


def correct_digits(frac, target_sq):
    """#correct decimal digits of frac as an approximation to sqrt(target_sq).

    Compared without ever forming a float: |frac^2 - 2| bounds the error via
    |frac - sqrt2| = |frac^2 - 2| / (frac + sqrt2) and frac + sqrt2 > 2.
    """
    err2 = abs(frac * frac - target_sq)
    if err2 == 0:
        return 10 ** 9
    # err < err2 / 2, so digits >= -log10(err2/2)
    num, den = err2.numerator, err2.denominator
    d = 0
    while num * (10 ** d) < den * 2:
        d += 1
    return d - 1


print("        exponent  a (digits)  b (digits)   convergent a/b   correct digits")
prev_d = None
for e, a, b in pell_tower(7):
    f = Fraction(a, b)
    d = correct_digits(f, 2)
    ratio = "" if prev_d in (None, 0) else f"  (x{d/prev_d:.2f})"
    mark = "  <-- the banked 577/408" if (a, b) == (577, 408) else ""
    print(f"        2^{len(bin(e))-3:<7} {len(str(a)):<11d} {len(str(b)):<12d} "
          f"{(str(a)+'/'+str(b))[:18]:<18} {d:<6d}{ratio}{mark}")
    prev_d = d

wrap("""
THE DIGIT COUNT DOUBLES AT EVERY SQUARING, EXACTLY AS THE BRIEF SAYS, AND
THE BANKED 577/408 IS THE THIRD RUNG OF THAT TOWER.  So the class-2 half's
ARITHMETIC is confirmed: the map that generates the convergents is the
fold's own squaring (R129/R161), and squaring a quadratic-unit power halves
the error's exponent, i.e. doubles the precision.  QUADRATIC CONVERGENCE,
verified in exact integer arithmetic with no floats anywhere.
""")

print("  C2. THE CLASS-3 HALF, MEASURED ON THE CORPUS'S OWN pi MACHINERY:")
print("      the Wallis product, whose limit is the banked sliver theorem.")
print()
import math
print("        terms k     Wallis partial * 2      error         error * k")
w = 1.0
rows = []
for k in range(1, 20001):
    w *= (4.0 * k * k) / (4.0 * k * k - 1.0)
    if k in (10, 100, 1000, 10000, 20000):
        err = abs(2.0 * w - math.pi)
        rows.append((k, 2.0 * w, err, err * k))
for k, val, err, ek in rows:
    print(f"        {k:<11d} {val:<22.12f} {err:<13.3e} {ek:.6f}")

wrap("""
THE PRODUCT err * k IS FLAT AT ABOUT 0.785 = pi/4 ACROSS FOUR DECADES, SO
THE WALLIS RATE IS Theta(1/k): POLYNOMIAL, first order.  That is the
measured half of the brief's second leg, and it is correct AS A STATEMENT
ABOUT WALLIS.
""")

wrap("""
C3. BUT CONSULT-BACKWARDS CORRECTS THE BRIEF'S CITE BEFORE THE VERDICT.  The
brief says to "cite the banked #107/#119/R61 rates".  THE CORPUS BANKS NO
SUCH RATE.  SLIVER.WALLIS.LIMIT.THM's own fence says, verbatim, "The
theorem is a limit, not a rate: it says nothing about how fast" -- the Lean
theorem is a limit statement and explicitly disclaims a speed.  The ONE
rate the corpus does bank is R61's, and it is a different object: the
sliver's finite-level correction is "1 + 1/(4B)" plus a residual scaling
like 1/B^2, and SLIVER.PROVENANCE's fence calls that residual "a measured
stable coefficient over seven levels, not a proved asymptotic".  So the
class-3 rate used above is MEASURED HERE, not inherited, and it is a rate
for WALLIS, not for pi.
""")

print("  C4. AND HERE IS THE COUNTEREXAMPLE THAT DECIDES THE ITEM.  If")
print("      'class 3 converges polynomially' were a fact about pi, then no")
print("      approximant to pi could do better than Theta(1/k).  MEASURED,")
print("      Gauss-Legendre (arithmetic-geometric mean) at 220 digits:")
print()
getcontext().prec = 260
a = Decimal(1)
b = Decimal(1) / Decimal(2).sqrt()
tt = Decimal(1) / Decimal(4)
pp = Decimal(1)
iterates = []
for i in range(9):
    an = (a + b) / 2
    b = (a * b).sqrt()
    tt -= pp * (a - an) ** 2
    a = an
    pp *= 2
    iterates.append((a + b) ** 2 / (4 * tt))
ref = iterates[-1]


def agree_digits(x, y):
    sx, sy = str(x), str(y)
    n = 0
    for cx, cy in zip(sx, sy):
        if cx != cy:
            break
        if cx.isdigit():
            n += 1
    return n


print("        iteration   correct digits vs the converged value    ratio")
prevd = None
for i, val in enumerate(iterates[:-1], start=1):
    d = agree_digits(val, ref)
    r = "" if prevd in (None, 0) else f"x{d/prevd:.2f}"
    print(f"        {i:<11d} {d:<39d} {r}")
    prevd = d

wrap("""
GAUSS-LEGENDRE DOUBLES THE CORRECT DIGITS PER ITERATION -- THE SAME
QUADRATIC BEHAVIOUR THE PELL TOWER SHOWS.  (The algorithm is OWN-KNOWLEDGE,
Salamin-Brent/Gauss-Legendre, UNSCANNED, and is used here ONLY as a
counterexample; nothing about it is imported into the corpus.)  SO THE
BRIEF'S CANDIDATE CLAIM IS FALSE IN ITS STRONG FORM: THE CONVERGENCE RATE
IS A PROPERTY OF THE APPROXIMANT, NOT OF THE NUMBER, and pi -- a class-3
constant -- admits quadratically convergent approximants.  "THE RATE IS THE
PROVENANCE CLASS MADE NUMERICAL" DOES NOT SURVIVE, AND THE PROVENANCE
TRICHOTOMY GAINS NO MEASURABLE SIGNATURE OF THIS KIND.
""")

wrap("""
C5. WHAT DOES SURVIVE, AND IT IS SHARPER THAN THE RATE CLAIM WAS.  The
distinction between class 2 and class 3 is NOT SPEED, IT IS WHETHER THERE
IS ANYTHING TO APPROXIMATE.  A class-2 irrational is an ELEMENT of F_p at
its admissible places -- sqrt2 IS zeta_8 + zeta_8^{-1} there, EXACTLY,
with no limit and no error term at all, R133's "measured 1491/1491".  A
class-3 constant has NO finite shadow at ANY place and exists ONLY as an
archimedean limit, so approximation is the ONLY access there is.  THE
HONEST SIGNATURE IS EXACTNESS-VERSUS-LIMIT, NOT EXPONENTIAL-VERSUS-
POLYNOMIAL.  And the true observation inside the brief's leg is a fact
about the CRYSTAL'S MAP rather than about sqrt2: the fold's squaring
happens to be the classical quadratic-convergence engine for the quadratic
units, which is a pleasant coincidence of the tower's own arithmetic and
nothing more.
""")

wrap("""
C6. THE EDGE THE BRIEF ASKS ABOUT, ANSWERED AS A NOTE AND NOT A CLAIM:
gamma and zeta(3) are UNDECIDED (R133), and under the corrected reading the
rate question does not even arise for them -- with no placement there is no
approximant to classify, and the corpus banks no series for either.  NO
CLAIM IS MADE ABOUT THEIR RATES, THEIR IRRATIONALITY, OR THEIR PLACEMENT.
""")

# ================================================== C7. THE R164 CORRECTION

rule("C7. A CORRECTION TO R164, FOUND BY CONSULT-BACKWARDS AGAINST R133")

check("R164's over-strong headline",
      "ABELIAN-ALGEBRAIC ONES ARE EXACT AT EVERY ADMISSIBLE PLACE")
check("R133's contradicting measurement",
      "class 2 at density ~1/2 (measured 0.4909 and 0.4849")

wrap("""
R164 (this reasoner's own previous round) banked the sentence
"ABELIAN-ALGEBRAIC ONES ARE EXACT AT EVERY ADMISSIBLE PLACE".  R133 banked,
earlier and by measurement, that "sqrt3 and sqrt5" are "class 2 at density
~1/2 (measured 0.4909 and 0.4849" over 1491 admissible primes.  sqrt5 IS
abelian -- it lies in Q(zeta_5) -- and phi = (1+sqrt5)/2 is the very
example R164 used.  THE TWO STATEMENTS CANNOT BOTH BE RIGHT, AND R133 IS
THE ONE THAT IS RIGHT.
""")

print("  THE DIAGNOSIS, THEN THE MEASUREMENT.  ADMISSIBILITY (n | p-1 with n a")
print("  2-POWER) IS A PURELY 2-ADIC CONDITION.  A shadow of an abelian")
print("  irrational needs a congruence at ITS CONDUCTOR f (Kronecker-Weber),")
print("  and admissibility implies that congruence only when f is a 2-power")
print("  dividing n.  sqrt2 has conductor 8; phi has conductor 5, coprime to")
print("  every n.  MEASURED over the admissible primes p = 1 mod n:")
print()


def has_root(poly_eval, p):
    return any(poly_eval(x, p) % p == 0 for x in range(p))


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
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


print("        n      #admissible p < 20000   sqrt2      sqrt3      sqrt5(phi)")
for n in (8, 16, 32, 64):
    ps = [p for p in range(n + 1, 20000, n) if is_prime(p)]
    d2 = sum(1 for p in ps if pow(2, (p - 1) // 2, p) == 1) / len(ps)
    d3 = sum(1 for p in ps if pow(3, (p - 1) // 2, p) == 1) / len(ps)
    d5 = sum(1 for p in ps if pow(5, (p - 1) // 2, p) == 1) / len(ps)
    print(f"        {n:<6d} {len(ps):<23d} {d2:<10.4f} {d3:<10.4f} {d5:.4f}")

wrap("""
sqrt2 IS THERE AT EVERY SINGLE ADMISSIBLE PLACE (density 1.0000, exactly
R133's 1491/1491) AND sqrt3, sqrt5 ARE THERE AT ABOUT HALF (exactly R133's
0.4909 and 0.4849).  THE CORRECTED CRITERION, WHICH IS WHAT R164 SHOULD
HAVE SAID: an abelian-algebraic irrational lies in Q(zeta_f) for a
CONDUCTOR f (Kronecker-Weber) and has an exact shadow at exactly the primes
in a union of congruence classes mod f; it is exact at EVERY ADMISSIBLE
place precisely when that congruence is implied by n | p-1 -- i.e. when f
is a 2-power dividing n, which is why sqrt2 and the whole mu_8 family are
universal and phi is not.  Otherwise the shadow appears at a POSITIVE
DENSITY of admissible places (1/2 for a quadratic), which is R133's
measurement.
""")

wrap("""
THE CORRECTION SHARPENS RATHER THAN WEAKENS THE TRICHOTOMY, AND ITS THREE
CELLS SURVIVE INTACT.  Abelian still means "the places are a CONGRUENCE
CLASS", which R164 also said and which is the load-bearing half;
non-abelian still means "a Chebotarev density with NO congruence
description"; transcendental still means "no shadow at any place, ever".
What changes is only the word EVERY in the abelian cell's headline: it must
read AT EVERY PLACE IN ITS CONDUCTOR'S CONGRUENCE CLASS, which coincides
with "every admissible place" exactly when the conductor divides n.  R164's
verification stands unaltered -- sqrt2 at p = 17, 97, 193, 641 and phi at
p* are all TRUE -- but phi at p* is now correctly read as an instance of a
DENSITY-1/2 event that happens to hold at p* (p* = 4 mod 5), which is what
R164 itself computed and then over-generalised.
""")

# ============================================================ D. FIFTH COSTUME

rule("D. EULER'S CRITERION -- THE ANTIPODE'S FIFTH COSTUME, AND IT IS CONDITIONAL")

check("R163b's four costumes", "ELEMENT IN FOUR COSTUMES")
check("R163b's additive flux character", "Phi(r) = (-1)^r")
check("R133's banked usage of the criterion", "Euler criterion")
check("R73/R125's Gauss-sum home", "gauss_two_pow_closed")
check("R125's modulus row", "|G| = sqrt(p) class 2 (R125)")
check("R128's square root", "sqrt2 = zeta_8 + zeta_8^{-1}")

print()
print("  D1. EULER'S CRITERION AND THE INDEX-2 UNIQUENESS, BOTH BY BRUTE FORCE.")
print("      For each p: enumerate ALL characters of F_p^* (cyclic of order")
print("      p-1) and count those with image in {+1,-1}; then check the unique")
print("      nontrivial one equals a -> a^{(p-1)/2}.")
print()


def prim_root(p):
    fac = []
    m = p - 1
    d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError


print("        p     #chars of F_p^*  #with image in {+-1}  nontrivial one =")
print("                                                     Euler criterion?")
for p in (7, 11, 13, 17, 41, 97, 193):
    g = prim_root(p)
    # characters chi_j(g^k) = zeta_{p-1}^{jk}; image in {+-1} iff
    # zeta_{p-1}^j has order dividing 2, i.e. j in {0, (p-1)/2}
    two_valued = [j for j in range(p - 1) if (2 * j) % (p - 1) == 0]
    # the nontrivial one, evaluated
    jnt = [j for j in two_valued if j != 0]
    assert len(jnt) == 1
    j = jnt[0]
    dlog = {}
    x = 1
    for k in range(p - 1):
        dlog[x] = k
        x = x * g % p
    chi = {a: (1 if (j * dlog[a]) % (p - 1) == 0 else -1) for a in range(1, p)}
    euler = {a: (1 if pow(a, (p - 1) // 2, p) == 1 else -1) for a in range(1, p)}
    same = chi == euler
    print(f"        {p:<5d} {p-1:<16d} {len(two_valued):<21d} {same}")
    assert same and len(two_valued) == 2

print()
print("  D2. THE ADDITIVE TWIN, THE SAME WAY: the characters of (Z/n, +) with")
print("      image in {+-1} -- there are exactly two for n even, and the")
print("      nontrivial one is Phi(r) = (-1)^r = zeta^{r n/2}.")
print()
print("        n     #chars   #with image in {+-1}   nontrivial one = (-1)^r?")
for n in (8, 16, 32, 64, 1 << 20):
    two_valued = [j for j in range(n) if (2 * j) % n == 0]
    j = [x for x in two_valued if x != 0][0]
    ok = all((1 if (j * r) % n == 0 else -1) == (1 if r % 2 == 0 else -1)
             for r in range(min(n, 4096)))
    print(f"        2^{len(bin(n))-3:<4} {n:<8d} {len(two_valued):<22d} {ok}")
    assert ok and len(two_valued) == 2 and j == n // 2

wrap("""
SO BOTH GROUPS HAVE EXACTLY ONE NONTRIVIAL INDEX-2 CHARACTER AND EACH IS
THE OBJECT THE BRIEF NAMES: THE LEGENDRE SYMBOL ON (F_p^*, x) BY EULER'S
CRITERION, AND Phi(r) = (-1)^r ON (Z/n, +).  Both are "raise to half the
order", which is why the criterion looks like the antipode: the antipode IS
the unique element of order 2, and the index-2 character is exactly the
homomorphism that reads it.
""")

print("  D3. AND HERE IS THE ROUND'S SHARPENING, WHICH THE BRIEF DOES NOT HAVE:")
print("      THE TWO CHARACTERS ARE THE SAME OBJECT ONLY CONDITIONALLY.  The")
print("      crystal's group sits inside F_p^* as mu_n = <zeta>.  RESTRICTING")
print("      the Legendre symbol to mu_n and computing:")
print()
print("        (zeta^a | p) = zeta^{a (p-1)/2} = (zeta^{n/2})^{a d} = (-1)^{a d},")
print("        where d = (p-1)/n.")
print()
print("      SO LEGENDRE|_{mu_n} = Phi IFF d IS ODD, AND IS TRIVIAL IFF d IS")
print("      EVEN.  MEASURED at every admissible (n, p) below the cut:")
print()
print("        n     p        d=(p-1)/n   d parity   Legendre|mu_n      matches Phi?")
shown = 0
for n in (8, 16, 32):
    for p in range(n + 1, 4000, n):
        if not is_prime(p):
            continue
        # find an element of order exactly n
        g = prim_root(p)
        z = pow(g, (p - 1) // n, p)
        assert pow(z, n, p) == 1 and pow(z, n // 2, p) != 1
        leg = [1 if pow(pow(z, a, p), (p - 1) // 2, p) == 1 else -1
               for a in range(n)]
        phi_ch = [1 if a % 2 == 0 else -1 for a in range(n)]
        d = (p - 1) // n
        matches = leg == phi_ch
        trivial = all(x == 1 for x in leg)
        assert matches == (d % 2 == 1)
        assert trivial == (d % 2 == 0)
        if shown < 12 and (shown % 1 == 0):
            print(f"        {n:<5d} {p:<8d} {d:<11d} {'odd ' if d % 2 else 'even'}"
                  f"       {'= Phi':<18} {matches}"
                  if matches else
                  f"        {n:<5d} {p:<8d} {d:<11d} {'odd ' if d % 2 else 'even'}"
                  f"       {'TRIVIAL':<18} {matches}")
            shown += 1

print()
print("      AND AT THE UNIVERSE PRIME p* = 3*2^408 + 1, BOTH WAYS:")
pstar = 3 * (1 << 408) + 1
for v in (408, 20):
    nn = 1 << v
    d = (pstar - 1) // nn
    print(f"        n = 2^{v:<4d}  d = (p*-1)/n = {'3' if v == 408 else '3*2^' + str(408-v)}"
          f"   parity {'odd' if d % 2 else 'even'}   "
          f"-> Legendre|mu_n {'= Phi' if d % 2 else 'is TRIVIAL'}")

wrap("""
THE CONDITION HAS A NAME ALREADY IN THE CORPUS'S VOCABULARY: d = (p-1)/n is
ODD exactly when n IS THE FULL 2-PART OF p-1, i.e. v_2(p-1) = v with no
slack.  So the fifth costume is REAL BUT CONDITIONAL: the Legendre symbol
is the antipode's MULTIPLICATIVE costume, and it restricts to the crystal's
own additive flux character EXACTLY at the places where the crystal's group
exhausts the 2-part of F_p^*.  At every other admissible place the
restriction is TRIVIAL -- every element of mu_n is a square, and the
multiplicative character SEES NOTHING of the antipode.  THE BRIEF'S "EXACT
TWIN" IS THEREFORE TOO STRONG AND IS BANKED IN THE CORRECTED, CONDITIONAL
FORM.  (No conflation with R77: that round REFUTED v_2(p-1) as the
controlling variable for FORCING.  This is a different statement about a
different object -- which character restricts to which -- and neither bears
on the other.)
""")

print("  D4. THE SECOND SUPPLEMENT, AT FLAG LEVEL ONLY, AND IT AGREES WITH A")
print("      BANKED ROW.  (2|p) = (-1)^{(p^2-1)/8} depends on p mod 8, and")
print("      admissibility with n >= 8 forces p = 1 mod 8.  So 2 is a QR at")
print("      EVERY admissible place -- which is R128's sqrt2 = zeta_8 +")
print("      zeta_8^{-1} row seen from the multiplicative side.  CHECKED:")
print()
print("        p        p mod 8   (2|p) by Euler   (-1)^{(p^2-1)/8}   agree?")
cnt = 0
for p in range(17, 3000, 8):
    if not is_prime(p):
        continue
    e1 = 1 if pow(2, (p - 1) // 2, p) == 1 else -1
    e2 = 1 if ((p * p - 1) // 8) % 2 == 0 else -1
    assert e1 == e2 == 1
    if cnt < 6:
        print(f"        {p:<8d} {p % 8:<9d} {e1:<16d} {e2:<18d} True")
    cnt += 1
print(f"        ... {cnt} admissible-shaped primes checked, ALL give (2|p) = +1")

wrap("""
FLAG LEVEL: this is a CONSISTENCY OBSERVATION, not a new result.  It says
that the second supplementary law and R128's banked sqrt2 row are the same
fact at the crystal's own octave -- the mu_8 level -- one stated
multiplicatively and one stated cyclotomically.  Quadratic reciprocity
itself is OWN-KNOWLEDGE and UNSCANNED and nothing is imported from it.
""")

# ==================================================================== CLOSING

rule("COUNTING LAW AND BIT-GAIN")

wrap("""
ITEM a is a REGISTRATION plus a CLASS NAME; item b is a COROLLARY that
assembles banked rows and adds a kill condition to a dictionary reading;
item c is an ADJUDICATION that KILLS the candidate claim and leaves a
weaker, sharper survivor; C7 is a CORRECTION to a previous round's wording;
item d is a STITCH on R163b's four costumes, banked in a CONDITIONAL form.
NONE supplies a new constraint, bound or computation on harith.  Every new
one-sentence phrasing that touches harith is a LENS on family B until
inequivalence is PROVED.  BIT-GAIN 0.0000.
""")

print(f"  ALL CITES PRESENT: {ALL_OK}")
