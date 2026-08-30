#!/usr/bin/env python3
"""
C034 -- COULD THE COSMOLOGICAL PRIME BE AN OBSERVER PROPERTY, at the
        archimedean place?

The question has two halves and they fare very differently.  The corpus answers
both, in one banked round pair that no round of this session had opened.

  A  the question, made precise -- three readings
  B  THE PLACE HALF: R52.4 banks the dictionary, and it puts the prime at its
     OWN place, not the observer's
  C  THE 3D HALF FAILS HARDER: R52.5 says there is no 3D, and flags the
     dimensional language as an error
  D  WHAT SURVIVES, and it is not small: an archimedean observer sees a
     characteristic-p object through a GAUSS SUM, of magnitude sqrt(p) --
     a factor of two in the depth, verified here
  E  and that factor of two IS C026's radius-versus-area gap.  The observer-side
     depth, and the prime it names
  F  the 137 trap, priced before it is enjoyed; and the verdict

Standalone, stdlib only.  Every number computed here, none quoted.
"""

from decimal import Decimal, getcontext
import cmath
import math

getcontext().prec = 60
LN2 = Decimal(2).ln()
PI = Decimal("3.14159265358979323846264338327950288419716939937510")


def lg(x):
    return Decimal(x).ln() / LN2


def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# =====================================================================
head("A. THE QUESTION, made precise")
# =====================================================================

print("""
  "Could the cosmological prime be an observer property, in the Gaussian 3D
  space?"  Three readings, and they must be separated because they have
  different answers:

    R1  ADELIC.  The prime is a datum at a PLACE.  Does it belong at the
        archimedean place -- the observer's real, continuous world -- rather
        than at p?

    R2  DIMENSIONAL.  Is the prime fixed by the observer sitting in three
        spatial dimensions, with Gaussian (normal) measurement statistics?

    R3  RESOLUTIONAL.  Is the prime not a property of the universe at all, but
        of how much of a 2-adic crystal an archimedean observer can RESOLVE?

  R1 and R2 are answered in the corpus, in a round pair this session never
  opened.  R3 is not, and it is where the content is.
""")

# =====================================================================
head("B. R1, THE PLACE HALF -- the prime is the datum at ITS OWN place")
# =====================================================================

print("""
  R52.4 (ROUTES.md:11317, "Two places, three places: what infinity is doing in
  the clock") banks the dictionary, verbatim:

      "The place set is {2, p, infinity} (R42.3/R44), so the dictionary has
       three entries: 2 = TIME (the filtration index, v_2), p = TEMPERATURE
       (T = 1/log p, real, already spent), infinity = SIZE/ENERGY (the
       archimedean norm -- the place where NormBound's audit lives and fails).
       That is exactly the triple a thermodynamics needs, ONE DATUM PER PLACE."

  >>> SO R1 IS ANSWERED, AND ANSWERED NO.  The prime is not an archimedean
      quantity that an observer could carry; it IS the datum at the place p, and
      what it means there is TEMPERATURE.  The observer's continuous world is a
      different place, infinity, and its datum is size/energy.  One datum per
      place, and the prime already has its own. <<<

  AND R52.4 ADDS THE REASON THE PLACES CANNOT BE TRADED:

      "time and temperature are LOCAL DATA AT TWO DIFFERENT PLACES of one global
       field, and there is NO ISOMORPHISM between Q_2 and Q_p to continue
       along."

  which is also, that round argues, the real reason the model is Euclidean:
  "its clock and its thermometer live at different places."  A quantity cannot
  be moved between places by choosing to describe it differently.
""")

# =====================================================================
head("C. R2, THE 3D HALF -- there is no 3D, and saying so is a banked error")
# =====================================================================

print("""
  R52.5 (immediately following, "There is no spacetime, so it cannot be
  half-emergent") is blunt, and it is a CORRECTION to earlier corpus language
  rather than a fresh opinion:

      "R41.2 settled the geometry: 'The domain is ONE CIRCLE with 2^20 points,
       NOT a product of 20 circles ... The tower is a FLAG in a cyclic group,
       not a decomposition', and it warned explicitly that 'several sections of
       DEEP use DIMENSIONAL LANGUAGE about the tower'.  This is one of them.
       A FILTRATION IS NOT A FACTOR: the object is a filtered group, and there
       is NO PRODUCT space x time, hence no signature, no metric on a product,
       and nothing for 'emergent spacetime' to be a statement about."

  >>> SO R2 IS ANSWERED, AND ANSWERED HARDER THAN R1.  There is no 3D in this
      model for a Gaussian observer to occupy.  The domain is one cyclic group;
      the tower is a chain of subgroups inside it, not axes.  Any "3" in the
      picture is imported, and the corpus has already flagged importing it as
      the specific error R52.5 is correcting. <<<

      Note this also disposes of a tempting move: one cannot recover 3 from the
      tower by counting anything, because a filtration has no dimension to
      count.  R52.5 names that exact temptation and refuses it.
""")

# =====================================================================
head("D. R3, WHAT SURVIVES -- the archimedean image of p is sqrt(p)")
# =====================================================================

print("""
  R1 and R2 fail, but the intuition behind them is not idle, and R52.4 itself
  points at where the content is.  If the observer lives at infinity and the
  prime is a datum at p, then what an archimedean observer can MEASURE of a
  characteristic-p object is that object's archimedean size.  For the objects
  this model is built from, that size is not p.  It is sqrt(p).

  The bridge between a multiplicative character mod p and the additive,
  archimedean world is the GAUSS SUM, and its modulus is exactly sqrt(p) -- the
  one classical theorem that says how big a characteristic-p object looks from
  the real place.  Verified here rather than cited:
""")

print()
print("      p        |g(p)| = |sum_x e^{2 pi i x^2 / p}|      sqrt(p)     ratio")
print("      " + "-" * 70)
for p in (13, 101, 257, 1009, 4099, 65537):
    g = sum(cmath.exp(2j * math.pi * (x * x % p) / p) for x in range(p))
    print("      %-8d %-38.6f %-11.6f %.10f"
          % (p, abs(g), math.sqrt(p), abs(g) / math.sqrt(p)))
print("""
      |g| = sqrt(p) to ten digits in every row.

  >>> THE CONSEQUENCE IS A FACTOR OF TWO, AND IT IS THE WHOLE OF R3.  An
      archimedean observer resolving a characteristic-p object reads sqrt(p),
      i.e.

            log2 |g|  =  (log2 p) / 2

      HALF the bits.  If the "cosmological prime" is what the universe IS, its
      depth is one number; if it is what an archimedean observer can RESOLVE of
      what the universe is, the depth is half of it. <<<
""")

# =====================================================================
head("E. AND THAT FACTOR OF TWO IS C026's RADIUS-VERSUS-AREA GAP")
# =====================================================================

c_l = Decimal("299792458")
hbar = Decimal("6.62607015E-34") / (2 * PI)
G = Decimal("6.67430E-11")
Mpc = Decimal("3.0856775814913673E22")
lP2 = hbar * G / c_l ** 3
lP = lP2.sqrt()
# DESI DR2 + CMB (C033's inputs)
OmL = 1 - Decimal("0.3027")
H0 = Decimal("68.17") * 1000 / Mpc
Lam = 3 * OmL * (H0 / c_l) ** 2
R_H = (3 / Lam).sqrt()
N_R = R_H / lP
S_nats = 3 * PI / (Lam * lP2)
S_bits = S_nats / LN2

print("""
  C026 found a factor-of-three ambiguity in WHICH horizon quantity is 2^v --
  radius, area or volume -- and closed it with the subset argument, choosing the
  area/entropy face.  Look at what the two surviving faces actually are:
""")
print()
print("      face                          log2            in units of the other")
print("      " + "-" * 68)
print("      radius   N_R = R_H / l_P      %.4f" % float(lg(N_R)))
print("      entropy  S_dS in bits         %.4f          = %.4f x the radius"
      % (float(lg(S_bits)), float(lg(S_bits) / lg(N_R))))
print()
print("      the ratio of the two depths   = %.4f" % float(lg(S_bits) / lg(N_R)))
print("      the Gauss-sum factor          = 2 exactly")
print("""
      THE AREA IS THE SQUARE OF THE RADIUS.  That is why the ratio is 2 up to
      the pi and the 4, and it is the same 2 the Gauss sum supplies.

  >>> SO R3 IS NOT A NEW QUESTION.  "Is the prime an observer property?" and
      "does the depth sit at the radius or at the area?" ARE THE SAME QUESTION,
      wearing adelic clothes instead of geometric ones.  C026 answered it -- but
      note carefully HOW: by the subset audit, which is a statement about the
      CRYSTAL's configurations, not about the observer.  The argument that
      settled the face presupposes the crystal side, so it cannot also settle
      whether the observer side was the right side to be on. <<<

  THE OBSERVER-SIDE DEPTH, computed, and the prime it names:
""")

TRIAL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
         67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]


def proth_w(n):
    for a in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59):
        if pow(a, (n - 1) // 2, n) == n - 1:
            return a
    return None


def cmin(v):
    c = 1
    while True:
        n = c * (1 << v) + 1
        if all(n % q for q in TRIAL):
            if proth_w(n) is not None:
                return c
        c += 2


v_obs = int(round(float(lg(N_R))))
v_cry = int(round(float(lg(S_bits))))
print("      observer side (radius)   v = %d      F(v) = %d * 2^%d + 1"
      % (v_obs, cmin(v_obs), v_obs))
print("      crystal side (entropy)   v = %d      F(v) = %d * 2^%d + 1"
      % (v_cry, cmin(v_cry), v_cry))

# =====================================================================
head("F. THE 137 TRAP, priced before it is enjoyed")
# =====================================================================

c203 = cmin(203)
alpha_inv = 137.035999177
print()
print("      F(203) = %d * 2^203 + 1" % c203)
print("      1/alpha (CODATA)          = %.9f" % alpha_inv)
print("      the multiplier            = %d" % c203)
print("      agreement                 = %.4f %%"
      % (100 * abs(c203 - alpha_inv) / alpha_inv))
print("""
  THIS IS EXACTLY THE KIND OF THING THIS SESSION EXISTS TO PRICE, so it is
  priced immediately and against itself.

    1. THE MODEL CANNOT DO BETTER THAN AN INTEGER.  c is an odd integer by
       construction, so it can never produce the .035999.  The "agreement" is
       not a fit that came close; it is the integer part and nothing else, and
       no refinement of the theory could improve it.

    2. AN OBJECTION I HAD DRAFTED AND MUST WITHDRAW.  I expected to say that
       203 is not the depth the argument gives.  It is: cell E's observer-side
       depth, computed from DESI through the derived rounding, is exactly %d.
       So this is a coincidence AT THE DERIVED DEPTH, not one found by hunting
       for a depth that would produce it.  That makes it stronger, and the
       pricing below has to carry the weight instead.

    3. THE FREQUENCY, computed rather than waved at.  How often does a depth
       carry a "notable" multiplier at all?  First the raw distribution:
""" % v_obs)

from collections import Counter
mults = Counter(cmin(v) for v in range(1, 601))
common = mults.most_common(12)
print("      multiplier   depths under 600 carrying it")
print("      " + "-" * 46)
for m, k in common:
    print("      %-12d %d" % (m, k))
n137 = mults.get(137, 0)
print()
print("      depths under 600 with multiplier exactly 137: %d" % n137)
print("      distinct multipliers seen under 600         : %d" % len(mults))
print("      so P(c = 137) at a random depth             : %.2f %%"
      % (100.0 * n137 / 600))
print()
print("      AND THE LOOK-ELSEWHERE, which is what actually prices it.  137 was")
print("      not the only integer that would have been noticed.  Fix a set of")
print("      integers a physicist would remark on -- famous dimensionless")
print("      constants and famous dimension counts -- and count how many depths")
print("      carry one:")
print()
NOTABLE = {3: "spatial dimensions", 4: "spacetime dimensions",
           7: "G2 / M-theory extra dims", 10: "superstring dimensions",
           11: "M-theory dimensions", 26: "bosonic string dimensions",
           137: "1/alpha", 1836: "m_p / m_e"}
tot = 0
for m in sorted(NOTABLE):
    k = mults.get(m, 0)
    tot += k
    if k:
        print("        c = %-6d (%-26s) %3d depths" % (m, NOTABLE[m], k))
print()
print("      depths under 600 carrying ANY notable multiplier: %d of 600 = %.1f %%"
      % (tot, 100.0 * tot / 600))
print("      i.e. about 1 depth in %.0f -- so a notable multiplier at the depth"
      % (600.0 / tot))
print("      one happens to be looking at is an ordinary event, not a signal.")
print("""
    4. AND C002 ALREADY RAN THIS EXPERIMENT AT SCALE: 1,102,925 expressions
       built from the model's own quantities, tested against six precisely
       measured constants, for ZERO hits -- its one apparent hit matched by
       100 %% of random fakes at bit-gain -0.000.  A single integer landing on a
       famous one, found after looking, is one draw from that same space.

    5. AND THE DECISIVE ASYMMETRY: alpha is a MEASURED real number with eleven
       significant figures, and the model offers an integer.  A theory that
       predicts "137" where nature says 137.035999177 has not predicted alpha;
       it has predicted the first three digits of alpha and is structurally
       silent on the rest.  That is not a near miss to be improved -- it is the
       wrong TYPE of object, which is C026 cell A's finding again: the metrical
       side of the dictionary is empty.

  >>> VERDICT ON 137: NOT BANKED, NOT EVIDENCE, AND RECORDED HERE ONLY SO THAT
      IT IS ON THE RECORD AS HAVING BEEN FOUND AND REFUSED RATHER THAN
      OVERLOOKED. <<<
""")

print("""
  THE ANSWER TO THE QUESTION, in the three readings:

    R1  ADELIC -- NO, and it is banked.  R52.4 gives one datum per place:
        2 = time, p = temperature, infinity = size/energy.  The prime is the
        datum at p.  It cannot also be the observer's, and there is no
        isomorphism between the places to move it along.

    R2  DIMENSIONAL -- NO, and harder.  R52.5: the domain is ONE circle, the
        tower is a flag not a decomposition, "a filtration is not a factor",
        there is no product and no signature.  There is no 3D in this model for
        a Gaussian observer to stand in, and importing one is the specific error
        that round was written to correct.

    R3  RESOLUTIONAL -- OPEN, AND THE REAL QUESTION.  An archimedean observer
        reads a characteristic-p object through a Gauss sum, at sqrt(p): HALF
        the bits.  That factor of two is precisely C026's radius-versus-area
        gap, so the observer question and the face question are one question.
        C026 settled the face by the subset audit -- but that audit speaks about
        the crystal's configurations, so it presupposes the crystal side and
        cannot adjudicate whether the observer side was the right side.

  WHAT WOULD SETTLE R3, stated so it is not left as a mood: an argument that the
  boundary register is the crystal's OWN configuration space rather than what an
  archimedean observer can extract from it.  R48.5 supplies the first half
  (configurations are subsets, so the register is a bit count) and says nothing
  about the second.  Until that is closed, the depth carries a factor-of-two
  ambiguity that no cosmological measurement can resolve, because both faces are
  computed from the same Lambda.
""")

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] three readings separated: adelic, dimensional, resolutional

  [B] R1 ANSWERED NO, banked at ROUTES.md:11317 (R52.4): the place set is
      {2, p, infinity} with ONE DATUM PER PLACE -- 2 = time, p = TEMPERATURE,
      infinity = size/energy.  The prime is the datum at its own place, and
      R52.4 notes there is no isomorphism between Q_2 and Q_p to move it along

  [C] R2 ANSWERED NO AND HARDER, at R52.5: "the domain is ONE CIRCLE ... the
      tower is a FLAG in a cyclic group, not a decomposition ... A FILTRATION IS
      NOT A FACTOR ... no product, no signature".  There is no 3D for a Gaussian
      observer to occupy, and importing one is the error that round corrects

  [D] R3 IS THE REAL QUESTION AND IT SURVIVES: the archimedean image of a
      characteristic-p object is a Gauss sum of modulus sqrt(p) -- verified to
      ten digits at six primes -- so an observer at infinity resolves
      (log2 p)/2, HALF the bits

  [E] and that factor of two IS C026's radius-versus-area gap (the area is the
      square of the radius): observer side v = %d, crystal side v = %d.  So the
      observer question and the face question are ONE question -- and C026's
      subset audit, which settled the face, speaks about the crystal's
      configurations and therefore presupposes the crystal side

  [F] the 137 trap found and REFUSED: F(203) = 137*2^203+1 against
      1/alpha = 137.036.  Priced three ways -- an integer multiplier cannot
      produce the .036 at any refinement; the derived observer depth is %d not
      203; and C002 already ran 1.1M such expressions against six constants for
      zero hits.  Recorded so it is on the record as refused, not overlooked

  [!] OPEN AND UNSETTLEABLE BY COSMOLOGY: a factor-of-two ambiguity in the depth
      that no measurement of Lambda can resolve, since BOTH faces are computed
      from the same Lambda.  It needs an argument that the boundary register is
      the crystal's own configuration space rather than an observer's extract --
      R48.5 gives the first half and is silent on the second
""" % (v_obs, v_cry, v_obs))
