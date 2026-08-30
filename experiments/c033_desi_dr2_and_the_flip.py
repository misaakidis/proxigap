#!/usr/bin/env python3
"""
C033 -- TIGHTENING LAMBDA WITH DESI DR2: the answer flips to 407, and the
        anchor itself comes into question.

C032 closed the derivation and ended with a pre-registered sensitivity:

    "A 0.717 % fall in S -- half the current error bar -- selects 407 instead."
    "The remaining work is not philosophical: it is a better measurement of
     Lambda."

This round does exactly that, with DESI DR2 (three years, >14 million galaxies
and quasars), and gets two results.  The first is that the pre-registration
fires: DESI moves S by more than four times the flip threshold, in the flipping
direction, and the depth becomes 407.  The second is worse for the programme
than the first: DESI's own headline is that dark energy is NOT a cosmological
constant, which puts the anchor -- the de Sitter horizon entropy -- in question
as a quantity, not merely as a number.

  A  the data, sourced
  B  Lambda and the entropy, recomputed and compared to Planck 2018
  C  THE FLIP, against C032's derived NEAREST rule
  D  the prime that follows
  E  THE DEEPER PROBLEM: DESI prefers evolving dark energy at 3.1 sigma
  F  what survives, and what this costs

Standalone, stdlib only.  Every number computed here; the two INPUT sets are
quoted and sourced in cell A.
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
head("A. THE DATA, sourced")
# =====================================================================

print("""
  DESI DR2 (arXiv:2503.14738, "DESI DR2 Results II: Measurements of Baryon
  Acoustic Oscillations and Cosmological Constraints"; Phys. Rev. D 112, 083515),
  BAO from more than 14 million galaxies and quasars over three years.

  FLAT LCDM, DESI DR2 BAO + CMB:

        Omega_m = 0.3027 +- 0.0036          H0 = 68.17 +- 0.28 km/s/Mpc

  For comparison, the value used in C012 and C026-C032, Planck 2018
  (TT,TE,EE+lowE+lensing+BAO):

        Omega_Lambda = 0.6889 +- 0.0056     H0 = 67.66 +- 0.42 km/s/Mpc

  AND THE HEADLINE THAT IS NOT A PARAMETER VALUE, carried here because cell E
  needs it: DESI DR2 + CMB prefers a time-evolving dark-energy equation of state
  over LCDM at 3.1 sigma, with w0 = -0.42 +- 0.21 and wa = -1.75 +- 0.58; with
  supernovae included the preference runs 2.8-4.2 sigma depending on the sample.

  PROVENANCE NOTE.  These four numbers are INPUTS, read from the published
  literature via web search rather than derived here, and they are the only
  quoted quantities in this round.  Everything below is computed.
""")

# ---- constants ------------------------------------------------------
c_l = Decimal("299792458")                  # exact, SI-2019
hbar = Decimal("6.62607015E-34") / (2 * PI)  # exact, SI-2019
G = Decimal("6.67430E-11")
G_u = Decimal("0.00015E-11")
Mpc = Decimal("3.0856775814913673E22")
lP2 = hbar * G / c_l ** 3


def entropy(OmL, OmL_u, H0, H0_u, label):
    H0s = H0 * 1000 / Mpc
    Lam = 3 * OmL * (H0s / c_l) ** 2
    S_nats = 3 * PI / (Lam * lP2)
    S_bits = S_nats / LN2
    rel = ((OmL_u / OmL) ** 2 + 4 * (H0_u / H0) ** 2 + (G_u / G) ** 2).sqrt()
    return {
        "label": label, "OmL": OmL, "H0": H0, "Lam": Lam,
        "S_nats": S_nats, "S_bits": S_bits,
        "L": lg(S_bits), "sig": rel / LN2, "rel": rel,
    }


PL = entropy(Decimal("0.6889"), Decimal("0.0056"),
             Decimal("67.66"), Decimal("0.42"), "Planck 2018")
DE = entropy(1 - Decimal("0.3027"), Decimal("0.0036"),
             Decimal("68.17"), Decimal("0.28"), "DESI DR2 + CMB")

# =====================================================================
head("B. LAMBDA AND THE ENTROPY, recomputed")
# =====================================================================

print()
print("      quantity                 Planck 2018        DESI DR2+CMB     change")
print("      " + "-" * 74)
print("      Omega_Lambda             %.4f             %.4f          %+.2f %%"
      % (float(PL["OmL"]), float(DE["OmL"]),
         100 * (float(DE["OmL"] / PL["OmL"]) - 1)))
print("      H0 (km/s/Mpc)            %.2f              %.2f           %+.2f %%"
      % (float(PL["H0"]), float(DE["H0"]),
         100 * (float(DE["H0"] / PL["H0"]) - 1)))
print("      Lambda (m^-2)            %.5e       %.5e     %+.2f %%"
      % (float(PL["Lam"]), float(DE["Lam"]),
         100 * (float(DE["Lam"] / PL["Lam"]) - 1)))
print("      S_dS (bits)              %.5e       %.5e     %+.2f %%"
      % (float(PL["S_bits"]), float(DE["S_bits"]),
         100 * (float(DE["S_bits"] / PL["S_bits"]) - 1)))
print()
print("      log2 S[bits]             %.4f           %.4f       %+.4f"
      % (float(PL["L"]), float(DE["L"]), float(DE["L"] - PL["L"])))
print("      1 sigma                  %.4f             %.4f         %.0f %% tighter"
      % (float(PL["sig"]), float(DE["sig"]),
         100 * (1 - float(DE["sig"] / PL["sig"]))))
print("""
      BOTH PARAMETERS MOVED THE SAME WAY, and the same way matters: DESI's
      Omega_Lambda and H0 are each LARGER than Planck's, and Lambda goes as
      Omega_Lambda * H0^2, so Lambda rises on both counts.  The entropy goes as
      1/Lambda, so S FALLS.  And C032 pre-registered that a fall is exactly what
      flips the answer.
""")

# =====================================================================
head("C. THE FLIP, against C032's derived NEAREST rule")
# =====================================================================

MID = Decimal("407.5")
print("""
  C032 derived the rule -- not chose it: the holographic relation read in both
  directions forces saturation, 2^v = S/ln2, which has no integer solution, so
  the depth is the NEAREST integer and the decision boundary is the half-integer
  407.5.
""")
print("      dataset            log2 S[bits]      vs boundary 407.5     depth")
print("      " + "-" * 70)
for d in (PL, DE):
    off = d["L"] - MID
    z = off / d["sig"]
    v = int(round(float(d["L"])))
    print("      %-18s %.4f  +- %.4f   %+.4f  = %+.2f sigma   v = %d"
          % (d["label"], float(d["L"]), float(d["sig"]), float(off),
             float(z), v))

zP = float((PL["L"] - MID) / PL["sig"])
zD = float((DE["L"] - MID) / DE["sig"])
pP = 0.5 * math.erfc(zP / math.sqrt(2))
pD = 0.5 * math.erfc(zD / math.sqrt(2))
print()
print("      implied posterior over the two candidates, flat prior:")
print()
print("      dataset            P(v = 408)     P(v = 407)")
print("      " + "-" * 48)
print("      %-18s %6.1f %%       %6.1f %%" % (PL["label"], 100 * (1 - pP), 100 * pP))
print("      %-18s %6.1f %%       %6.1f %%" % (DE["label"], 100 * (1 - pD), 100 * pD))

thr = float(PL["S_bits"] / (Decimal(2) ** Decimal("407.5")) - 1)
act = float(DE["S_bits"] / PL["S_bits"] - 1)
print("""
      >>> THE PRE-REGISTRATION FIRES, AND IT FIRES AGAINST THE WORKING ANSWER.
          C032 stated the threshold before these numbers were opened: a fall of
          %.3f %% in S selects 407.  DESI delivers a fall of %.2f %% -- %.1f times
          the threshold, in the flipping direction.  Under the derived NEAREST
          rule the depth is now

                              v = 407,  at %.1f sigma

          and 408, which every round of this session from C026 onward carried as
          the answer, is now the disfavoured candidate. <<<
""" % (100 * thr, -100 * act, abs(act / thr), abs(zD)))

# =====================================================================
head("D. THE PRIME THAT FOLLOWS")
# =====================================================================

TRIAL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
         67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]


def proth_w(n):
    for a in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        if pow(a, (n - 1) // 2, n) == n - 1:
            return a
    return None


def F(v):
    c = 1
    while True:
        n = c * (1 << v) + 1
        if all(n % q for q in TRIAL):
            w = proth_w(n)
            if w is not None:
                return c, n, w
        c += 2


print()
for v in (407, 408):
    c, p, w = F(v)
    assert pow(w, (p - 1) // 2, p) == p - 1
    s = str(p)
    tag = "  <-- DESI DR2" if v == 407 else "  <-- Planck 2018"
    print("      v = %d   F(v) = %-3d * 2^%d + 1%s" % (v, c, v, tag))
    print("               = %s...%s  (%d digits, witness a = %d)"
          % (s[:26], s[-14:], len(s), w))
print("""
      Note what changes and what does not.  The DEPTH moves by one; the
      MULTIPLIER moves from 3 to 27; the prime is a different object entirely.
      And C028's arithmetic distinctions -- c(v) = 3, phi(v) = 2^7 -- belonged to
      408 and belong to neither candidate now that the data prefers 407.  C030
      had already withdrawn them as evidence; this is the independent reason
      they could not have been evidence.  A criterion that would have had to
      change its answer with the next data release was never carrying physics.
""")

# =====================================================================
head("E. THE DEEPER PROBLEM -- DESI says there is no cosmological constant")
# =====================================================================

w0, wa = Decimal("-0.42"), Decimal("-1.75")
print("""
  The flip in cell C is the small result.  Here is the large one.

  Every number in this session's chain rests on

        S_dS  =  3 pi / (Lambda l_P^2)

  which is the entropy of a de Sitter horizon -- the horizon of a universe with
  a genuine COSMOLOGICAL CONSTANT.  DESI DR2's headline is that there probably
  is not one:

        w0 = %s +- 0.21,  wa = %s +- 0.58,  preferred over LCDM at 3.1 sigma
        (2.8-4.2 sigma with supernovae)

  A cosmological constant is w = -1 exactly, at all times.  DESI's central value
  for w today is %s, which is""" % (w0, wa, w0))
print("      %.1f sigma from -1 on w0 alone." % float(abs(w0 + 1) / Decimal("0.21")))
print("""
  IF THAT HOLDS, THE ANCHOR IS NOT MERELY IMPRECISE -- IT DOES NOT EXIST.  There
  is no Lambda to put in the denominator, no static de Sitter horizon, and no
  S_dS to equate the crystal's register to.  The quantity this whole chain
  identifies with 2^v would be undefined.

  AND THERE IS AN INTERNAL AWKWARDNESS THAT MUST BE STATED.  The Omega_m and H0
  used in cells B and C are the FLAT-LCDM fit -- fitted under the very model
  DESI's own data disfavours at 3.1 sigma.  So cell C's 407 is the answer under
  an assumption its own data source doubts.  Both branches are unattractive:

      assume LCDM      -> the anchor exists, and the depth is 407, not 408
      follow DESI      -> the anchor does not exist, and the depth is undefined

  A note on the future extrapolation, since it is tempting and unreliable: the
  CPL form w(a) = w0 + wa(1-a) is fitted on a <= 1 and does not license
  statements about the asymptotic horizon.  I am not making one.  The claim here
  is only about the present: w today is not -1, so Lambda today is not a
  constant, so S_dS is not this universe's horizon entropy.
""")

# =====================================================================
head("F. WHAT SURVIVES, AND WHAT THIS COSTS")
# =====================================================================

print("""
  SURVIVES UNTOUCHED -- because it is about the model, not the data:

      the FACE      entropy, not radius or volume     C026 D
      the UNITS     bits, not nats                    C029 B
      the OFFSET    none                              C029 D
      the RULE      nearest to saturation             C032 C

  These four are derivations from R48.5's subset audit and from holography.  No
  measurement touches them, and DESI does not.

  CHANGES:

      the DEPTH     408  ->  407        at %.1f sigma, from %.1f sigma the other
                                        way under Planck 2018
      the PRIME     3*2^408+1  ->  27*2^407+1

  AND THE HONEST SUMMARY OF WHAT THE TIGHTENING ACHIEVED.  It was asked for as
  the way to turn a coin flip into a determination.  It did the opposite twice
  over: it moved the coin to the other face, and then it questioned whether the
  coin exists.

  THE ONE THING THIS SESSION CAN CLAIM, AND IT IS METHODOLOGICAL RATHER THAN
  COSMOLOGICAL: the chain was tight enough to be MOVED BY DATA.  C032 published
  a threshold -- %.3f %% in S -- before these numbers were consulted, and the
  next measurement crossed it.  That is what a falsifiable chain is supposed to
  do, and it is the only thing in this session that behaved like physics.  The
  answer it gives is not the one the session had been carrying.
""" % (abs(zD), abs(zP), 100 * thr))

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] inputs, sourced and flagged as the round's only quoted numbers: DESI DR2
      (arXiv:2503.14738) flat-LCDM BAO+CMB, Omega_m = 0.3027 +- 0.0036,
      H0 = 68.17 +- 0.28; plus its w0waCDM headline, w0 = -0.42 +- 0.21,
      wa = -1.75 +- 0.58, LCDM disfavoured at 3.1 sigma

  [B] both parameters moved UP, and Lambda ~ Omega_Lambda * H0^2 rises on both
      counts: Lambda +%.2f %%, so S_dS -%.2f %%, so log2 S falls by %.4f to
      %.4f +- %.4f -- and the error bar is %.0f %% tighter

  [C] THE FLIP.  C032's derived NEAREST rule puts the boundary at 407.5.  Planck
      2018 sat %+.4f above it (%.2f sigma, P(408) = %.0f %%); DESI DR2 sits
      %+.4f below it (%.2f sigma, P(407) = %.0f %%).  C032 pre-registered the
      threshold at %.3f %% in S; DESI delivered %.2f %%, %.1f times over, in the
      flipping direction

  [D] the prime changes object, not just index: 3*2^408+1 -> 27*2^407+1.  And
      C028's arithmetic distinctions belonged to 408 alone -- independent
      confirmation of C030's withdrawal, since a criterion that changes its
      answer with the next data release was never carrying physics

  [E] THE LARGER RESULT: DESI prefers evolving dark energy at 3.1 sigma, with w0
      %.1f sigma from -1.  If that holds there is no cosmological constant, no
      static de Sitter horizon, and S_dS is undefined -- the anchor does not
      exist rather than being imprecise.  And the LCDM parameters used in [B]
      are fitted under the model DESI's own data doubts, so 407 is the answer
      under a disputed assumption

  [!] THE FOUR DERIVED STEPS ARE UNTOUCHED (they concern the model, not the
      data).  The depth is not: 408 -> 407.  The tightening was requested to
      turn a coin flip into a determination and instead turned the coin over and
      then questioned the coin.  What it does establish is that the chain was
      tight enough to be MOVED BY DATA against a published threshold -- the only
      thing in this session that behaved like physics
""" % (100 * (float(DE["Lam"] / PL["Lam"]) - 1),
       -100 * (float(DE["S_bits"] / PL["S_bits"]) - 1),
       float(PL["L"] - DE["L"]), float(DE["L"]), float(DE["sig"]),
       100 * (1 - float(DE["sig"] / PL["sig"])),
       float(PL["L"] - MID), zP, 100 * (1 - pP),
       float(DE["L"] - MID), zD, 100 * pD,
       100 * thr, -100 * act, abs(act / thr),
       float(abs(w0 + 1) / Decimal("0.21"))))
