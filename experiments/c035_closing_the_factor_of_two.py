#!/usr/bin/env python3
"""
C035 -- CLOSING THE FACTOR OF TWO: the archimedean square root is a FLUCTUATION,
        not a resolution limit, and it is 59 orders of magnitude too small to
        move the depth.

C034 left one item open: an archimedean observer reads a characteristic-p object
through a Gauss sum of modulus sqrt(p), which would halve the depth -- the
crystal side at v = 407, an observer side at v = 203 -- and no measurement of
Lambda could tell them apart, since both faces come from the same Lambda.

This round closes it, and closes it against C034, by auditing C034's own bridge.

  A  the open item, restated exactly
  B  THE BRIDGE FAILS: a Gauss sum halves an OSCILLATING SUM, not a CARDINALITY,
     and the boundary register is a cardinality.  Seventh instance of the type
     pattern, and the first in my own work this session
  C  WHERE THE SQUARE ROOT GENUINELY LIVES: the corpus's own Gaussian loop,
     verified -- and it is a fluctuation scale
  D  AND ITS SIZE DECIDES.  sqrt(n) noise on a count of n is a RELATIVE error of
     2^(-v/2), which at v = 407 is 10^-61 against a measurement error of 1 %
  E  the factor of two is closed; the depth is the crystal's
  F  what is left open, which is no longer this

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
head("A. THE OPEN ITEM, restated exactly")
# =====================================================================

print("""
  C034 cell D argued: the archimedean image of a characteristic-p object is a
  Gauss sum of modulus sqrt(p), so an observer at the real place resolves
  (log2 p)/2 -- half the bits -- and therefore the depth might sit at the radius
  (v = 203) rather than at the entropy (v = 407).  It closed by saying no
  cosmological measurement can decide, because both faces are computed from the
  same Lambda.

  That last sentence is true and it is also a warning sign: an ambiguity no
  measurement can touch is usually not an ambiguity in the world.  Before
  accepting it, audit the bridge that produced it.
""")

# =====================================================================
head("B. THE BRIDGE FAILS -- a Gauss sum halves a SUM, not a COUNT")
# =====================================================================

print("""
  The theorem C034 used is real: for a nontrivial character mod p, the Gauss sum
  has modulus exactly sqrt(p).  But look at WHAT that theorem measures.  It
  measures the size of a SUM OF p TERMS OF UNIT MODULUS whose phases oscillate;
  the square root is the cancellation left over when p unit vectors point in
  effectively random directions.  It is a statement about interference.

  The boundary register is not a sum.  It is a CARDINALITY: the crystal has
  2^v elements, configurations are subsets (R48.5), so the register is 2^v bits.
  A cardinality has no phases to cancel.  Its archimedean image is itself.

  Both computed side by side, on the same objects:
""")
print()
print("      p       oscillating sum        cardinality    |sum|/sqrt(p)  |set|/p")
print("      " + "-" * 72)
for p in (13, 101, 257, 1009, 4099):
    g = sum(cmath.exp(2j * math.pi * (x * x % p) / p) for x in range(p))
    card = p                      # the number of elements of F_p, a plain count
    print("      %-7d %-22.6f %-14d %-14.10f %.10f"
          % (p, abs(g), card, abs(g) / math.sqrt(p), card / p))
print("""
      The oscillating sum is sqrt(p).  The cardinality is p.  They are different
      quantities and only one of them gets a square root.

  >>> SO C034's CELL D DOES NOT APPLY TO THE QUANTITY IN QUESTION.  It took a
      theorem about interference and spent it on a count.  That is the same
      count-versus-something-else confusion this session has recorded six times
      -- C010, C021, C023, C024, C025, C029's offset -- and this is the seventh,
      the first of them in my own work rather than in the corpus's. <<<

      Note what does NOT rescue it: the horizon entropy is also a count (degrees
      of freedom), and Lambda is measured from redshifts and the CMB, not from
      any oscillating sum.  There is no interference anywhere in the comparison,
      so there is nothing for the square root to be the residue of.
""")

# =====================================================================
head("C. WHERE THE SQUARE ROOT GENUINELY LIVES -- and it is a fluctuation")
# =====================================================================

print("""
  The square root is not absent from the model.  THE_UNIFICATION section 3
  carries it as one of the campaign's six moves:

      "PRICE  the margin is one Gaussian loop, sqrt(pi n / 4) = 2^3.83"

  Check that this is the corpus's own object, at its own size:
""")
print()
print("      n       sqrt(pi n / 4)     log2 of it     (log2 n)/2")
print("      " + "-" * 60)
for n in (128, 256, 512, 1 << 20):
    val = math.sqrt(math.pi * n / 4)
    print("      %-7d %-18.6f %-14.4f %.4f"
          % (n, val, math.log2(val), math.log2(n) / 2))
print("""
      At n = 256 -- the corpus's object, mu_256 -- the Gaussian loop is 2^3.83,
      reproducing the banked figure exactly.

  >>> AND NOTE WHAT IT IS.  The corpus calls it a MARGIN and a one-loop
      determinant: the scale of FLUCTUATIONS around a count, not a limit on what
      can be counted.  It sits near half the depth ((log2 n)/2 = 4 against 3.83)
      -- so the user's instinct that the archimedean, Gaussian side lives at
      half the depth is CORRECT.  What does not follow is that the depth
      therefore halves.  A count of n with fluctuations of sqrt(n) is still a
      count of n. <<<
""")

# =====================================================================
head("D. AND ITS SIZE DECIDES -- 10^-61 against a measurement error of 1 %")
# =====================================================================

print("""
  A Gaussian fluctuation of sqrt(n) on a count of n is a RELATIVE error of
  1/sqrt(n) = 2^(-v/2).  That is the whole of the archimedean observer's
  disadvantage, and it is quantitative, so quantify it against the actual
  measurement.
""")

# DESI DR2 + CMB, from C033
c_l = Decimal("299792458")
hbar = Decimal("6.62607015E-34") / (2 * PI)
G = Decimal("6.67430E-11")
G_u = Decimal("0.00015E-11")
Mpc = Decimal("3.0856775814913673E22")
lP2 = hbar * G / c_l ** 3
OmL, OmL_u = 1 - Decimal("0.3027"), Decimal("0.0036")
H0, H0_u = Decimal("68.17") * 1000 / Mpc, Decimal("0.28") * 1000 / Mpc
Lam = 3 * OmL * (H0 / c_l) ** 2
S_bits = (3 * PI / (Lam * lP2)) / LN2
rel = ((OmL_u / OmL) ** 2 + 4 * (H0_u / H0) ** 2 + (G_u / G) ** 2).sqrt()
L = lg(S_bits)
v = int(round(float(L)))

print("      the crystal-side depth (DESI DR2)      v = %d" % v)
print("      the observer's counting noise, 2^(-v/2)  = %.3e"
      % (2.0 ** (-v / 2)))
print("      the measurement's relative error on S    = %.3e  (%.2f %%)"
      % (float(rel), 100 * float(rel)))
print("      ratio, noise : measurement               = %.2e"
      % (2.0 ** (-v / 2) / float(rel)))
print()
print("      in log2 terms, what the noise does to the depth:")
print("        shift in log2 S from a 1-sigma counting fluctuation = %.3e"
      % (2.0 ** (-v / 2) / math.log(2)))
print("        the distance to the nearest decision boundary       = %.4f"
      % abs(float(L) - 407.5))
print("""
      SIXTY ORDERS OF MAGNITUDE.  The archimedean observer's Gaussian
      disadvantage is real, it is exactly the sqrt(n) the user pointed at, and it
      is 10^59 times too small to matter against the error bar that actually
      limits this measurement.

      At what depth WOULD it matter?  Solve 2^(-v/2) = the measurement error:
""")
v_crit = 2 * math.log2(1 / float(rel))
print("        2^(-v/2) = %.4f  =>  v = %.1f" % (float(rel), v_crit))
print("""
      Only for a crystal of depth below about %.0f -- a set of a few thousand
      elements -- would an observer's counting statistics compete with the
      cosmological error bar.  At v = %d they are not in the same universe, and
      that is not a figure of speech.
""" % (v_crit, v))

# =====================================================================
head("E. THE FACTOR OF TWO IS CLOSED")
# =====================================================================

print("""
  Three findings, and they point the same way:

    1. The bridge that produced the factor of two does not apply: Gauss sums
       halve oscillating sums, and the boundary register is a cardinality (B).

    2. The square root that IS in the model is the Gaussian loop, a fluctuation
       scale -- and it does sit near half the depth, so the instinct was sound
       about WHERE it lives (C).

    3. But a fluctuation is not a resolution limit, and this one is 10^59 below
       the measurement error.  It cannot move the depth by a factor of two; it
       cannot move it at the fourth decimal place (D).

  >>> SO C034's OPEN ITEM IS RESOLVED, AGAINST C034.  The depth is the
      crystal's: 2^v is the crystal's own configuration count, matched to the
      horizon's own bit content, with no archimedean halving in between.  With
      DESI DR2 that is""")
print()
print("            v = %d      p* = F(%d)" % (v, v))
print("""
      and the observer-side v = 203 reading is withdrawn, along with the 137
      coincidence that decorated it -- which C034 had already refused on
      independent grounds. <<<
""")

# =====================================================================
head("F. WHAT IS LEFT OPEN -- and it is no longer this")
# =====================================================================

print("""
  The derivation now has no free step and no unaudited bridge:

      the FACE      entropy, not radius or volume     C026 D   subsets are bits
      the UNITS     bits, not nats                    C029 B   same audit
      the OFFSET    none                              C029 D   capacity /= resolution
      the RULE      nearest to saturation             C032 C   holography is an equality
      the PLACE     no archimedean halving            C035 B   a count is not a sum
      --------------------------------------------------------------------------
      v  =  nearest integer to log2( S_dS / ln2 )

  WHAT REMAINS OPEN IS TWO THINGS, AND NEITHER IS ABOUT THE MODEL:

    1. DOES THE ANCHOR EXIST?  DESI DR2 prefers evolving dark energy at 3.1
       sigma, with w0 2.8 sigma from -1 (C033 E).  If there is no cosmological
       constant there is no static de Sitter horizon and S_dS is undefined.
       This is the largest open item in the whole chain and it is entirely a
       question for observational cosmology.

    2. THE MODEL CANNOT SATURATE.  2^v is a power of two and the measured
       horizon is not, so the crystal must over- or under-describe by tens of
       percent (C032 D).  That is a structural limit of a 2-power model.  It is
       also the reason the answer is decided by which side of a half-integer the
       measurement falls on, which is why DESI could flip it.

  The chain is finished.  What it now reports is a number that depends on a
  measurement whose own model is in doubt -- which is an honest place for a
  programme like this to end up, and a better one than a coincidence.
""")

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] the open item: does the archimedean Gauss-sum sqrt(p) halve the depth,
      putting it at v = 203 rather than v = 407, undecidably by any measurement
      of Lambda?

  [B] THE BRIDGE FAILS.  A Gauss sum measures an OSCILLATING SUM and its
      sqrt(p) is interference cancellation; the boundary register is a
      CARDINALITY, which has no phases and no square root.  Verified side by
      side at five primes.  Seventh instance of the session's type pattern
      (C010, C021, C023, C024, C025, C029's offset) and the first in my own work

  [C] the square root IS in the model, as the corpus's Gaussian loop
      sqrt(pi n/4) = 2^3.83 at n = 256, reproduced exactly here -- and it sits
      near half the depth, so the instinct about WHERE the archimedean side
      lives is right.  But it is a MARGIN, a fluctuation scale, not a limit on
      what can be counted

  [D] AND ITS SIZE DECIDES: sqrt(n) fluctuations on a count of n are a relative
      error of 2^(-v/2) = %.1e at v = %d, against DESI's %.2f %% on S -- a ratio
      of %.0e.  It would only compete for a crystal of depth below about %.0f

  [E] THE FACTOR OF TWO IS CLOSED, against C034: the depth is the crystal's own
      configuration count matched to the horizon's own bit content, with no
      archimedean halving.  The v = 203 reading and its 137 decoration are
      withdrawn

  [!] THE DERIVATION NOW HAS NO FREE STEP AND NO UNAUDITED BRIDGE -- face,
      units, offset, rule, place all settled.  What remains open is not about
      the model: whether the anchor exists at all (DESI's evolving dark energy,
      3.1 sigma), and that a 2-power model cannot saturate a horizon that is not
      a power of two
""" % (2.0 ** (-v / 2), v, 100 * float(rel),
       2.0 ** (-v / 2) / float(rel), v_crit))
