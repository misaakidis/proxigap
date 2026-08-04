#!/usr/bin/env python3
"""
R236 -- SESSION CONNECTIONS.  The flagship (chaos = universal hashing) is
type-checked term for term, since the brief says bank ONLY if it types as
an identity.

  A. THE PROBABILITY SPACES.  The universal-hash collision bound averages
     over the CHOICE OF HASH (the multiplier a) for FIXED inputs; the
     whiteness/equipartition identity averages over the CONFIGURATION for
     a FIXED row.  Different spaces -> not the same statement.
  B. THE MAP.  The corpus's fold on the domain is x -> 2x (R52's
     2^k-power map; 2-adic, contractive).  Multiply-shift hashing keeps
     the HIGH bits, (a*x mod 2^w) >> (w-M) -- an archimedean truncation.
     Different maps.
  C. THE VACUITY PATTERN: do all three candidate instances type?
"""

from itertools import combinations
from math import comb, gcd
import random
import cmath


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ----------------------------------------------------------------- section A
rule("A. THE TWO PROBABILITY SPACES -- AND THEY ARE DIFFERENT")

w, M = 8, 3            # word size, output bits
mask = (1 << w) - 1
odds = [a for a in range(1, 1 << w) if a % 2 == 1]


def hsh(a, x):
    return ((a * x) & mask) >> (w - M)


print(f"  UNIVERSAL (multiply-shift) HASH: h_a(x) = (a*x mod 2^{w}) >> "
      f"{w - M},  a odd")
print(f"  The bound is over the CHOICE OF a, for FIXED x != y:")
print()
print("      (x,y)      Pr_a[h_a(x) = h_a(y)]      bound 2/2^M = "
      f"{2/2**M:.4f}")
for (x, y) in ((1, 2), (3, 11), (5, 37), (7, 200)):
    col = sum(1 for a in odds if hsh(a, x) == hsh(a, y)) / len(odds)
    print(f"     ({x:3d},{y:3d})   {col:.4f}                  "
          f"{'OK' if col <= 2/2**M + 1e-9 else 'over'}")
print()
print("  -> THE RANDOMNESS IS OVER THE HASH FUNCTION.  x and y are fixed;")
print("     the average is over the GAUGE PARAMETER a.")

print()
print("  THE WHITENESS / EQUIPARTITION IDENTITY (R175b): "
      "E|chat(r)|^2 = t(n-t)/(n-1)")
print("  The expectation is over the CONFIGURATION (uniform t-subsets),")
print("  for a FIXED row r != 0.  Verified:")
print()
for (n, t) in ((8, 3), (12, 5), (16, 6)):
    pred = t * (n - t) / (n - 1)
    subs = list(combinations(range(n), t))
    for r in (1, 2, 3):
        tot = 0.0
        for s in subs:
            v = sum(cmath.exp(-2j * cmath.pi * r * x / n) for x in s)
            tot += abs(v) ** 2
        meas = tot / len(subs)
        print(f"    (n={n:2d},t={t}) r={r}: E|chat|^2 = {meas:.6f}   "
              f"predicted t(n-t)/(n-1) = {pred:.6f}   "
              f"match={abs(meas-pred) < 1e-9}")
print()
print("  -> THE RANDOMNESS IS OVER THE OBJECT.  r is fixed; the average is")
print("     over CONFIGURATIONS.")
print()
print("  VERDICT ON THE LOAD-BEARING CHECK: THE COLLISION BOUND IS NOT")
print("  LITERALLY THE EQUIPARTITION IDENTITY.  One averages over the GAUGE")
print("  (the unit multiplier) with the object fixed; the other averages over")
print("  the OBJECT with the row fixed.  Same word 'uniform', two different")
print("  probability spaces -- the collect-by-* family's own error shape,")
print("  applied to a measure rather than to a numeral.")

# ----------------------------------------------------------------- section B
rule("B. THE MAP -- THE SHIFT IS NOT THE FOLD (AND THEY SIT AT TWO PLACES)")

print("  THE CORPUS'S FOLD ON THE DOMAIN (R52, verbatim): 'the k-tick past of")
print("  a point is exactly the fibre of the 2^k-POWER MAP, x*mu_{2^k}'.")
print("  Multiplicatively z -> z^2; additively on Z/2^v that is x -> 2x.")
print()
v = 5
nn = 1 << v
print(f"  x -> 2x mod 2^{v} (the fold), first 8 points:")
print(f"    {[ (2*x) % nn for x in range(8) ]}")
print(f"  x -> x >> 2 (the hash's shift), first 8 points:")
print(f"    {[ x >> 2 for x in range(8) ]}")
print()
print("  THE FOLD MULTIPLIES BY 2 -- it appends a low zero bit and loses the")
print("  TOP bit (nilpotent: 2^v x = 0, the 2-adic contraction R174 names).")
print("  THE HASH SHIFTS RIGHT -- it KEEPS THE TOP bits and discards the low")
print("  ones, which is exactly WHY multiply-shift works (the high bits of")
print("  a*x are the well-mixed ones).  These are opposite ends of the word.")
print()
print("  AND THAT IS THE TWO-PLACES SPLIT, WHICH THE NOTE'S OWN section 1f")
print("  ALREADY NAMES: the doubling map is CHAOTIC archimedeanly and")
print("  CONTRACTIVE 2-adically (R174).  The hash uses the ARCHIMEDEAN")
print("  truncation (high bits, where mixing lives); the crystal's fold uses")
print("  the 2-ADIC structure (low bits, where the tower lives).  SO THE")
print("  'term-for-term' IDENTIFICATION CROSSES PLACES AT ITS FIRST TERM.")
print()
print("  WHAT IS TRUE AND SURVIVES: the multiplier a IS a unit of Z/2^w, so")
print("  'the odd multiplier is a unit twist' is EXACT -- R227 measured that")
print("  every odd ratio acts by a unit and is therefore GAUGE, and R221/R177")
print("  bank the torsor.  That single term types; the other three do not.")
uni = all(gcd(a, 1 << w) == 1 for a in odds)
print(f"  (check: every odd a is a unit mod 2^{w}? {uni})")

# ----------------------------------------------------------------- section C
rule("C. THE VACUITY PATTERN -- DO ALL THREE INSTANCES TYPE?")

print("  CANDIDATE ROW: 'a tool that computes what the crystal already")
print("  exhibits in closed form is VACUOUS on the crystal'.")
print()
print("  INSTANCE 1 -- ORNSTEIN (R211).  TYPES.  R211: the theorem's power is")
print("    for systems Bernoulli ABSTRACTLY, but 'the doubling map's")
print("    conjugacy IS the binary expansion, so THE THEOREM INPUTS THE")
print("    CONJUGACY AND OUTPUTS IT'.  Tool computes a conjugacy; crystal")
print("    exhibits it in closed form.  VACUOUS.")
print()
print("  INSTANCE 2 -- ABELIAN HSP (R235).  TYPES.  The tool finds a hidden")
print("    subgroup; the crystal's subgroup lattice is a CHAIN with every")
print("    member mu_{2^j} = <2^{v-j}>, written down by formula.  Tool")
print("    computes a subgroup; crystal exhibits it in closed form.  VACUOUS.")
print()
print("  INSTANCE 3 -- THE HOLOGRAPHIC MATCH (R228).  DOES **NOT** TYPE, AND")
print("    THIS IS THE ADJUDICATION.  R228's finding is that v = 408 was SET")
print("    FROM S_dS -- a CALIBRATION, a round trip through the model's own")
print("    INPUT.  That is not a classification tool returning its input; it")
print("    is a PARAMETER returning the datum it was fitted to.  No external")
print("    theorem is involved and nothing is 'exhibited in closed form'.")
print("    IT BELONGS TO R232's PROVENANCE AXIS (a finite match whose value")
print("    was an input), NOT to the vacuity pattern.")
print()
print("  SO THE ROW HAS **TWO** WORKED INSTANCES, NOT THREE -- and saying so")
print("  is what keeps it testable rather than elastic.")
print()
print("  IS IT JUST 'THE CRYSTAL IS EXPLICIT' RESTATED?  NO, AND THE")
print("  DIFFERENCE IS THE IMPLICATION'S DIRECTION.  'The crystal is explicit'")
print("  is a property of the object.  THE ROW IS A CONDITIONAL ABOUT TOOLS:")
print("    IF a theorem's HYPOTHESIS is a structure the crystal exhibits in")
print("    closed form, THEN its CONCLUSION is already available and the")
print("    theorem supplies nothing.")
print("  That is a USABLE PREDICTOR: given a candidate external theorem, look")
print("  at what it takes as input; if the crystal hands that input over for")
print("  free, predict vacuity BEFORE importing it.")
print()
print("  SCOPE, STATED PRECISELY SO IT CAN BE TESTED PROSPECTIVELY:")
print("   * it applies to CLASSIFICATION-TYPE results (theorems whose output")
print("     is an invariant, a conjugacy, a subgroup, a normal form);")
print("   * it does NOT apply to theorems that output a BOUND or an")
print("     INEQUALITY on a quantity the crystal does not already know;")
print("   * it predicts VACUITY (no new content), NOT falsity;")
print("   * failure mode that would REFUTE it: an external classification")
print("     theorem whose input the crystal exhibits in closed form, which")
print("     nevertheless yields a constraint the corpus did not already have.")

rule("BIT-GAIN 0.0000 -- connections, two stitches, one refused identity")
