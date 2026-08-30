#!/usr/bin/env python3
"""
C032 -- SETTLING THE LEAST-ADMISSIBLE STEP.

C029 derived four choices and left one: capacity gives  v >= log2(S/ln2)
= 407.51, so v is in {408, 409, 410, ...}.  Why the LEAST?  C030 withdrew the
only corroboration that step had (C028's criteria are themselves minimality
criteria, so they cannot corroborate a minimality step).  It has stood alone
since.

IT SETTLES.  Not by economy -- economy cannot settle it -- but by taking the
holographic relation seriously in BOTH directions, which C029 did not.  And the
settlement costs more than it pays: it replaces the ceiling with a NEAREST rule,
and under a nearest rule the margin of 408 over 407 is not the +-23 sigma C029
claimed but about HALF A SIGMA.

  A  the step, stated exactly
  B  attempt one: economy.  Fails, and why it cannot be repaired
  C  attempt two: the holographic relation is an EQUALITY, and C029 used only
     half of it
  D  the equality has no integer solution -- so the rule is NEAREST, and the
     margin is computed
  E  the cost to C029, stated as a correction
  F  where this leaves the identification

Standalone, stdlib only.  Every number computed here, none quoted.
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
G = Decimal("6.67430E-11")
G_u = Decimal("0.00015E-11")
H0 = Decimal("67.66")
H0_u = Decimal("0.42")
OmL = Decimal("0.6889")
OmL_u = Decimal("0.0056")
H0s = H0 * 1000 / Decimal("3.0856775814913673E22")

Lam = 3 * OmL * (H0s / c_l) ** 2
lP2 = hbar * G / c_l ** 3
S_nats = 3 * PI / (Lam * lP2)
S_bits = S_nats / LN2
rel = ((OmL_u / OmL) ** 2 + 4 * (H0_u / H0) ** 2 + (G_u / G) ** 2).sqrt()
sig = rel / LN2
L = lg(S_bits)

# =====================================================================
head("A. THE STEP, stated exactly")
# =====================================================================

print()
print("      capacity (C029 cell C):   2^v  >=  S_dS / ln2")
print("      log2(S_dS/ln2)        =   %.4f  +-  %.4f" % (float(L), float(sig)))
print("      admissible depths     =   {408, 409, 410, ...}")
print()
print("      THE QUESTION: what selects 408 from that tail?")
print("""
      C029 answered "the least", named it economy, and flagged it as the chain's
      one underived step.  C030 then withdrew its only support.  So it stands
      alone, and it is the whole remaining question.
""")

# =====================================================================
head("B. ATTEMPT ONE: economy.  It fails, and it cannot be repaired")
# =====================================================================

print("""
  Economy says: prefer the smallest structure that does the job.  Three reasons
  it cannot settle this, and the third is fatal rather than merely unhelpful.

    1. THE CORPUS ALREADY PRICED IT.  R131's minimality is banked as an
       AESTHETIC three times over (ROUTES.md:31401, 32637, 32812).  Re-asserting
       it is not a derivation.

    2. ITS ONE CORROBORATION WAS CIRCULAR.  C028 offered c(v) = 3 and phi(v) a
       power of 2 as independent support.  C030 showed both are MINIMALITY
       criteria -- smallest multiplier, simplest depth -- so they restate the
       step rather than corroborate it.

    3. AND ECONOMY HAS NO PURCHASE HERE ANYWAY.  Economy is a principle about
       choosing between THEORIES, not about the size of an object a theory
       describes.  The universe is not obliged to be the smallest one consistent
       with its own horizon.  Nothing in the model says the crystal is minimal;
       the model says what the crystal IS, and the question is what the
       measurement then forces.

  >>> SO ECONOMY IS THE WRONG INSTRUMENT.  The step is not a preference to be
      justified; it is a physical question about whether the relation between
      register and horizon is an inequality or an equality. <<<
""")

# =====================================================================
head("C. ATTEMPT TWO: the holographic relation is an EQUALITY")
# =====================================================================

print("""
  C029 argued one direction and stopped:

      "A REGISTER MUST BE ABLE TO HOLD WHAT IS STORED IN IT.  A horizon carrying
       S bits cannot be described by a register of fewer than S bits."

  True, and it gives  2^v >= S/ln2.  But it is HALF of the relation, and the
  other half is equally forced -- by the same physics, applied to the same
  object.

  THE OTHER HALF.  The register in question is, in the corpus's own words, the
  BOUNDARY register (R48.5 via ROUTES.md:11290).  The boundary is the horizon.
  And the horizon's information content is not bounded by A/4 -- it IS A/4.
  Gibbons-Hawking is an equality, and the de Sitter horizon SATURATES the
  holographic bound of the region it bounds; that is what makes it the maximum
  entropy of anything inside.

  So a boundary register cannot carry MORE than the boundary has, either.  A
  register of 2^v bits describing a horizon of S/ln2 bits, with 2^v > S/ln2,
  attributes to the boundary a capacity its area does not license:

        2^v  <=  S_dS / ln2

  PUT THE TWO TOGETHER:

        2^v  >=  S/ln2    (a register must hold what is stored)
        2^v  <=  S/ln2    (a boundary holds exactly its area over four)
        ------------------------------------------------------------
        2^v   =  S/ln2    SATURATION

  >>> THE STEP IS THEREFORE SETTLED IN FORM, AND NOT BY ECONOMY.  The relation
      is an equality, so the rule is not "take the least admissible" -- it is
      "take the depth that comes closest to saturating".  Least and nearest
      agree whenever the target sits just above an integer.  Cell D shows this
      target does not. <<<
""")

# =====================================================================
head("D. THE EQUALITY HAS NO INTEGER SOLUTION -- so the rule is NEAREST")
# =====================================================================

print()
print("      required:  v = log2(S_dS/ln2) = %.4f  +-  %.4f"
      % (float(L), float(sig)))
print("      available: v integer")
print()
print("      the two nearest admissible crystals:")
print()
print("      v      2^v (bits)      2^v / S      error")
print("      " + "-" * 54)
for v in (407, 408):
    r = Decimal(2) ** v / S_bits
    print("      %-6d %.4e   %.4f      %+.1f %%"
          % (v, float(Decimal(2) ** v), float(r), 100 * (float(r) - 1)))
print("""
      NEITHER SATURATES.  The model's granularity is powers of two; the measured
      horizon is not one.  It must under-describe by 30 % or over-describe by
      40 %, and there is no third option.  That is a structural limit of a
      2-power model, not a defect of the measurement.

      Under the NEAREST rule the decision boundary is the half-integer:
""")
mid = Decimal(407) + Decimal(1) / 2
d407 = L - Decimal(407)
d408 = Decimal(408) - L
print("      distance to 407                 = %.4f" % float(d407))
print("      distance to 408                 = %.4f" % float(d408))
print("      decision boundary               = %.1f" % float(mid))
print("      the measurement sits above it by= %.4f in v" % float(L - mid))
print("      the measurement's own 1 sigma   = %.4f" % float(sig))
print()
print("      >> THE RIGHT STATISTIC is the distance to the BOUNDARY, not the")
print("         difference of the two distances (which is twice it and would")
print("         double-count):  %.4f / %.4f  =  %.2f SIGMA"
      % (float(L - mid), float(sig), float((L - mid) / sig)))
_z = float((L - mid) / sig)
_p407 = 0.5 * math.erfc(_z / math.sqrt(2))
print()
print("      implied posterior, on the measurement alone and a flat prior")
print("      over the two candidates:")
print("         P(v = 408) = %.1f %%      P(v = 407) = %.1f %%"
      % (100 * (1 - _p407), 100 * _p407))
print()
print("      equivalently, the flip point:")
print("      2^407.5                         = %.4e bits"
      % float(Decimal(2) ** Decimal("407.5")))
print("      S_dS measured                   = %.4e bits" % float(S_bits))
print("      S sits above the flip point by  = %.3f %%"
      % (100 * (float(S_bits / (Decimal(2) ** Decimal("407.5"))) - 1)))
print("      S_dS falling by that %.3f %% -- or Lambda rising by it -- gives 407"
      % (100 * (float(S_bits / (Decimal(2) ** Decimal("407.5"))) - 1)))
print("""
      >>> SO THE ANSWER IS 408, AND IT IS 408 BY ABOUT HALF A SIGMA.  The
          measured entropy sits almost exactly on the boundary between the two
          nearest admissible crystals -- 0.7 %% above a midpoint whose own
          uncertainty is 1.5 %%.  That is roughly two-to-one odds, not a
          determination: a coin landing on its edge and tipping one way. <<<
""")

# =====================================================================
head("E. THE COST TO C029 -- a correction, not a footnote")
# =====================================================================

print("""
  C029 cell E reported the depth as "ROBUST TO +-23 SIGMA", and that number was
  the strongest claim this session produced.  IT WAS AN ARTIFACT OF USING HALF
  THE RELATION.

      under the CEILING rule (C029)   the boundary is at log2 S = 407.0
                                      we sit %.4f above it  =  %.1f sigma

      under the NEAREST rule (C032)   the boundary is at log2 S = 407.5
                                      we sit %.4f above it  =  %.2f sigma

  Same measurement, same depth, two rules -- and the apparent robustness was
  entirely a property of where the ceiling rule puts its boundary.  A one-sided
  reading of a two-sided relation moved the decision boundary half a unit away
  and made a coin-flip look like a certainty.

  >>> CORRECTION TO C029 CELL E AND ITS LEDGER: the "+-23 sigma" robustness is
      WITHDRAWN.  The correct figure, once the holographic relation is used in
      both directions, is %.2f sigma. <<<
""" % (float(L - 407), float((L - 407) / sig),
       float(L - mid), float((L - mid) / sig),
       float((L - mid) / sig)))

# =====================================================================
head("F. WHERE THIS LEAVES THE IDENTIFICATION")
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
print("      the two live candidates, both Proth-certified here:")
print()
for v in (407, 408):
    c, p, w = F(v)
    assert pow(w, (p - 1) // 2, p) == p - 1
    s = str(p)
    fav = ("  <-- favoured, by %.2f sigma" % float((L - mid) / sig)) if v == 408 else ""
    print("      v = %d   F(v) = %d * 2^%d + 1   (%d digits, witness a = %d)%s"
          % (v, c, v, len(s), w, fav))

print("""
  WHAT IS NOW SETTLED, and it is a real gain: the least-admissible step is no
  longer an unexplained aesthetic.  It is replaced by SATURATION, which is
  forced by the holographic relation read in both directions, and which yields a
  NEAREST rule rather than a least rule.  The chain is now free of economy
  entirely:

      the FACE      entropy, not radius or volume     C026 D  subsets are bits
      the UNITS     bits, not nats                    C029 B  same audit
      the OFFSET    none                              C029 D  capacity /= resolution
      the RULE      nearest to saturation             C032 C  holography is an equality
      ----------------------------------------------------------------------------
      v  =  nearest integer to log2(S_dS/ln2)  =  408

  WHAT IS NOW WORSE, and it must be said in the same breath: the answer is
  carried by %.2f sigma instead of the %.1f sigma C029 claimed -- roughly
  two-to-one odds -- and 407 is a live competitor rather than an excluded one.  A 0.7 %% shift in the horizon
  entropy -- half the current error bar -- selects 27 * 2^407 + 1 instead.

  SO THE HONEST FINAL POSITION IS BETTER-FOUNDED AND LESS CONFIDENT THAN BEFORE.
  Every step of the derivation is now discharged, none of it rests on an
  aesthetic, and what the discharged derivation returns is a near-tie that the
  present measurement resolves at under half a sigma.  The remaining work is not
  philosophical: IT IS A BETTER MEASUREMENT OF LAMBDA.  Reducing the entropy's
  error bar by a factor of a few would turn this from a coin flip into a
  determination -- in whichever direction it falls.
""" % (float((L - mid) / sig), float((L - 407) / sig)))

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] the step: capacity gives v >= %.4f, so v in {408, 409, ...}; what
      selects the least?

  [B] ECONOMY CANNOT SETTLE IT -- banked as an aesthetic three times (R131), its
      only corroboration shown circular (C030), and in any case economy is a
      principle for choosing between theories, not for sizing the object a
      theory describes.  The universe is not obliged to be the smallest one
      consistent with its own horizon

  [C] IT SETTLES BY PHYSICS INSTEAD, and C029 had used only half the relation.
      A register must HOLD what is stored (2^v >= S/ln2), and a BOUNDARY
      register cannot carry more than its area licenses (2^v <= S/ln2), because
      Gibbons-Hawking is an EQUALITY and the horizon saturates the holographic
      bound.  Together: 2^v = S/ln2, SATURATION -- so the rule is NEAREST, not
      least, and no economy is involved

  [D] THE EQUALITY HAS NO INTEGER SOLUTION: 2^407 under-describes by 30 %%,
      2^408 over-describes by 40 %%, and a 2-power model has no third option.
      Under NEAREST the boundary is the half-integer 407.5, and the measurement
      sits %.4f above it -- so 408 beats 407 by %.2f SIGMA, and a %.3f %% fall
      in S (half the current error bar) would flip it

  [E] CORRECTION TO C029: its headline "+-23 sigma robustness" is WITHDRAWN.
      That figure came from the ceiling rule's boundary at 407.0; the two-sided
      relation puts the boundary at 407.5 and the margin at %.2f sigma.  A
      one-sided reading made a coin flip look like a certainty

  [!] THE CHAIN IS NOW FREE OF AESTHETICS END TO END -- face, units, offset and
      rule all derived -- and what it returns is 408 at %.2f sigma over 407,
      with 27*2^407+1 a live competitor.  Better founded, less confident.  The
      remaining work is not philosophical: it is a better measurement of Lambda
""" % (float(L), float(L - mid), float((L - mid) / sig),
       100 * (float(S_bits / (Decimal(2) ** Decimal("407.5"))) - 1),
       float((L - mid) / sig), float((L - mid) / sig)))
