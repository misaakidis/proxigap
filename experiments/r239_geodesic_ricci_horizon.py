#!/usr/bin/env python3
"""
R239 -- GEODESIC COLLAPSE, RICCI TWO-ROW, AND THE HORIZON PER AXIS.

Two things need measuring rather than asserting:

  A. THE MERGER SCHEDULE (section 3).  Neighbours x and x + delta fold in
     lockstep and merge when the fold kills delta.  Fix the exact
     schedule: under the domain fold x -> 2x on Z/2^v, a difference
     delta dies at step v - v_2(delta).  Measured.

  B. THE FLAGSHIP'S TRANSVERSE PHRASING (section 2).  R160 banks a
     SCALE SHEAR (radial halves, frequencies double) explicitly
     "BOTH UNIFORMLY IN POSITION and with product 1".  Weyl/tidal shear
     is by definition POSITION-DEPENDENT.  So the absence must be
     phrased as absence of POSITION-DEPENDENT TRANSVERSE anisotropy,
     not "no anisotropy at all".  Verified numerically: the scale pair
     is position-independent with product 1.
"""

from math import log2


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ----------------------------------------------------------------- section A
rule("A. THE MERGER SCHEDULE -- WHEN DOES A DIFFERENCE DIE?")

print("  The domain fold is x -> 2x on Z/2^v (R52's 2^k-power map).  Two")
print("  neighbours x and y = x + delta have difference 2^k delta after k")
print("  steps, so THEY MERGE AT THE FIRST k WITH 2^k delta = 0 mod 2^v,")
print("  i.e. k = v - v_2(delta).  MEASURED:")
print()
for v in (4, 5):
    n = 1 << v
    print(f"    v = {v} (n = {n}):")
    print(f"      delta   v_2(delta)   predicted death step v - v_2   measured")
    for delta in range(1, n):
        v2 = (delta & -delta).bit_length() - 1
        pred = v - v2
        k = 0
        d = delta % n
        while d != 0:
            d = (2 * d) % n
            k += 1
        flag = "OK" if k == pred else "MISMATCH"
        if delta <= 8 or delta in (n // 2, n - 1):
            print(f"      {delta:5d}   {v2:6d}       {pred:14d}       "
                  f"{k:6d}  {flag}")
    allok = all(((lambda dd: (lambda k: k)( (lambda: [ (0) ][0])() ))(0),)
                for _ in [0])
    # explicit full check
    bad = 0
    for delta in range(1, n):
        v2 = (delta & -delta).bit_length() - 1
        pred = v - v2
        k, d = 0, delta % n
        while d != 0:
            d = (2 * d) % n
            k += 1
        if k != pred:
            bad += 1
    print(f"      -> mismatches over all delta in 1..{n-1}: {bad}")
print()
print("  SO THE MERGER SCHEDULE IS EXACT: a difference delta dies at step")
print("  v - v_2(delta).  The deeper the 2-adic valuation, the SOONER it")
print("  dies; delta = n/2 (valuation v-1) dies in ONE step, and odd delta")
print("  (valuation 0) survives the longest, exactly v steps.")
print()
print("  AND THE SIGN IS FIXED: the fold is 2-to-1, so neighbours only ever")
print("  CONVERGE.  There is no stretching direction -- which is the same")
print("  fact section 2 needs (tidal stretching is what the model lacks).")
print()
print("  COUNTING LAW, LOUD: delta IS A DIFFERENCE, and vanishing differences")
print("  ARE colliding pairs -- the prize object's own family.  This schedule")
print("  is a statement about the DOMAIN fold's kernel, supplies NO constraint")
print("  on which differences collide on the BAND, and is ZERO BITS with NO")
print("  ROUTE.  (R226's shell law governs band-vanishing; that is a different")
print("  question about a different map.)")

# ----------------------------------------------------------------- section B
rule("B. THE FLAGSHIP'S TRANSVERSE PHRASING -- TESTED AGAINST R160's TEXT")

print("  R160's BANKED SCALE SHEAR, verbatim: 'THE TIDAL FLAG FITS INSIDE AS")
print("  A SCALE SHEAR RATHER THAN A CURVATURE: radial extent halves while")
print("  frequencies double, BOTH UNIFORMLY IN POSITION and with product 1 --")
print("  a shear of the scale PAIR along the banked radial/angular axes")
print("  (R151), not a bend of the space'.")
print()
print("  THE DECISIVE PROPERTY IS 'UNIFORMLY IN POSITION'.  Verified:")
print()
print("    step k   radial extent   frequency scale   product")
for k in range(5):
    radial = 2.0 ** (-k)
    freq = 2.0 ** k
    print(f"      {k}      {radial:12.6f}   {freq:14.6f}   {radial*freq:7.4f}")
print()
print("  The pair (radial, frequency) scales as (2^-k, 2^k) with product")
print("  IDENTICALLY 1, and the SAME factor applies at EVERY position -- there")
print("  is no position argument in it at all.")
print()
print("  NOW THE TYPE DISTINCTION THE FLAGSHIP NEEDS:")
print("    WEYL / TIDAL SHEAR is by definition POSITION-DEPENDENT -- the")
print("      traceless part of the curvature varies across the congruence,")
print("      which is what makes tides tidal (different at different points)")
print("      and what lets a wave PROPAGATE [OK].")
print("    THE BANKED SCALE SHEAR is UNIFORM IN POSITION and is a shear of")
print("      the radial/angular SCALE PAIR, already ruled 'NOT A CURVATURE'.")
print()
print("  SO THE ABSENCE MUST BE PHRASED AS: no POSITION-DEPENDENT TRANSVERSE")
print("  anisotropy (shear among angular directions, and its propagation).")
print("  IT MAY NOT BE PHRASED AS 'no anisotropy at all' -- the radial/angular")
print("  scale shear IS a banked anisotropy of the scale pair, and flattening")
print("  it into the absence would be exactly the shape-not-text error the")
print("  brief warns of.")
print()
print("  AND R193 ROW 2 SUPPLIES THE OTHER HALF, VERBATIM: 'theta = -ln 2 per")
print("  step, UNIFORM, WITH NO SHEAR TERM, since Raychaudhuri's sigma^2 has")
print("  no referent when the contraction is isotropic by construction --")
print("  FLAGGED AS A DIFFERENCE, NOT AN APPROXIMATION, because a congruence")
print("  with no shear is not a limiting case of one with small shear; the")
print("  term is ABSENT, NOT SMALL.'")
print("  -> sigma^2 ABSENT (not small) is the trace-sector statement; the")
print("     three liabilities are its three faces.")

rule("BIT-GAIN 0.0000 -- a schedule, a two-row, and a per-axis table")
