#!/usr/bin/env python3
"""
C031 -- "408 MATCHES THE ENTROPY OF THE UNIVERSE": what matches, how closely,
        and what it is worth.

The recollection is correct and this round confirms it arithmetically.  It also
finds two things that were not obvious:

  * the SIX convention readings collapse to only TWO distinct fractional parts,
    because the factor of 4 and the observer offset are INTEGER shifts in log2.
    So "several readings land near a power of two" is ONE fact, not several.
  * THE TIGHT MATCH BELONGS TO THE READING C029 SHOWED IS WRONG.  Under the
    nats reading -- which R228 calls a "units slip" and C029 derives away --
    2^407 agrees with S_dS to about 1 %.  Under the corrected bits reading there
    is no tight match at all: the relation is a capacity bound with 40 % of
    headroom.  The agreement everyone remembers is an artifact of the slip.

  A  the match, computed, in every reading
  B  R228's chain reproduced -- and C025's flagged inference now CONFIRMED
  C  the six readings are two fractional parts
  D  pricing the near-match against a null
  E  what it is worth, and the one thing that genuinely improved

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
h_pl = Decimal("6.62607015E-34")
hbar = h_pl / (2 * PI)
G = Decimal("6.67430E-11")
H0 = Decimal("67.66") * 1000 / Decimal("3.0856775814913673E22")
OmL = Decimal("0.6889")
rel = ((Decimal("0.0056") / OmL) ** 2
       + 4 * (Decimal("0.42") / Decimal("67.66")) ** 2).sqrt()
sig = rel / LN2

Lam = 3 * OmL * (H0 / c_l) ** 2
lP2 = hbar * G / c_l ** 3
S_nats = 3 * PI / (Lam * lP2)
S_bits = S_nats / LN2

# =====================================================================
head("A. THE MATCH, computed, in every reading")
# =====================================================================

print()
print("      S_dS = %.6e nats = %.6e bits" % (float(S_nats), float(S_bits)))
print("      log2 S[nats] = %.4f   log2 S[bits] = %.4f   (1 sigma %.4f)"
      % (float(lg(S_nats)), float(lg(S_bits)), float(sig)))
print()
print("      the candidate identities, and how tightly each holds:")
print()
print("      identity                    2^k              vs S            ratio")
print("      " + "-" * 72)
rows = [
    ("S[nats] = 2^407", 407, S_nats),
    ("S[nats] = 2^408", 408, S_nats),
    ("S[bits] = 2^407", 407, S_bits),
    ("S[bits] = 2^408", 408, S_bits),
]
for name, k, S in rows:
    two = Decimal(2) ** k
    r = two / S
    print("      %-27s %.4e   %.4e   %.4f" % (name, float(two), float(S), float(r)))

best = min(rows, key=lambda r: abs(float(Decimal(2) ** r[1] / r[2]) - 1))
print()
print("      TIGHTEST: %s, agreeing to %.2f %%"
      % (best[0], 100 * abs(float(Decimal(2) ** best[1] / best[2]) - 1)))
print("""
      So the recollection is right, and the number is good: the de Sitter
      entropy in NATS is within about one percent of 2^407, i.e. of 2^(v-1) at
      v = 408.  That is the agreement the corpus recorded and the one worth
      explaining.
""")

# =====================================================================
head("B. R228's CHAIN reproduced -- and C025's flagged inference CONFIRMED")
# =====================================================================

print("""
  R228 (ROUTES.md:44176) does not merely assert the match; it writes down where
  the number came from, verbatim:

      "S_dS ~ 10^122  ->  (log2, one significant digit, nats-read-as-bits)
       ->  v = 405  ->  (the least prime at that depth overshoots)  ->  v = 408"

  and the constants map "already carries the row `de Sitter entropy S_dS = 2^405
  | boundary dimension n | RECIPE`", which R54 "already priced `an INPUT.
  0 bits`".  Verdict: "the 'match across 122 orders' is a ROUND TRIP THROUGH THE
  MODEL'S OWN INPUT, not a prediction."

  Reproducing the arithmetic of that chain:
""")
o = lg(Decimal(10) ** 122)
print("      log2(10^122)                        = %.4f" % float(o))
print("      floor to one significant digit      = %d" % math.floor(o))
print("      cost of that floor                  = %.4f" % float(o - 405))
print("      overshoot to the least prime's depth = +3  ->  v = %d" % 408)
print()
print("      and the measured value, for contrast:")
print("      log2 S[nats] measured               = %.4f" % float(lg(S_nats)))
print("      the truncation to 10^122 discards   = %.4f in v"
      % float(lg(S_nats) - o))

print("""
  >>> AND THIS CLOSES A LOOSE END I LEFT.  C025 cell D3 observed that R228's
      "405" is reproduced exactly by log2(10^122) = 405.2752, and flagged it:
      "[INFERENCE, provenance unverified]".  R228's own text says "one
      significant digit", so the provenance is now VERIFIED against the source,
      and the inference is CONFIRMED.  The recipe's input was the round
      order-of-magnitude, sitting about 1.7 in v BELOW the propagated
      measurement, and the +3 overshoot carried the result back across that
      shortfall. <<<
""")

# =====================================================================
head("C. THE SIX READINGS ARE ONLY TWO FRACTIONAL PARTS")
# =====================================================================

print("""
  C026 enumerated three base quantities (S in nats, S in bits, the bare area)
  times two offsets.  It is worth seeing why they are not six independent
  chances to land near a power of two.  The factor of 4 between area and entropy
  is exactly 2 in log2, and the observer offset is exactly 1.  BOTH ARE INTEGER
  SHIFTS, so neither changes the fractional part.  Only the nats/bits choice
  does, and it shifts by log2(ln 2):
""")
readings = [("S nats, no offset", lg(S_nats)),
            ("S nats, offset", lg(S_nats) + 1),
            ("area,   no offset", lg(S_nats) + 2),
            ("area,   offset", lg(S_nats) + 3),
            ("S bits, no offset", lg(S_bits)),
            ("S bits, offset", lg(S_bits) + 1)]
print("      reading              log2 value    fractional part   distance to")
print("                                                           nearest int")
print("      " + "-" * 72)
for nm, val in readings:
    fr = float(val) - math.floor(float(val))
    d = min(fr, 1 - fr)
    print("      %-20s %10.4f    %.4f            %.4f" % (nm, float(val), fr, d))
print()
print("      log2(ln 2) = %.4f -- the ONLY thing that moves the fraction"
      % float(lg(LN2)))
print("""
      >>> SO THERE ARE TWO FACTS, NOT SIX.  Four readings share the fractional
          part 0.9815 and two share 0.5103.  "Several conventions land near a
          power of two" is one observation about S in nats, repeated four times
          by integer shifts that could not have changed it. <<<
""")

# =====================================================================
head("D. PRICING THE NEAR-MATCH")
# =====================================================================

fr = float(lg(S_nats)) - math.floor(float(lg(S_nats)))
d = min(fr, 1 - fr)
print()
print("      the one fact: frac(log2 S[nats]) = %.4f, i.e. %.4f from an integer"
      % (fr, d))
print("      under a uniform null the chance of landing that close is 2 x %.4f"
      % d)
print("      = %.1f %%" % (200 * d))
print("""
      Mildly surprising, not compelling -- roughly a 1-in-%d coincidence, and it
      is ONE coincidence, since cell C showed the other three near-hits are the
      same number shifted by integers.

      AND HERE IS THE PART THAT DECIDES WHAT IT IS WORTH.  The tight agreement
      attaches to the NATS reading.  Two independent lines say that reading is
      the wrong one:

        R228, in the corpus, lists the step as "nats-read-as-BITS" -- naming it
        a units slip in the very chain that produced 405;

        C029, derived independently this session, shows the boundary register is
        a BIT count because configurations are subsets (R48.5, ROUTES.md:10299
        and 11290), so equating it to a nat count is a units error.

      Under the corrected bits reading the fractional part is %.4f -- about as
      far from an integer as it is possible to be -- and the relation is not a
      near-equality at all:
""" % (round(1 / (2 * d)), float(lg(S_bits)) - math.floor(float(lg(S_bits)))))
print("        2^408 / S[bits] = %.4f, i.e. %.0f %% of headroom"
      % (float(Decimal(2) ** 408 / S_bits),
         100 * (float(Decimal(2) ** 408 / S_bits) - 1)))
print("""
      >>> THE TIGHT MATCH IS AN ARTIFACT OF THE UNITS SLIP.  Correct the slip
          and the striking one-percent agreement disappears, replaced by a
          capacity bound with 40 percent of slack.  What is remembered as the
          strongest numerical evidence for 408 is a property of a quantity the
          model should not have been using. <<<
""")

# =====================================================================
head("E. WHAT IT IS WORTH -- and the one thing that genuinely improved")
# =====================================================================

print("""
  THE MATCH IS REAL AND IT IS NOT EVIDENCE, for three separate reasons, none of
  which is a quibble about its size:

    1. IT WAS THE INPUT.  The constants map carries S_dS = 2^405 as a RECIPE
       row, priced by R54 at "an INPUT.  0 bits".  A model cannot be confirmed
       by the number it was handed.

    2. THE TIGHTNESS IS AN ARTIFACT (cell D).  It belongs to the nats reading,
       which R228 names as a slip and C029 derives away.

    3. IT COMPRESSES NOTHING.  C027 measured the ledger: about 14 bits of
       cosmological measurement in, and ZERO established values reproduced out.

  AND THE ONE THING THAT GENUINELY IMPROVED, which is worth more than the
  coincidence it replaced.  Before this session the relation S_dS <-> 2^v was a
  fit with three unfixed conventions spanning 3.5 in v against a 0.02 error bar
  -- 165 to 1, conventions over data.  C029 removed all three: the face is the
  entropy (subsets are bits), the units are bits (same audit), the rule is a
  ceiling (a register must hold what it stores), and there is no observer offset
  (a capacity is not a resolution).  What is left is

        v  >=  log2( S_dS / ln2 )  =  %.4f      hence  v = 408 if least
        robust to  +- %.0f sigma

  A DERIVATION WITH ONE ECONOMY STEP HAS REPLACED A ONE-PERCENT COINCIDENCE.
  That is a strictly better object even though it looks less impressive, because
  the coincidence was never evidence and the derivation at least has a named
  debt.  The debt is the whole remaining question, and C030 established it has
  no surviving corroboration.
""" % (float(lg(S_bits)), float((Decimal(408) - lg(S_bits)) / sig)))

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] the recollection is CORRECT: S_dS in nats is within %.2f %% of 2^407,
      i.e. of 2^(v-1) at v = 408 -- the tightest of the four candidate identities

  [B] R228's chain reproduced arithmetically (log2(10^122) = %.4f, floored to
      405 at a cost of %.4f, then +3 to 408), and C025's flagged inference is
      now CONFIRMED against R228's own words "one significant digit" -- the
      recipe's input was the round order of magnitude, ~%.1f in v below the
      propagated measurement

  [C] the six convention readings are only TWO fractional parts (%.4f and
      %.4f), because the factor of 4 and the observer offset are integer shifts
      in log2 and cannot move a fraction.  "Several readings land near a power
      of two" is ONE fact repeated four times

  [D] pricing it: frac(log2 S[nats]) sits %.4f from an integer, a %.1f %%
      coincidence under a uniform null -- mild.  And it attaches to the NATS
      reading, which R228 calls a units slip and C029 derives away; under the
      corrected BITS reading the fraction is %.4f and 2^408 exceeds S by %.0f %%.
      THE TIGHT MATCH IS AN ARTIFACT OF THE SLIP

  [E] worth: zero as evidence (it was the input, R54's "0 bits"; the tightness
      is an artifact; C027 measured 0 bits out).  But the relation itself
      improved from a fit with 3.5 of convention slack to a DERIVATION with one
      named economy step, robust to +-%.0f sigma.  A worse-looking number that
      is a better object
""" % (100 * abs(float(Decimal(2) ** 407 / S_nats) - 1),
       float(o), float(o - 405), float(lg(S_nats) - o),
       fr, float(lg(S_bits)) - math.floor(float(lg(S_bits))),
       d, 200 * d, float(lg(S_bits)) - math.floor(float(lg(S_bits))),
       100 * (float(Decimal(2) ** 408 / S_bits) - 1),
       float((Decimal(408) - lg(S_bits)) / sig)))
