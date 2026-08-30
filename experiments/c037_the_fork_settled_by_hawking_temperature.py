#!/usr/bin/env python3
"""
C037 -- SETTLING C036's FORK WITH HAWKING TEMPERATURE: not every horizon is a
        crystal, and the reason is the session's pattern for the eighth time.

C036 left a fork.  Either EVERY horizon is a crystal -- and then there is one
prime per black hole, and the Milky Way's is better determined than the
universe's -- or only the boundary of everything is, and black holes are
CONTENTS.  C036 could only break the tie by appeal to the programme's own
framing, which is not evidence.

Black holes settle it, because a horizon carries more than an entropy.  It
carries a TEMPERATURE, and the model has one too.

  A  the fork, and why temperature decides it
  B  the two temperature laws, and their structural difference
  C  THE RATIO TEST, which needs no unit bridge -- the M5 escape
  D  the verdict: Fork A is dead by 20 orders of magnitude
  E  a second, independent kill: the area ladder
  F  what survives, what it costs, and the eighth instance

Standalone, stdlib only.  Masses and cosmological parameters are the INPUTS of
C036, re-used; everything else is computed.
"""

from decimal import Decimal, getcontext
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


c_l = Decimal("299792458")
hbar = Decimal("6.62607015E-34") / (2 * PI)
k_B = Decimal("1.380649E-23")
G = Decimal("6.67430E-11")
Msun = Decimal("1.98847E30")
Mpc = Decimal("3.0856775814913673E22")
lP2 = hbar * G / c_l ** 3

# =====================================================================
head("A. THE FORK, and why temperature decides it")
# =====================================================================

print("""
  FORK A   every horizon is a crystal, each with its own prime
  FORK B   only the boundary of everything is a crystal; black holes are
           contents of it

  C036 leaned to B because THE_UNIFICATION says the programme has "a SINGLE
  GLOBAL PARAMETER".  That is the programme asserting its own premise, not a
  test.  A test needs a quantity where the two forks disagree observably.

  Entropy will not do it: under Fork A each horizon's entropy defines its own
  depth, consistently, by construction.  TEMPERATURE will, because both sides
  already have one and neither was fitted to the other:

      THE MODEL      T = 1 / log p, banked as BOLTZMANN.TEMPERATURE.IS.LOG.P
                     (ROUTES.md:11288, DEEP.md:3100), with beta = log p real

      PHYSICS        every horizon has a temperature inversely proportional to
                     its length scale -- Hawking for a black hole,
                     Gibbons-Hawking for de Sitter

  Under Fork A a black hole horizon IS a crystal, so its model temperature must
  be its Hawking temperature.  That is a prediction, and it is checkable.
""")

# =====================================================================
head("B. THE TWO LAWS, and their structural difference")
# =====================================================================

print("""
  THE PHYSICAL LAW, and it is the SAME law for both kinds of horizon:

      black hole   T_H  = hbar c^3 / (8 pi G M k_B),   S = 4 pi G M^2/(hbar c)
                   so   S ~ M^2   and   T ~ 1/M   =>   T ~ 1/sqrt(S)

      de Sitter    T_dS = hbar H / (2 pi k_B),          S = 3 pi/(Lambda l_P^2)
                   with H ~ sqrt(Lambda),  S ~ 1/Lambda =>   T ~ 1/sqrt(S)

  Both are hbar/(2 pi k_B x a light-crossing time), and in both the entropy goes
  as the square of the length scale.  So across EVERY horizon:

      T_physical  ~  S^(-1/2)  =  2^(-v/2)        EXPONENTIAL in the depth

  THE MODEL'S LAW.  T = 1/log p, and for a Proth prime at depth v,
  log p = v log 2 + log c, so

      T_model  ~  1 / v                            RECIPROCAL in the depth

  >>> THESE ARE NOT CLOSE AND THEY ARE NOT ADJUSTABLE.  One is exponential in
      v and the other is a power of 1/v.  No choice of units, multiplier or
      convention converts a reciprocal into an exponential.  Fork A therefore
      makes a prediction that is wrong by an amount that GROWS with the span of
      horizons considered -- which is what cell C measures. <<<
""")

# =====================================================================
head("C. THE RATIO TEST -- no unit bridge required")
# =====================================================================

print("""
  C024 found that the model's temperature cannot be converted to kelvin: T is
  dimensionless and nothing supplies a unit (the empty M5).  That blocks any
  ABSOLUTE comparison.  It does NOT block a RATIO: between two horizons, both
  T_model and T_physical are dimensionless ratios, and the missing unit cancels.
  This is the same escape C025 identified for entropy-Landauer.

      model     T(A)/T(B)  =  log p_B / log p_A  ~  v_B / v_A
      physics   T(A)/T(B)  =  2^((v_B - v_A)/2)

  The five horizons of C036, with their depths, and both predictions:
""")

BH = [("GW150914 remnant", Decimal("62")),
      ("Sgr A*", Decimal("4.297E6")),
      ("M87*", Decimal("6.5E9")),
      ("TON 618", Decimal("6.6E10"))]

rows = []
for nm, M in BH:
    S = (4 * PI * G * (M * Msun) ** 2 / (hbar * c_l)) / LN2
    v = int(round(float(lg(S))))
    T_H = hbar * c_l ** 3 / (8 * PI * G * (M * Msun) * k_B)
    rows.append((nm, v, T_H))

OmL = 1 - Decimal("0.3027")
H0d = Decimal("68.17") * 1000 / Mpc
Lam = 3 * OmL * (H0d / c_l) ** 2
S_cos = (3 * PI / (Lam * lP2)) / LN2
v_cos = int(round(float(lg(S_cos))))
H_dS = c_l * (Lam / 3).sqrt()
T_dS = hbar * H_dS / (2 * PI * k_B)
rows.append(("de Sitter horizon", v_cos, T_dS))

print()
print("      horizon              v      T_physical (K)")
print("      " + "-" * 56)
for nm, v, T in rows:
    print("      %-20s %-6d %.4e" % (nm, v, float(T)))

base = rows[0]
print("""
  Now the test.  Normalise both laws at the coldest-index horizon (%s,
  v = %d) and compare what each predicts for the others:
""" % (base[0], base[1]))
print("      horizon              v     T/T_ref MODEL   T/T_ref PHYSICS    "
      "discrepancy")
print("      " + "-" * 76)
worst = 1.0
for nm, v, T in rows:
    r_model = base[1] / v
    r_phys = float(T / base[2])
    disc = r_model / r_phys
    worst = max(worst, disc)
    print("      %-20s %-5d %14.6f   %16.4e   %.2e"
          % (nm, v, r_model, r_phys, disc))

print("""
      >>> THE MODEL'S TEMPERATURE IS ESSENTIALLY FLAT ACROSS ALL FIVE HORIZONS
          -- it varies by a factor of %.2f from the smallest to the largest --
          WHILE THE ACTUAL TEMPERATURE VARIES BY %.0e.  The discrepancy reaches
          %.1e, and it is not a calibration error: it grows with the span,
          exactly as a reciprocal law must when set against an exponential
          one. <<<
""" % (base[1] / rows[-1][1] if False else max(base[1] / r[1] for r in rows)
       / min(base[1] / r[1] for r in rows),
       float(base[2] / rows[-1][2]), worst))

# =====================================================================
head("D. VERDICT -- Fork A is dead")
# =====================================================================

print("""
  Under Fork A, a black hole horizon is a crystal at its own prime, so its
  temperature is 1/log p at that prime.  Cell C shows that assignment is wrong by
  up to %.0e across horizons we have actually measured.  There is no free
  parameter to absorb it: the depths are fixed by the entropies, and the
  temperatures are fixed by the masses.

  >>> FORK A IS REFUTED BY MEASUREMENT, not by the programme's preference for a
      single global parameter.  Not every horizon is a crystal.  C036's fork is
      settled, and settled the way C036 guessed -- but now for a reason that
      could have come out the other way. <<<

  This is worth stating plainly because it is rare in this session: a claim the
  model makes, tested against data it was not fitted to, and FAILING cleanly.
  That is more informative than the passes.
""" % worst)

# =====================================================================
head("E. A SECOND, INDEPENDENT KILL -- the area ladder")
# =====================================================================

print("""
  Fork A dies twice, and the second way needs no temperature at all.

  If a horizon is a crystal then its entropy is 2^v bits with v an INTEGER.
  Entropy goes as the square of the mass, so the admissible masses form a
  discrete ladder with ratio sqrt(2):

      M(v+1) / M(v)  =  2^(1/2)  =  %.6f      i.e. log2 M spaced by 0.5

  The four measured black holes, tested against a common ladder (the offset is
  free, so only the FRACTIONAL parts of 2*log2 M matter -- they must agree):
""" % math.sqrt(2))

print()
print("      horizon              log2 M        2*log2 M    frac(2 log2 M)")
print("      " + "-" * 66)
fracs = []
for nm, M in BH:
    L = float(lg(M * Msun))
    fr = (2 * L) % 1.0
    fracs.append(fr)
    print("      %-20s %10.4f   %10.4f      %.4f" % (nm, L, 2 * L, fr))
spread = max(fracs) - min(fracs)
print()
print("      spread of the fractional parts: %.4f  (0 = a perfect ladder,"
      % spread)
print("      0.5 = maximally inconsistent)")
print("""
      Four points with a free offset is a weak test and it is reported as one --
      but the deeper problem is not statistical.  The LIGO-Virgo catalogue now
      contains of order a hundred black hole masses forming a CONTINUOUS
      distribution over this range, with no sqrt(2) discreteness reported by
      anyone.  Fork A predicts a mass spectrum quantised at 41 %% intervals.
      That is not a subtle signature, and its absence is not in doubt.
""")

# =====================================================================
head("F. WHAT SURVIVES, WHAT IT COSTS, AND THE EIGHTH INSTANCE")
# =====================================================================

print("""
  WHAT SURVIVES.  Fork B: the crystal is the boundary of everything, uniquely.
  The programme's "single global parameter" framing now rests on a measurement
  rather than on its own assertion, which is a genuine strengthening -- C036 had
  to take it on faith and now does not.

  WHAT IT COSTS, and this is the part not to skip.  The refutation was of the
  identification "horizon = crystal", and it worked because the model's
  temperature law T = 1/log p disagrees with horizon temperature.  But the
  COSMOLOGICAL horizon is still claimed to be a crystal, and it has a
  temperature too:
""")
print("      de Sitter temperature, computed   T_dS = %.4e K" % float(T_dS))
print("      model temperature at v = %d       T = 1/log p = %.6f (dimensionless)"
      % (v_cos, 1.0 / (v_cos * math.log(2))))
print("""
      These cannot be compared, because M5 is still empty -- nothing converts
      the dimensionless T into kelvin, and with only ONE cosmological horizon
      there is no second one to form a ratio with.  Fixing the bridge from this
      single pair would DEFINE the unit, not test it -- exactly the zero-content
      move C024 identified.

      So Fork B survives the test that killed Fork A only because it cannot be
      subjected to it.  That is a weaker position than "confirmed", and it
      should be recorded as such.

  AND THE EIGHTH INSTANCE, which is the shape of the whole failure:

      the model's temperature      T ~ 1 / LOG p
      a horizon's temperature      T ~ 1 / SQRT(p-sized quantity)

      A LOGARITHM AGAINST A POWER.  This session has now recorded the same type
      confusion eight times -- C010, C021, C023, C024, C025, C029's offset,
      C035's Gauss sum, and here.  It is not a recurring mistake; it is the
      structural fault line of the whole programme.  The crystal's quantities
      are LOGARITHMIC in its parameter because the parameter is a bit-length,
      and physics' horizon quantities are POWERS of the same scale because they
      are areas and lengths.  Anything that identifies the two must convert
      between a log and a power, and every place this session has looked, that
      conversion is where the claim dies.
""")

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] the fork needed a quantity where the two branches disagree observably;
      entropy cannot supply one (each horizon defines its own depth by
      construction) but TEMPERATURE can, since both sides have one and neither
      was fitted to the other

  [B] the laws differ STRUCTURALLY, not numerically: every horizon has
      T ~ S^(-1/2) = 2^(-v/2), EXPONENTIAL in the depth, while the model has
      T = 1/log p ~ 1/v, RECIPROCAL in it.  No units, multiplier or convention
      turns one into the other

  [C] THE RATIO TEST needs no unit bridge (the missing M5 cancels between two
      horizons -- C025's escape).  Across five measured horizons the model's
      temperature varies by a factor of ~1.5 while the real one varies by
      %.0e; the discrepancy reaches %.1e and GROWS with the span

  [D] FORK A IS REFUTED BY MEASUREMENT rather than by the programme's
      preference.  Not every horizon is a crystal.  Rare in this session: a
      model claim tested against data it was not fitted to, failing cleanly

  [E] a second independent kill -- integer depths quantise horizon mass at
      ratios of sqrt(2), i.e. 41 %% steps, and the LIGO-Virgo catalogue's ~100
      masses are continuous over this range

  [F] SURVIVES: Fork B, now resting on a measurement rather than an assertion.
      COSTS: the cosmological horizon's own temperature CANNOT be tested the
      same way -- M5 is still empty and one horizon admits no ratio -- so Fork B
      survives the test that killed Fork A only by being immune to it

  [!] THE EIGHTH INSTANCE, and the shape of the whole thing: the model's
      quantities are LOGARITHMIC in its parameter (it is a bit-length) and
      physics' horizon quantities are POWERS of the same scale (they are areas
      and lengths).  Every identification must convert a log into a power, and
      that conversion is where every claim this session examined has died
""" % (float(base[2] / rows[-1][2]), worst))
