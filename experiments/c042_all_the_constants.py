#!/usr/bin/env python3
"""
C042 -- THE PRIME IS UPSTREAM OF ALL THE CONSTANTS, NOT DOWNSTREAM OF LAMBDA:
        the reframing conceded, my own error corrected, and the budget computed.

The objection: the cosmological prime is not only Lambda, but ALL physical
constants.  It is correct, it corrects something I got wrong, and it changes the
programme's situation for the better rather than the worse.

  A  the error in my framing, stated precisely
  B  the reframing, and why it DISSOLVES C039's vacuity objection
  C  THE BUDGET: how many bits the dimensionless constants carry
  D  how many bits one Proth prime can carry
  E  the compression demand, and C017's number recovered
  F  what is now required -- and where the whole burden has moved

Standalone, stdlib only.  Constant values are INPUTS, quoted and sourced in
cell C; everything else is computed.
"""

import math


def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# =====================================================================
head("A. THE ERROR IN MY FRAMING, stated precisely")
# =====================================================================

print("""
  C041 concluded: "the prime follows from LAMBDA, expressed in units built from
  c, h and G -- h being a quarter of the formula and none of the physics."  The
  second clause is wrong, and the way it is wrong matters.

  WHAT IS CORRECT: the NUMERICAL VALUE of h in SI carries no information,
  because the CIPM fixed it in 2019.  Gate G1 fires on the numeral.

  WHAT I THEN SLID INTO, WRONGLY: treating that as "h carries no physics".  It
  does not follow and it is false.  h is SI-defined only in the sense that our
  unit system was built around it; the physics of h lives in DIMENSIONLESS
  COMBINATIONS -- alpha = e^2/(4 pi eps0 hbar c) contains hbar, and alpha is
  measured, not defined.  A constant can have a conventional numeral and
  indispensable physical content at the same time, and I conflated the two for
  several rounds.

  >>> SO THE OBJECTION LANDS.  "Which constant determines the prime?" was the
      wrong question all along.  Under a theory of everything the prime is
      UPSTREAM: it determines the constants, all of them, and Lambda is one
      output among many rather than the input.  Every round from C026 to C041
      asked the downstream question. <<<
""")

# =====================================================================
head("B. AND THE REFRAMING IS A GAIN -- it dissolves C039's objection")
# =====================================================================

print("""
  This is not a concession that costs the programme anything.  It rescues it
  from the strongest objection this session raised.

  C039 proved the vacuity was FORCED, by a degrees-of-freedom count: a horizon
  presents ONE independent datum, the crystal has ONE parameter, so fitting one
  to the other exhausts both and nothing is left to predict.  That argument is
  valid -- and it assumed the downstream framing.

  UNDER THE UPSTREAM FRAMING THE COUNT IS COMPLETELY DIFFERENT:

      parameters   ONE          (the prime)
      observables  TWENTY-SIX   (the dimensionless constants of the Standard
                                 Model and cosmology)

  A one-parameter model with twenty-six observables is not vacuous.  It is
  ENORMOUSLY predictive: fix the parameter from any single constant and the
  other twenty-five are predictions, testable one at a time, each able to kill
  the theory outright.  That is precisely the "second observable" C039 said was
  required -- supplied twenty-five times over.

  >>> SO C039's VACUITY VERDICT IS SCOPED, NOT WRONG: it holds for the chain
      this session actually built, and it does not hold for the programme the
      objection describes.  Recorded as a correction to C039's framing. <<<

  What the upstream framing costs instead is a much larger bill, and cells C-E
  compute it.
""")

# =====================================================================
head("C. THE BUDGET -- how many bits the dimensionless constants carry")
# =====================================================================

print("""
  CONVENTION, stated so the number is not overclaimed: for each constant, count
  the bits needed to specify it TO ITS MEASURED PRECISION, given its magnitude
  is already known:

        bits  =  log2( 1 / relative uncertainty )

  This is a LOWER BOUND on its information content -- it charges nothing for the
  order of magnitude, which for Lambda alone is 122 decades.  Values are inputs
  from CODATA 2022 and PDG 2024, quoted here and nowhere derived.
""")

CONST = [
    ("1/alpha", 137.035999177, 1.6e-10, "fine structure"),
    ("m_p/m_e", 1836.152673426, 1.7e-11, "proton-electron mass ratio"),
    ("m_n/m_p", 1.00137841931, 4.9e-10, "neutron-proton"),
    ("m_mu/m_e", 206.7682827, 2.2e-8, "muon-electron"),
    ("m_tau/m_e", 3477.23, 1.5e-4, "tau-electron"),
    ("G_F m_p^2", 1.02e-5, 5.1e-7, "Fermi coupling, dimensionless"),
    ("sin^2 theta_W", 0.23122, 1.7e-4, "weak mixing angle"),
    ("alpha_s(M_Z)", 0.1180, 7.6e-3, "strong coupling"),
    ("m_u/m_d", 0.474, 5.0e-2, "up-down quark ratio"),
    ("m_s/m_d", 20.0, 3.0e-2, "strange-down"),
    ("m_c/m_s", 11.76, 2.5e-2, "charm-strange"),
    ("m_b/m_c", 4.58, 1.0e-2, "bottom-charm"),
    ("m_t/m_b", 41.4, 8.0e-3, "top-bottom"),
    ("|V_us|", 0.2243, 3.0e-3, "CKM"),
    ("|V_cb|", 0.0405, 2.5e-2, "CKM"),
    ("|V_ub|", 0.00382, 5.0e-2, "CKM"),
    ("delta_CP (CKM)", 1.20, 6.0e-2, "CKM phase"),
    ("theta_12 (PMNS)", 33.44, 2.3e-2, "solar angle"),
    ("theta_23 (PMNS)", 49.2, 2.0e-2, "atmospheric"),
    ("theta_13 (PMNS)", 8.57, 1.4e-2, "reactor"),
    ("delta_CP (PMNS)", 195.0, 1.5e-1, "leptonic phase"),
    ("Dm21^2/Dm31^2", 0.0295, 2.0e-2, "neutrino splittings"),
    ("m_H/v", 0.5087, 1.4e-3, "Higgs mass over vev"),
    ("v/m_Planck", 2.02e-17, 1.0e-5, "the hierarchy"),
    ("theta_QCD", 1e-10, 1.0e0, "strong CP (a bound)"),
    ("Lambda l_P^2", 2.89e-122, 1.5e-2, "cosmological constant"),
    ("eta_B", 6.14e-10, 6.5e-3, "baryon asymmetry"),
    ("Omega_c/Omega_b", 5.37, 1.3e-2, "dark matter to baryon"),
]

print("      constant           value            rel sigma    bits")
print("      " + "-" * 66)
total = 0.0
for nm, val, rs, why in CONST:
    b = math.log2(1.0 / rs)
    total += b
    print("      %-18s %-16.6g %-12.1e %6.1f" % (nm, val, rs, b))
print("      " + "-" * 66)
print("      %-18s %-16s %-12s %6.1f" % ("TOTAL", "", "", total))
print("      constants counted: %d" % len(CONST))
print("""
      >>> ABOUT %.0f BITS, AND THAT IS A FLOOR.  It charges nothing for the
          ORDERS OF MAGNITUDE, which are themselves information: knowing that
          Lambda l_P^2 sits near 10^-122 rather than anywhere in, say, 300
          decades costs a further %.1f bits, and the hierarchy v/m_Planck near
          10^-17 another %.1f.  Charging every constant for its exponent over a
          300-decade prior adds about %.0f bits in total, so a full accounting
          is comfortably above %.0f. <<<
""" % (total, math.log2(300 * math.log2(10)), math.log2(300 * math.log2(10)),
       len(CONST) * math.log2(300 * math.log2(10)),
       total + len(CONST) * math.log2(300 * math.log2(10))))

# =====================================================================
head("D. HOW MANY BITS ONE PROTH PRIME CAN CARRY")
# =====================================================================

print("""
  Now the other side.  The prime is p = c * 2^v + 1 with c determined by v (F's
  minimality), so the whole object is specified by the single integer v.  Its
  information content is the log of the number of admissible depths:
""")
for lo, hi, why in ((1, 4096, "the corpus's own sweep range (C008)"),
                    (1, 10 ** 6, "a generous prior"),
                    (1, 10 ** 12, "an absurdly generous prior")):
    print("      v in [%d, %d]%s-> %5.1f bits   (%s)"
          % (lo, hi, " " * max(1, 14 - len(str(hi))), math.log2(hi - lo + 1), why))
prime_bits = math.log2(4096)
print("""
      Even at a prior of a trillion depths the prime carries %.0f bits.  And the
      multiplier adds NOTHING: c is a function of v, so it is not free
      information -- C039 measured its 7.30 bits of ENTROPY, which is what the
      prime spends on itself, not extra capacity for the constants.

      Take %.0f bits as the working figure (the corpus's own range).
""" % (math.log2(10 ** 12), prime_bits))

# =====================================================================
head("E. THE COMPRESSION DEMAND -- and C017's number recovered")
# =====================================================================

ratio = total / prime_bits
print()
print("      bits the constants carry (floor)   %.0f" % total)
print("      bits one prime can carry           %.0f" % prime_bits)
print("      COMPRESSION DEMANDED               %.0f : 1" % ratio)
print("""
      C017 set the bar at 32:1 before the claim became interesting.  Computed
      from an actual constant list it comes out at %.0f:1 -- the same order,
      arrived at independently, which is a useful check on both.

  AND THE CRUCIAL POINT ABOUT WHAT THIS DOES AND DOES NOT SHOW.  It is NOT a
  refutation, and it would be sloppy to present it as one.  A theory does not
  STORE its outputs; it COMPUTES them.  pi has infinitely many digits and zero
  information content.  So the constants being worth %.0f bits does not forbid
  their following from %.0f -- it says exactly what would have to be true:

      THE %d MEASURED DIMENSIONLESS CONSTANTS OF PHYSICS ARE JOINTLY
      COMPRESSIBLE TO %.0f BITS PLUS ONE FIXED THEORY.

  That is the programme's real claim, stated quantitatively for the first time
  in this session.  It is enormous, it is not absurd, and it is exactly the
  anti-landscape bet C016 identified -- now with a number on it.
""" % (ratio, total, prime_bits, len(CONST), prime_bits))

# =====================================================================
head("F. WHERE THE BURDEN HAS MOVED")
# =====================================================================

print("""
  The reframing relocates every open question in this session, and it is worth
  being exact about where they land.

  WHAT SURVIVES UNCHANGED, because it never depended on the framing:
    * the scaling table (C038) -- a log cannot equal a power whichever direction
      the arrow points.  Under the upstream framing this becomes a constraint on
      what a rendering map may look like, not a refutation of one.
    * saturation's refutation (C040) -- 2^v = S/ln2 fails at 34 sigma whether S
      is an input or an output.  If anything it is SHARPER upstream: as an
      output it was supposed to be predicted, and it is missed by 40 %%.
    * the empty metrical dictionary (C026) -- and this is now the whole problem
      rather than a curiosity.

  WHAT IS SCOPED, NOT WRONG:
    * C039's vacuity verdict, per cell B -- valid for the one-observable chain
      this session built, inapplicable to a 26-observable programme.

  AND WHAT THE BURDEN NOW IS, entirely and precisely:

      TWENTY-SIX RENDERING MAPS, one per constant, each meeting R165a3's rule as
      amended by C024: both observable halves exhibited, plus the unit bridge.

      THE GATE STANDS AT ZERO PASSES IN MORE THAN TWENTY INVOCATIONS.

  So the objection is right and it does not make the programme easier.  It moves
  it from "a one-parameter fit that predicts nothing" -- which was a fair
  description of what this session built, and a poor description of what the
  programme intends -- to "a %.0f:1 compression claim with %d maps owed and none
  delivered."  The second is a far more interesting position, and a far more
  demanding one.

  THE HONEST NEXT STEP IS UNCHANGED IN KIND BUT CLEARER IN TARGET.  C039 said
  the only unspent capital is the ~7 bits in the multiplier.  Under this framing
  that is not the capital at all -- the capital is the %.0f bits in the depth,
  and the debt is %.0f bits of constants.  One map, for any single constant,
  would be worth more than every round in this session put together, because it
  would be the first evidence that the compression exists.
""" % (ratio, len(CONST), prime_bits, total))

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] MY FRAMING WAS WRONG AND IS CORRECTED: "h is SI-defined, so it carries no
      information" is true of the NUMERAL and false of the PHYSICS -- h lives in
      dimensionless combinations (alpha contains hbar) that are measured, not
      defined.  I conflated the two for several rounds.  "Which constant
      determines the prime?" was the wrong question; under a theory of
      everything the prime is UPSTREAM of all of them

  [B] AND THE REFRAMING RESCUES THE PROGRAMME FROM C039: that round proved the
      vacuity FORCED by one-parameter-one-observable.  Upstream the count is
      one parameter and TWENTY-SIX observables -- fix the parameter from any one
      constant and the other 25 are predictions, each able to kill the theory.
      C039's verdict is SCOPED to the chain this session built, not wrong

  [C] THE BUDGET, computed from %d dimensionless constants at CODATA/PDG
      precision, charging nothing for orders of magnitude: %.0f BITS, a floor

  [D] one Proth prime carries %.0f bits (the corpus's own depth range); c is a
      function of v and adds no capacity

  [E] COMPRESSION DEMANDED: %.0f : 1 -- recovering C017's 32:1 bar
      independently.  NOT a refutation: theories compute rather than store, so
      the real claim is that the %d constants are JOINTLY COMPRESSIBLE to %.0f
      bits plus one fixed theory.  That is the anti-landscape bet with a number
      on it for the first time

  [!] THE BURDEN MOVES ENTIRELY TO THE RENDERING MAPS -- 26 of them, each owing
      both observable halves plus a unit bridge, against a gate at ZERO passes
      in 20+ invocations.  Saturation's refutation and the scaling table survive
      the reframing unchanged; the empty metrical dictionary stops being a
      curiosity and becomes the whole problem.  ONE map, for any single
      constant, would be worth more than every round of this session
""" % (len(CONST), total, prime_bits, ratio, len(CONST), prime_bits))
