#!/usr/bin/env python3
"""
C036 -- WHAT SHOULD REPLACE LAMBDA?  The completed chain answers by SPEC, and
        the answer is a black hole horizon -- which is tighter, independent, and
        gives a different number.

C035 finished the derivation.  That matters for this question in a way it would
not have three rounds ago: the chain now says exactly what KIND of quantity can
be its input, so "which constant" stops being a matter of taste.

  A  THE SPEC, read off the finished chain
  B  what it rules out, and why that is not taste
  C  the one class that fits -- and Sgr A* is measured TWICE as precisely as
     Lambda
  D  THE PROBLEM: they give different depths, and the tighter measurement gives
     the less universal answer
  E  the fork this exposes, the reading that survives, and the consistency check
     it turns into -- which passes, and is weak, and both are computed
  F  ranked recommendation, and the limit no constant escapes

Standalone, stdlib only.  Masses and cosmological parameters are INPUTS, quoted
and sourced in cell A; everything else is computed.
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


# =====================================================================
head("A. THE SPEC, read off the finished chain")
# =====================================================================

print("""
  The chain, as C035 left it:

      v  =  nearest integer to  log2( X / ln 2 )

  where X is a HOLOGRAPHIC BOUNDARY'S INFORMATION CONTENT in nats, and each step
  reaching that form is derived: the entropy face (subsets are bits), the units
  (bits, same audit), no observer offset (capacity is not resolution), the
  nearest rule (holography is an equality), and no archimedean halving (a count
  is not a sum).

  So a replacement input must satisfy three conditions, and they are conditions,
  not preferences:

      S1  IT IS A BOUNDARY'S BIT COUNT.  Not any dimensionless number -- the
          area of a causal boundary over 4 l_P^2.  This is what the derivation
          equates 2^v to, and nothing else can be substituted without redoing
          every step.

      S2  IT IS MEASURED INDEPENDENTLY OF LAMBDA.  Otherwise it is the same
          input in new clothes and C027's ledger stands: bits in, none out.

      S3  ITS log2 LANDS AWAY FROM A HALF-INTEGER, by more than its own error.
          The nearest rule decides at half-integers, so precision only helps if
          the value is not sitting on one -- which is exactly how DESI flipped
          the answer in C033.

  INPUTS USED BELOW, quoted and sourced, and the only quoted numbers here:
      Sgr A*    M = 4.297e6 M_sun +- ~0.24 %   (GRAVITY/EHT)
      M87*      M = 6.5e9 M_sun  +- 0.7e9      (EHT 2019)
      TON 618   M ~ 6.6e10 M_sun               (order of magnitude only)
      GW150914  remnant ~62 M_sun +- 4         (LIGO/Virgo)
      DESI DR2  Omega_m = 0.3027 +- 0.0036, H0 = 68.17 +- 0.28  (C033)
      SH0ES     H0 = 73.04 +- 1.04             (used only in cell F)
""")

c_l = Decimal("299792458")
hbar = Decimal("6.62607015E-34") / (2 * PI)
G = Decimal("6.67430E-11")
G_u = Decimal("0.00015E-11")
Msun = Decimal("1.98847E30")
Mpc = Decimal("3.0856775814913673E22")
lP2 = hbar * G / c_l ** 3


def S_bh_bits(M_solar):
    """Bekenstein-Hawking entropy in BITS.  S/k_B = 4 pi G M^2 / (hbar c)."""
    M = M_solar * Msun
    return (4 * PI * G * M ** 2 / (hbar * c_l)) / LN2


# =====================================================================
head("B. WHAT THE SPEC RULES OUT -- by type, not by taste")
# =====================================================================

print("""
  Running S1 over the constants this session has considered disposes of almost
  all of them in one line each, and the reason is always the same: they are not
  boundary areas.

      alpha, m_p/m_e, the mass ladder   not a boundary bit count.  Also blocked
                                        upstream: C026's dictionary is EMPTY on
                                        the metrical side
      h, e, k_B                         SI-DEFINED since 2019 -- matching them
                                        matches a CIPM decision (C022 gate G1)
      N_gamma, S_gamma, N_baryon, 1/eta not boundary areas; they are contents of
                                        a region, not the register of one.  C027
                                        tested them anyway and measured ZERO
                                        power
      the CMB temperature               dimensional; needs the empty metrical
                                        half to become a count at all

  >>> THAT IS THE USEFUL PART OF HAVING FINISHED THE DERIVATION.  Before C035
      "which constant?" invited a survey.  Now it is a filter, and the filter
      admits exactly one class of object. <<<
""")

# =====================================================================
head("C. THE ONE CLASS THAT FITS -- black hole horizons")
# =====================================================================

print("""
  A black hole horizon is the same object the derivation is about: a causal
  boundary whose information content is its area over four.  The
  Bekenstein-Hawking formula S/k_B = 4 pi G M^2 / (hbar c) contains G, hbar, c
  and a mass -- AND NO LAMBDA AT ALL.  So S2 is satisfied completely: nothing
  about dark energy, its equation of state, or whether it is constant enters.

  Four measured horizons, computed:
""")

BH = [
    ("GW150914 remnant", Decimal("62"), Decimal("4") / Decimal("62")),
    ("Sgr A*", Decimal("4.297E6"), Decimal("0.0024")),
    ("M87*", Decimal("6.5E9"), Decimal("0.7") / Decimal("6.5")),
    ("TON 618", Decimal("6.6E10"), Decimal("0.5")),
]
print("      horizon             M (M_sun)     S (bits)      log2 S     sigma(log2 S)")
print("      " + "-" * 76)
rows = []
for nm, M, relM in BH:
    S = S_bh_bits(M)
    L = lg(S)
    sg = 2 * relM / LN2
    rows.append((nm, M, S, L, sg))
    print("      %-19s %.3e   %.4e   %8.3f   %.4f"
          % (nm, float(M), float(S), float(L), float(sg)))

# the cosmological one, DESI DR2, from C033
OmL, OmL_u = 1 - Decimal("0.3027"), Decimal("0.0036")
H0d = Decimal("68.17") * 1000 / Mpc
H0d_u = Decimal("0.28") * 1000 / Mpc
Lam = 3 * OmL * (H0d / c_l) ** 2
S_cos = (3 * PI / (Lam * lP2)) / LN2
rel_cos = ((OmL_u / OmL) ** 2 + 4 * (H0d_u / H0d) ** 2 + (G_u / G) ** 2).sqrt()
L_cos = lg(S_cos)
sg_cos = rel_cos / LN2
print("      %-19s %-13s %.4e   %8.3f   %.4f"
      % ("de Sitter horizon", "(DESI DR2)", float(S_cos), float(L_cos),
         float(sg_cos)))

print("""
  AND HERE IS THE PART THAT ANSWERS THE QUESTION AS ASKED.  Sgr A*'s mass is
  known to about 0.24 %%, and entropy goes as M^2, so:
""")
sg_sgr = [r[4] for r in rows if r[0] == "Sgr A*"][0]
print("      sigma(log2 S) from Sgr A*        = %.4f" % float(sg_sgr))
print("      sigma(log2 S) from Lambda (DESI) = %.4f" % float(sg_cos))
print("      the black hole is %.1f times TIGHTER" % float(sg_cos / sg_sgr))
print("""
      So on precision alone, the answer to "what should we use instead of
      Lambda" is: THE MASS OF SAGITTARIUS A*.  It is twice as sharp, it is
      wholly independent of dark energy, and it measures exactly the kind of
      object the chain takes as input.
""")

# =====================================================================
head("D. THE PROBLEM -- the tighter measurement gives the less universal answer")
# =====================================================================

print()
print("      horizon             log2 S     nearest v   distance to boundary")
print("      " + "-" * 70)
for nm, M, S, L, sg in rows:
    v = int(round(float(L)))
    d = abs(float(L) - (v + 0.5 if float(L) > v else v - 0.5))
    d = min(abs(float(L) - (v - 0.5)), abs(float(L) - (v + 0.5)))
    print("      %-19s %8.3f   %6d      %.4f  = %.1f sigma"
          % (nm, float(L), v, d, d / float(sg)))
v_cos = int(round(float(L_cos)))
d_cos = min(abs(float(L_cos) - (v_cos - 0.5)), abs(float(L_cos) - (v_cos + 0.5)))
print("      %-19s %8.3f   %6d      %.4f  = %.1f sigma"
      % ("de Sitter horizon", float(L_cos), v_cos, d_cos, d_cos / float(sg_cos)))

print("""
  >>> EVERY HORIZON GIVES A DIFFERENT DEPTH, AND THE BEST-MEASURED ONE GIVES THE
      FIRMEST ANSWER TO THE WRONG QUESTION.  Sgr A* determines its depth at
      several sigma -- far better than the cosmological 2.1 sigma that C033 was
      left with -- but the depth it determines is not 407.  If every horizon is
      a crystal, the programme does not have A cosmological prime; it has one
      prime per black hole, and the Milky Way's is better measured than the
      universe's. <<<
""")

# =====================================================================
head("E. THE FORK, AND THE CHECK IT TURNS INTO")
# =====================================================================

print("""
  The model must therefore say which boundary IS the crystal, and there are only
  two answers:

    FORK A -- EVERY HORIZON IS A CRYSTAL.  Then there are as many primes as
      there are black holes, each well determined, and "the cosmological prime"
      names nothing.  This contradicts the programme's own framing, which
      THE_UNIFICATION states as "a SINGLE GLOBAL PARAMETER -- a cosmological
      prime -- decides which defects the crystal admits at all."

    FORK B -- ONLY THE BOUNDARY OF EVERYTHING IS THE CRYSTAL.  Black holes are
      then CONTENTS of the crystal, not crystals.  This is consistent, it is
      what the capacity argument of C029 already implies, and it has a
      consequence that can be tested: the cosmological register must be able to
      hold every black hole inside it.

  FORK B's test, run:
""")
print()
print("      2^v must exceed every black hole's entropy, with v = %d:" % v_cos)
print()
print("      horizon             log2 S     v - log2 S   passes?")
print("      " + "-" * 62)
worst = None
for nm, M, S, L, sg in rows:
    gap = v_cos - float(L)
    ok = gap > 0
    if worst is None or gap < worst[1]:
        worst = (nm, gap)
    print("      %-19s %8.3f   %8.3f     %s" % (nm, float(L), gap, "yes" if ok else "NO"))
print()
print("      tightest case: %s, with %.1f bits of depth to spare"
      % (worst[0], worst[1]))
print("      i.e. the cosmological register is 2^%.1f = %.1e times larger than"
      % (worst[1], 2.0 ** worst[1]))
print("      the largest black hole entropy known.")

vmax = 4096
pass_frac = (vmax - math.ceil(float(max(r[3] for r in rows)))) / vmax
print("""
  AND THE CHECK'S POWER, MEASURED RATHER THAN ASSUMED, because a passed test
  with no power is not evidence:
""")
print("      depths in [1, %d] that would ALSO pass: %d of %d = %.0f %%"
      % (vmax, vmax - math.ceil(float(max(r[3] for r in rows))), vmax,
         100 * pass_frac))
print("      so the check carries %.2f bits" % (-math.log2(pass_frac)))
print("""
      >>> IT PASSES, AND IT IS THE FIRST NON-TRIVIAL PASS THIS SESSION HAS
          PRODUCED -- an independent, falsifiable prediction from data with no
          Lambda in it, that the model could have failed and did not.  It is
          also WEAK: a bound satisfied by 24 orders of magnitude excludes almost
          nothing, and %.0f %% of candidate depths would pass it too.  Recorded
          as a pass worth %.2f bits, not as a confirmation. <<<
""" % (100 * pass_frac, -math.log2(pass_frac)))

# =====================================================================
head("F. RECOMMENDATION, AND THE LIMIT NO CONSTANT ESCAPES")
# =====================================================================

H0_sh = Decimal("73.04")
H0_de = Decimal("68.17")
shift = 2 * lg(H0_sh / H0_de)
print("""
  RANKED, for the question as asked:

    1. FOR TESTING THE CHAIN -- SGR A*'s MASS.  Right type, no Lambda, twice
       Lambda's precision, and improving fast.  It cannot set the depth (cell D)
       but under Fork B it is a genuine independent check, and the sharpest
       instrument this programme has been handed.

    2. FOR SETTING THE DEPTH -- NOTHING BUT A COSMOLOGICAL HORIZON.  This is
       forced, not chosen.  Under Fork B the crystal is the boundary of
       EVERYTHING, so its area is a cosmological quantity, so the input must be
       cosmological.  There is no third option, and that means the dark-energy
       problem of C033 cannot be dodged by changing constants.

    3. NOT WORTH PURSUING: any non-boundary constant.  The spec in cell A
       excludes them, and C027 already measured what happens if one tries.

  AND THE LIMIT, which is the honest close.  Even staying cosmological, the
  input is not clean.  The Hubble tension alone -- 73.04 against 68.17 -- moves
  the depth by:
""")
print("      2 * log2(73.04 / 68.17)          = %.4f in v" % float(shift))
print("      DESI's own 1 sigma               = %.4f" % float(sg_cos))
print("      the tension is                   = %.0f sigma of the error bar"
      % float(shift / sg_cos))
print("      log2 S with SH0ES's H0           = %.3f  (nearest v = %d)"
      % (float(L_cos - shift), int(round(float(L_cos - shift)))))
print("""
      So the two H0 measurements disagree by %.0f times the uncertainty that
      C033 used to flip the answer -- and it happens that they do not straddle a
      half-integer, so the depth survives at %d either way.  That is luck, not
      robustness, and it will not hold at the next revision.

  THE SUMMARY IN ONE LINE: use Sgr A* to TEST the chain and a cosmological
  horizon to SET it, and accept that setting it inherits every open problem in
  cosmology -- the equation of state, the Hubble tension, and the fact that a
  power of two cannot equal a measured area.
""" % (float(shift / sg_cos), int(round(float(L_cos - shift)))))

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] the finished chain gives a SPEC, not a preference: the input must be a
      boundary's bit count (S1), measured independently of Lambda (S2), and land
      away from a half-integer by more than its error (S3)

  [B] the spec rules out alpha, mass ratios, the SI-defined constants (C022 G1)
      and all four counts C027 tested -- not by taste but by type: none is a
      boundary area

  [C] EXACTLY ONE CLASS FITS: black hole horizons, same Bekenstein-Hawking
      formula, containing G, hbar, c and a mass and NO LAMBDA.  And Sgr A* is
      measured to 0.24 %%, giving sigma(log2 S) = %.4f against Lambda's %.4f --
      %.1f times TIGHTER

  [D] BUT EVERY HORIZON GIVES A DIFFERENT DEPTH (%d, %d, %d, %d against the
      cosmological %d), and the best-measured one answers the wrong question:
      if every horizon is a crystal there is one prime per black hole and the
      Milky Way's is better determined than the universe's

  [E] THE FORK: either every horizon is a crystal (contradicting the
      programme's own "single global parameter") or only the boundary of
      everything is, and black holes are CONTENTS.  Under the second, the
      capacity argument yields a real test -- 2^v must exceed every black hole
      entropy -- which PASSES with %.0f bits of depth to spare.  First
      non-trivial pass of the session, and weak: %.0f %% of candidate depths
      would pass too, so it carries %.2f bits

  [!] RECOMMENDATION: Sgr A* to TEST, a cosmological horizon to SET -- and the
      second is forced, so changing constants cannot dodge C033's dark-energy
      problem.  The Hubble tension alone is %.0f sigma of DESI's error bar and
      happens not to straddle a half-integer; that is luck, not robustness
""" % (float(sg_sgr), float(sg_cos), float(sg_cos / sg_sgr),
       int(round(float(rows[0][3]))), int(round(float(rows[1][3]))),
       int(round(float(rows[2][3]))), int(round(float(rows[3][3]))), v_cos,
       worst[1], 100 * pass_frac, -math.log2(pass_frac),
       float(shift / sg_cos)))
