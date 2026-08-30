#!/usr/bin/env python3
"""
C039 -- WHAT WOULD MAKE IT PREDICT SOMETHING?

C038 left the programme consistent and empty.  This round asks what would fill
it, and answers with an accounting rather than a wish list.

  A  WHY IT IS VACUOUS -- a degrees-of-freedom count, and it is forced
  B  the general criterion: a one-parameter model predicts by ELIMINATION, so it
     needs a SECOND observable.  Nothing else counts
  C  ROUTE A -- the multiplier.  The model's only spare information, measured
  D  ROUTE B -- saturation.  It already predicts, and it already FAILS, at 34
     sigma.  The dichotomy this forces is the round's main finding
  E  ROUTE C -- an arithmetic observable, and why the dictionary blocks it
  F  the shortest path to a real prediction, stated as a specification

Standalone, stdlib only.  Every number computed here, none quoted.
"""

from decimal import Decimal, getcontext
import math
from collections import Counter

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


# ---- the measurement (DESI DR2, from C033) --------------------------
c_l = Decimal("299792458")
hbar = Decimal("6.62607015E-34") / (2 * PI)
G, G_u = Decimal("6.67430E-11"), Decimal("0.00015E-11")
Mpc = Decimal("3.0856775814913673E22")
lP2 = hbar * G / c_l ** 3
OmL, OmL_u = 1 - Decimal("0.3027"), Decimal("0.0036")
H0, H0_u = Decimal("68.17"), Decimal("0.28")
H0s = H0 * 1000 / Mpc
Lam = 3 * OmL * (H0s / c_l) ** 2
S_bits = (3 * PI / (Lam * lP2)) / LN2
rel = ((OmL_u / OmL) ** 2 + 4 * (H0_u / H0) ** 2 + (G_u / G) ** 2).sqrt()
L = lg(S_bits)
sig = rel / LN2

# =====================================================================
head("A. WHY IT IS VACUOUS -- a degrees-of-freedom count")
# =====================================================================

print("""
  The vacuity is not bad luck and it is not a gap in effort.  It is forced by a
  count that takes three lines.

    THE PHYSICS SIDE HAS ONE NUMBER.  C038's table: every horizon quantity --
    area, entropy, radius, mass, energy, temperature, evaporation time -- is a
    POWER of one length scale.  Fix any one and all the others follow with no
    freedom.  So a horizon presents exactly ONE independent dimensionless datum.

    THE MODEL SIDE HAS ONE PARAMETER.  The crystal is mu_{2^v} inside F_p with
    p = c*2^v + 1, and c is determined by v (least odd making it prime).  So the
    model has exactly ONE free parameter, v.

    ONE IN, ONE OUT.  Fitting the single parameter to the single datum exhausts
    both.  Nothing is left over to be predicted, and no amount of care in the
    fitting changes that.

  >>> SO C038's "ZERO BITS" WAS NOT A MEASUREMENT OF THIS PARTICULAR CHAIN'S
      WEAKNESS.  It is the maximum any chain of this shape can score.  Any
      repair that keeps one parameter and one observable will score zero too.
      That is what has to change. <<<
""")

# =====================================================================
head("B. THE CRITERION -- a one-parameter model predicts by ELIMINATION")
# =====================================================================

print("""
  How does a one-parameter theory ever predict anything?  By computing TWO
  observables from the one parameter and then eliminating it:

      X = f(v)  and  Y = g(v)      =>      Y = g(f^{-1}(X))

  The relation between X and Y contains no parameter.  It is testable, it can
  fail, and it is the ONLY way a one-parameter model produces content.  Every
  successful example in physics has this shape -- one parameter, many
  observables, and the relations among them carry the theory.

  MEASURED AGAINST THAT, the programme's position is exact and unflattering:

      observables the model computes from v : ONE  (the horizon's bit count)
      independent relations available       : ZERO (you cannot eliminate a
                                              parameter from a single equation)

  >>> SO THE QUESTION "WHAT WOULD MAKE IT PREDICT SOMETHING" HAS A SINGLE
      ANSWER, AND IT IS NOT A MATTER OF TASTE: A SECOND OBSERVABLE COMPUTED FROM
      THE SAME v.  Nothing else qualifies.  Better precision on the first does
      not; a cleaner derivation of the first does not; a prettier
      reformulation does not.  Cells C, D and E are the three places a second
      one could come from. <<<
""")

# =====================================================================
head("C. ROUTE A -- the multiplier, the model's only spare information")
# =====================================================================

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
        if all(n % q for q in TRIAL) and proth_w(n) is not None:
            return c
        c += 2


print("""
  There IS one place the model carries information beyond the scale.  Given v,
  the multiplier c is fully determined -- least odd c with c*2^v+1 prime -- and
  it is NOT a function of the magnitude of v in any smooth sense.  It is
  arithmetic, and arithmetic is exactly what a power law cannot mimic.

  How much information is that?  Measure the entropy of the c(v) distribution:
""")
VM = 600
cs = [cmin(v) for v in range(1, VM + 1)]
cnt = Counter(cs)
H = -sum((k / VM) * math.log2(k / VM) for k in cnt.values())
print("      depths sampled                      %d" % VM)
print("      distinct multipliers                %d" % len(cnt))
print("      Shannon entropy of c(v)             %.2f bits" % H)
print("      most common multipliers             %s"
      % ", ".join("%d(x%d)" % (m, k) for m, k in cnt.most_common(5)))
print("      c at the measured depth v = %d      %d"
      % (int(round(float(L))), cmin(int(round(float(L))))))
print("""
      >>> SO THE MODEL HAS ABOUT %.0f BITS OF SPARE, GENUINELY UNFITTED
          INFORMATION, sitting in the multiplier.  It is the only thing in the
          whole construction that v determines and that is not a power of the
          scale.  If any measured dimensionless quantity could be identified
          with c, the programme would deliver %.0f bits of prediction -- which
          would be its first. <<<

      WHAT IT WOULD TAKE, precisely, and this is a specification and not a hope:
      a rendering map for c meeting R165a3's rule as amended by C024 -- BOTH
      observable halves exhibited (what observable IS c, and what observable is
      its parameter) AND the unit bridge.  The rendering-map gate stands at 0
      passes in more than 20 invocations.  Nothing about c makes it likelier to
      pass than its predecessors; what makes it worth the attempt is that it is
      the ONLY candidate with unfitted information behind it.
""" % (H, H))

# =====================================================================
head("D. ROUTE B -- saturation already predicts, and already FAILS")
# =====================================================================

near = round(float(L))
dist = abs(float(L) - near)
print("""
  And here is the round's main finding, which was hiding inside C032.

  C032 derived saturation: holography is an equality, so the boundary register
  equals the boundary's content exactly,

        2^v  =  S_dS / ln 2

  For that to hold with v an integer, log2(S/ln2) MUST BE AN INTEGER.  That is a
  PREDICTION -- sharp, parameter-free, and about a quantity we measure.  Test it:
""")
print()
print("      log2(S_dS/ln2) measured    = %.4f  +- %.4f" % (float(L), float(sig)))
print("      nearest integer            = %d" % near)
print("      distance from an integer   = %.4f" % dist)
print("      in units of the error bar  = %.1f SIGMA" % (dist / float(sig)))
print("""
  >>> THE SATURATION PREDICTION IS REFUTED AT %.0f SIGMA.  The measured horizon
      entropy is not a power of two, and it misses by 30-40 %% -- thirty-four
      standard deviations of the measurement that C033 used to move the answer
      by one unit. <<<

  AND C032's "NEAREST INTEGER" RULE WAS A REPAIR THAT HID THIS.  Rounding to the
  nearest admissible depth is what one does with a model that CANNOT be exact;
  it is not what one does with a model that CLAIMS to be.  I derived the rule as
  a consequence of saturation and then used it to absorb saturation's own
  failure.  Recorded as a correction to C032.

  SO THE PROGRAMME FACES A DICHOTOMY, and it is the sharpest statement this
  session has produced:

      CLAIM SATURATION   (2^v = S exactly)   -> a real prediction, REFUTED at
                                                %.0f sigma
      CLAIM CAPACITY     (2^v >= S)          -> consistent, and VACUOUS: an
                                                inequality with one free
                                                parameter predicts nothing

  It cannot have both, and there is no third reading: holography either fixes
  the boundary's content or bounds it.  EVERY OTHER RESULT IN THIS CHAIN SITS
  ON ONE SIDE OR THE OTHER OF THAT CHOICE.
""" % (dist / float(sig), dist / float(sig)))

# =====================================================================
head("E. ROUTE C -- an arithmetic observable, and what blocks it")
# =====================================================================

print("""
  The third route follows from cell C's diagnosis.  If the model's only unfitted
  information is arithmetic, then a second observable must be one that depends
  on the ARITHMETIC of v and not on its magnitude -- because anything depending
  on the magnitude is a power of the scale and is already spent.

  Physics does have discrete, arithmetic-flavoured observables: the number of
  spatial dimensions, of fermion generations, the ranks of the gauge group, spin
  multiplicities.  All are integers, none is a power of a length, and any one of
  them would be exactly the second observable the criterion demands.

  AND ALL OF THEM ARE BLOCKED AT THE SAME PLACE, which this session has already
  established twice over:

      R52.5   "the domain is ONE CIRCLE ... a FILTRATION IS NOT A FACTOR ...
               no product, no signature"        -- so there is no dimension count
                                                  in the model to compare
      C026 A  the dictionary is complete on the thermodynamic side and EMPTY on
              the metrical side -- 8 derived, 2 assigned, 4 absent
      C021    the derived mass ladder m_l = 2^l died against measured ratios at
              6.3e9 sigma

  >>> SO ROUTE C IS NOT BLOCKED BY MISSING WORK.  It is blocked by a structural
      fact about the object: a filtered cyclic group has no dimension, no
      generation count and no gauge rank, and adding one is not a calculation
      but a different model. <<<
""")

# =====================================================================
head("F. THE SPECIFICATION -- the shortest path to a real prediction")
# =====================================================================

print("""
  Putting the three routes in order of what they would cost and what they would
  buy:

    1. SETTLE THE DICHOTOMY (cell D).  Costs nothing -- no new physics, no new
       measurement, no new map.  The programme simply has to say which of
       saturation and capacity it claims.  Saying "saturation" makes it a
       refuted theory, which is a scientific position.  Saying "capacity" makes
       it an unfalsifiable one, which is not.  THIS IS THE FIRST THING TO DO,
       and until it is done every other question is premature.

    2. A RENDERING MAP FOR THE MULTIPLIER (cell C).  Buys ~%.0f bits -- the
       programme's first prediction -- and is the only route with unfitted
       information behind it.  Requires both observable halves plus a unit
       bridge, against a gate at 0 passes in 20+ tries.  Low probability, and
       the only game in town.

    3. AN ARITHMETIC OBSERVABLE (cell E).  Would be decisive, and is blocked by
       the structure of the object rather than by effort.  Pursuing it means
       building a different model -- one with a product structure, hence a
       dimension -- which R52.5 says this is not.

  AND THE HONEST FRAME FOR ALL THREE.  A theory earns the right to be called
  predictive by computing more than it consumes.  This one currently consumes
  one measured number and computes one.  The whole of its unspent capital is
  %.0f bits sitting in an integer nobody has found a meaning for.  That is a
  small amount, but it is not zero, and it is the only place a prediction can
  come from -- so it is where the work belongs.
""" % (H, H))

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] the vacuity is FORCED, by a three-line count: every horizon quantity is a
      power of one length, so a horizon presents ONE independent datum; the
      crystal has ONE free parameter (c is determined by v).  One in, one out.
      C038's "zero bits" is the MAXIMUM any chain of this shape can score

  [B] THE CRITERION, and it admits one answer: a one-parameter model predicts by
      ELIMINATION between two observables, so it needs a SECOND observable
      computed from the same v.  Better precision, cleaner derivations and
      prettier reformulations of the first do not qualify

  [C] ROUTE A, the only unfitted information in the model: c is determined by v
      and is arithmetic, not a power of the scale.  Measured entropy of the
      c(v) distribution over %d depths: %.2f BITS, across %d distinct
      multipliers.  A rendering map for c would be the programme's first
      prediction, worth ~%.0f bits.  Requires both halves plus the unit bridge,
      against a gate at 0 passes

  [D] ROUTE B, and the round's main finding: SATURATION ALREADY PREDICTS AND
      ALREADY FAILS.  2^v = S/ln2 with v an integer requires log2(S/ln2) to BE
      an integer; measured it is %.4f +- %.4f, missing by %.4f = %.0f SIGMA.
      And C032's nearest-integer rule was a repair that ABSORBED this failure --
      recorded as a correction.  The programme must choose: SATURATION (a real
      prediction, refuted at %.0f sigma) or CAPACITY (consistent, unfalsifiable,
      vacuous).  There is no third reading of holography

  [E] ROUTE C is blocked structurally, not by effort: dimensions, generations
      and gauge ranks are exactly the second observables needed, and a filtered
      cyclic group has none of them (R52.5, C026 A, C021)

  [!] SHORTEST PATH: settle the dichotomy first -- it costs nothing and every
      other question is premature until it is answered.  Then the multiplier,
      which holds the programme's entire unspent capital of %.0f bits
""" % (VM, H, len(cnt), H, float(L), float(sig), dist, dist / float(sig),
       dist / float(sig), H))
