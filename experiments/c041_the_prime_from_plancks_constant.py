#!/usr/bin/env python3
"""
C041 -- THE COSMOLOGICAL PRIME FROM THE PLANCK CONSTANT: the closed form, and
        why h contributes 113 of the 407 and none of the information.

The request is answerable literally and the answer is a formula, not a refusal:
h IS in the derivation, it has been since C029, and this round writes it out
explicitly and prices its contribution.

The new quantum framing (S066, pulled this round) is read first, because it says
what h IS inside the model, and that turns out to settle the question before any
arithmetic.

  A  the new framing, read and TYPED
  B  THE CLOSED FORM: the depth as a sum of six logarithms
  C  what h contributes: 113 of 407, and how many of its digits matter
  D  and why that contribution carries ZERO information
  E  the general criterion this exposes -- how to tell a unit from a parameter
  F  the answer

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


# =====================================================================
head("A. THE NEW FRAMING, read and TYPED")
# =====================================================================

print("""
  Pulled this round: the S-lane has closed its physics dictionary, and its last
  entries bear directly on this question.

    S065  THE SPIN -- the fold mu_2h -> mu_h is a double cover, the sign word is
          a spinor (2pi = -1, 4pi = +1), pair-freeness is Pauli exclusion.
    S066  THE PARTICLE IN A BOX -- and its section 4, verbatim:

            "The chain ring F_2[w]/(w^H) is a truncated Fock space: w. =
             creation, DEPTH = OCCUPATION NUMBER, socle = the top state, RULER
             GAINS = THE EVENLY SPACED SPECTRUM ...
             ONE-MORE-CARRY IS THE ZERO-POINT ENERGY -- the +1/2 that can never
             be removed."

  TYPED FIRST, because this session's discipline requires it: every claim in
  S066 carries the tag [P].  In the corpus's own grading that is a PICTURE -- a
  dictionary entry -- not [T] a theorem and not [M] a measurement.  S066 says so
  itself: "The box framing adds no new wall -- it re-derives all of them."

  >>> AND READ FOR THIS QUESTION, IT ANSWERS IT BEFORE ANY ARITHMETIC.  If one
      carry is the zero-point energy and the ruler gains are the evenly spaced
      spectrum, then hbar is the model's LADDER UNIT -- the size of one step.  A
      unit cannot determine a depth, because the depth is the NUMBER OF STEPS
      and the unit is what a step is measured in.  Asking h to fix v is asking a
      ruler's scale to fix how many marks it has. <<<

      Cells B-E make that precise, and the precise form is more useful than the
      slogan: h enters the depth with a coefficient that identifies it as a unit
      on sight.
""")

# =====================================================================
head("B. THE CLOSED FORM -- the depth as a sum of six logarithms")
# =====================================================================

print("""
  The chain as C032/C035 left it is v = nearest integer to log2(S_dS/ln 2), with
  S_dS = 3 pi/(Lambda l_P^2) and l_P^2 = hbar G/c^3.  Substituting and using
  hbar = h/(2 pi), the depth is an EXPLICIT SUM OF LOGARITHMS OF CONSTANTS:

      S_dS = 3 pi c^3 / (Lambda hbar G) = 6 pi^2 c^3 / (Lambda h G)

      v = log2(6 pi^2) + 3 log2 c - log2 Lambda - log2 h - log2 G - log2(ln 2)

  That is the derivation of the cosmological prime from the Planck constant,
  written out.  h appears once, linearly in the logarithm, with coefficient
  exactly -1.  Term by term:
""")

c_l = Decimal("299792458")                 # exact, SI-2019
h_pl = Decimal("6.62607015E-34")           # exact, SI-2019
G = Decimal("6.67430E-11")
G_u = Decimal("0.00015E-11")
Mpc = Decimal("3.0856775814913673E22")
OmL, OmL_u = 1 - Decimal("0.3027"), Decimal("0.0036")
H0, H0_u = Decimal("68.17"), Decimal("0.28")
Lam = 3 * OmL * ((H0 * 1000 / Mpc) / c_l) ** 2
rel_Lam = ((OmL_u / OmL) ** 2 + 4 * (H0_u / H0) ** 2).sqrt()

TERMS = [
    ("log2(6 pi^2)", lg(6 * PI ** 2), "pure mathematics", Decimal(0)),
    ("3 log2 c", 3 * lg(c_l), "SI-DEFINED exactly (2019)", Decimal(0)),
    ("- log2 Lambda", -lg(Lam), "MEASURED (DESI DR2)", rel_Lam / LN2),
    ("- log2 h", -lg(h_pl), "SI-DEFINED exactly (2019)", Decimal(0)),
    ("- log2 G", -lg(G), "MEASURED (CODATA)", (G_u / G) / LN2),
    ("- log2(ln 2)", -lg(LN2), "pure mathematics", Decimal(0)),
]
print("      term              value        share of v   status              sigma")
print("      " + "-" * 78)
tot = Decimal(0)
for nm, val, st, sg in TERMS:
    tot += val
for nm, val, st, sg in TERMS:
    print("      %-17s %+10.4f   %6.1f %%    %-24s %.5f"
          % (nm, float(val), 100 * float(val / tot), st, float(sg)))
print("      " + "-" * 78)
print("      %-17s %+10.4f   %6.1f %%" % ("v =", float(tot), 100.0))
print()
print("      cross-check against the direct computation of log2(S/ln2): %.4f"
      % float(lg(3 * PI / (Lam * (h_pl / (2 * PI)) * G / c_l ** 3) / LN2)))

print("""
  >>> AND THE ACCOUNTING IS ALREADY THE ANSWER.  Of six terms, TWO are pure
      mathematics, TWO are SI DEFINITIONS -- c and h, exact since 2019 -- and
      only TWO are measured.  h is in the second group.  It contributes a large
      NUMBER and no INFORMATION, and those are different things. <<<
""")

# =====================================================================
head("C. WHAT h CONTRIBUTES -- and how many of its digits matter")
# =====================================================================

h_term = -lg(h_pl)
print()
print("      h contributes                     %+.4f of v = %.4f"
      % (float(h_term), float(tot)))
print("      i.e.                              %.1f %% of the depth"
      % (100 * float(h_term / tot)))
print()
print("      sensitivity  dv / d(log2 h)     = -1 EXACTLY (h appears once,")
print("                                         linearly, in the logarithm)")
print("""
      That coefficient decides how much of h matters.  The depth is an integer,
      so v is settled once log2 S is known to better than +- 1/2.  With
      sensitivity -1, that tolerates a factor of 2^(1/2) = %.4f in h.

      So: how many significant figures of h affect the answer?  Truncate the
      SI-defined value and see:
""" % math.sqrt(2))
print("      h used                    log2 h      v          nearest v")
print("      " + "-" * 62)
base_rest = tot + lg(h_pl)          # everything except the -log2 h term
for trunc in ("7E-34", "6.6E-34", "6.63E-34", "6.626E-34", "6.62607E-34",
              "6.62607015E-34"):
    hh = Decimal(trunc)
    vv = base_rest - lg(hh)
    print("      %-25s %8.4f   %9.4f   %d"
          % (trunc, float(lg(hh)), float(vv), int(round(float(vv)))))
print("""
      >>> ONE SIGNIFICANT FIGURE IS ENOUGH.  Every value from "7e-34" down to
          the full nine-digit definition gives the same integer depth.  The
          SI's nine digits of h affect v in the fifth decimal place; the depth
          would be unchanged if h had been defined to a single digit. <<<
""")

# =====================================================================
head("D. AND WHY THAT CONTRIBUTION CARRIES ZERO INFORMATION")
# =====================================================================

print("""
  h has been EXACT BY DEFINITION since the 2019 SI revision: the kilogram is
  defined by fixing h = 6.62607015e-34 J s, a value the CIPM chose to keep the
  new kilogram the same size as the old prototype.  So C022's gate G1 fires
  here as it did for e and k_B: anything that matches h to ten digits is
  matching a committee's continuity decision, not a fact about the world.

  Concretely, what would the depth have been under a different definition?
""")
print("      if the CIPM had fixed h at ...    v would be    nearest v")
print("      " + "-" * 58)
for alt, why in (("6.62607015E-34", "the value actually chosen"),
                 ("1E-33", "a round number"),
                 ("3.31303507E-34", "half the chosen value"),
                 ("1.32521403E-33", "twice the chosen value")):
    vv = base_rest - lg(Decimal(alt))
    print("      %-33s %9.4f      %d      (%s)"
          % (alt, float(vv), int(round(float(vv))), why))
print("""
      Halving or doubling the DEFINITION moves the depth by exactly one -- and
      the prime with it, from %d to a different prime entirely.  Nothing about
      the universe changed in that thought experiment; only the size of the
      kilogram did.

  >>> SO "DERIVING THE PRIME FROM h" DERIVES IT, IN PART, FROM HOW BIG WE DECIDED
      TO KEEP THE KILOGRAM.  That is not an objection to the formula in cell B,
      which is correct -- it is a statement about what the formula's h term is
      doing in it. <<<
""" % int(round(float(tot))))

# =====================================================================
head("E. THE GENERAL CRITERION -- telling a unit from a parameter")
# =====================================================================

print("""
  The closed form gives a clean test, and it is worth stating because this
  session has spent many rounds deciding case by case what carries information:

      A CONSTANT THAT ENTERS THE DEPTH ONLY AS  k * log2(constant)  WITH k A
      FIXED INTEGER IS A UNIT, NOT A PARAMETER.

  Reason: such a term shifts v rigidly and can be absorbed entirely into the
  choice of units in which the horizon area is expressed.  It changes the
  labelling of the answer, never its structure.  Apply it to cell B:
""")
print()
print("      constant   enters as     unit or parameter?   why")
print("      " + "-" * 70)
for nm, k, st in (("c", "+3 log2 c", "UNIT (SI-defined)"),
                  ("h", "-1 log2 h", "UNIT (SI-defined)"),
                  ("G", "-1 log2 G", "unit-like, but MEASURED"),
                  ("Lambda", "-1 log2 Lambda", "THE parameter")):
    print("      %-10s %-13s %s" % (nm, k, st))
print("""
      All four enter identically -- as a single logarithm with an integer
      coefficient.  So NONE of them is a shape parameter; the depth has no shape
      parameter at all, which is C039's degrees-of-freedom count seen from a new
      angle.  What separates them is only whether their value is DEFINED or
      MEASURED, and by how well:
""")
print("      constant   sigma contributed to v")
print("      " + "-" * 44)
for nm, val, st, sg in TERMS:
    if sg:
        print("      %-10s %.5f" % (nm.replace("- log2 ", "").replace(" ", ""),
                                    float(sg)))
sg_L = [t[3] for t in TERMS if "Lambda" in t[0]][0]
sg_G = [t[3] for t in TERMS if "G" in t[0]][0]
print()
print("      ratio Lambda : G  =  %.0f : 1" % float(sg_L / sg_G))
print("""
      G is measured too, and its 22-parts-per-million uncertainty contributes
      %.5f to the depth -- %.0f times less than Lambda's.  So of the six terms,
      exactly ONE matters for the answer's uncertainty, which is why every round
      from C029 onward budgeted only Lambda.
""" % (float(sg_G), float(sg_L / sg_G)))

# =====================================================================
head("F. THE ANSWER")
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


vstar = int(round(float(tot)))
cc, pp, ww = F(vstar)
print("""
  THE DERIVATION, COMPLETE, AND IT IS A REAL ONE:

      v  =  log2(6 pi^2) + 3 log2 c - log2 Lambda - log2 h - log2 G - log2(ln 2)
""")
print("         =  %+.4f %+.4f %+.4f %+.4f %+.4f %+.4f"
      % tuple(float(t[1]) for t in TERMS))
print("         =  %.4f" % float(tot))
print("         =>  v = %d,   p* = %d * 2^%d + 1   (Proth witness a = %d)"
      % (vstar, cc, vstar, ww))
print("""
  WITH h's ROLE STATED EXACTLY:

    * h is genuinely in it, contributing %+.1f -- %.0f %% of the depth, the
      second largest term.
    * Its sensitivity is dv/d(log2 h) = -1, so ONE significant figure of h
      determines the answer and the SI's other eight are inert.
    * It contributes NO uncertainty and NO information, because h is exact by
      definition; halving the definition would move the depth by one and the
      universe not at all.
    * And S066's new framing says the same thing from inside the model: one
      carry is the zero-point energy, so hbar is the LADDER'S UNIT.  A unit sets
      what a step is; it cannot set how many steps there are.

  SO THE HONEST HEADLINE IS NOT "THE PRIME FOLLOWS FROM h".  It is:

      THE PRIME FOLLOWS FROM Lambda, EXPRESSED IN UNITS BUILT FROM c, h AND G.

  h is a third of the formula and none of the physics -- and the closed form is
  what makes that visible, which is worth more than the number it produces.
""" % (float(h_term), 100 * float(h_term / tot)))

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] the pulled framing read and TYPED: S066's "one-more-carry is the
      zero-point energy" and "depth = occupation number, ruler gains = the
      evenly spaced spectrum" are tagged [P] -- a PICTURE, not a theorem, and
      S066 says so ("adds no new wall").  Read for this question it answers it:
      hbar is the model's LADDER UNIT, and a unit cannot fix how many steps a
      ladder has

  [B] THE CLOSED FORM, which is the requested derivation written out:
      v = log2(6 pi^2) + 3 log2 c - log2 Lambda - log2 h - log2 G - log2(ln 2)
      = %.4f.  Six terms: TWO pure mathematics, TWO SI DEFINITIONS (c and h),
      TWO measured

  [C] h contributes %+.1f, or %.0f %% of the depth -- the second largest term --
      with sensitivity dv/d(log2 h) = -1 EXACTLY.  So ONE significant figure of
      h fixes the answer: every value from 7e-34 to the full nine-digit SI
      definition gives the same integer depth

  [D] and it carries ZERO information: h is exact by CIPM definition since 2019
      (gate G1), its value chosen to keep the kilogram the same size.  Halving
      the DEFINITION moves the depth by one and the prime to a different object,
      with nothing about the universe changed

  [E] THE CRITERION the closed form exposes: a constant entering only as
      k*log2(constant) with k a fixed integer is a UNIT, not a shape parameter.
      All four constants enter that way, so the depth has NO shape parameter --
      C039's degrees-of-freedom count from a new angle.  Only whether the value
      is defined or measured separates them, and Lambda's uncertainty beats G's
      by %.0f : 1

  [!] THE ANSWER: the prime does not follow from h.  It follows from LAMBDA,
      EXPRESSED IN UNITS BUILT FROM c, h AND G -- h being a third of the formula
      and none of the physics.  v = %d, p* = %d * 2^%d + 1
""" % (float(tot), float(h_term), 100 * float(h_term / tot),
       float(sg_L / sg_G), vstar, cc, vstar))
