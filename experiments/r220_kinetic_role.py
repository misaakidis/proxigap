#!/usr/bin/env python3
"""R220 item (c) -- is H a kinetic-shaped QUANTITY?"""
from itertools import combinations
import cmath
print("="*74); print("R220 (c) -- THE KINETIC ROLE ASSIGNMENT, TESTED"); print("="*74)

n,t=16,5
def psum(M,r,n): return sum(cmath.exp(2j*cmath.pi*r*a/n) for a in M)

print("""
STEP 1 -- R206's FOUR KILLS, CHECKED INDIVIDUALLY AGAINST THE **ROLE**
CLAIM (they killed an IDENTITY claim; this is a different type).

  KILL 1  "Q never determines H" (0 of 5 cells).
          -> DOES NOT OPPOSE THE ROLE CLAIM.  IT SUPPORTS IT: if Q is the
             potential and H the kinetic quantity, they SHOULD be
             independent functions of the configuration.  A kill of the
             identity is evidence FOR a role split.
  KILL 2  "Most ladder rungs are not Q-values."
          -> ABOUT m_l VERSUS Q.  Does not touch H.
  KILL 3  "The arguments differ in type, no map" (configuration vs layer
          index).
          -> ABOUT m_l.  H and Q SHARE the configuration argument, so
             this kill does not reach the H-role claim.
  KILL 4  "The ladder has no calibration."
          -> ABOUT m_l.  Does not touch H.

  => THE ROLE ASSIGNMENT SURVIVES ALL FOUR KILLS, AND KILL 1 ACTIVELY
     SUPPORTS IT.  R206 is not the obstacle.  So the claim must be tested
     on its own merits, which is what step 2 does.
""")

print("""
STEP 2 -- IS H ACTUALLY KINETIC-SHAPED?  THE TEST IS THE DISPERSION
WEIGHT, AND IT IS DECISIVE.

  A kinetic energy is quadratic in the momenta WITH A DISPERSION WEIGHT:
        T = sum_k w(k) |c_k|^2,   w(k) ~ k^2   (or any nonconstant w).
  H(M) = sum_{r<=q} |p_r(M)|^2 is quadratic in the spectral amplitudes
  WITH FLAT WEIGHT -- the corpus banks it verbatim: "H(M) = sum_{r<=q}
  |1hat_M(r)|^2 gives EVERY BAND ROW COEFFICIENT EXACTLY 1".
""")
# Parseval: the FULL flat sum is constant
print("     M (t=5 subsets of Z/16)      sum_{r=0}^{n-1}|p_r|^2   H(band q=3)")
print("     "+"-"*66)
for M in list(combinations(range(n),t))[:6]:
    full=sum(abs(psum(M,r,n))**2 for r in range(n))
    band=sum(abs(psum(M,r,n))**2 for r in range(1,4))
    print(f"     {str(M):<28} {full:>10.4f}            {band:>8.4f}")
print(f"""
     THE FULL FLAT SUM IS CONSTANT (= n*t = {n*t}) BY PARSEVAL -- IT DOES
     NOT DEPEND ON THE CONFIGURATION AT ALL.  So a flat quadratic in the
     spectral coordinates carries NO dynamical content whatsoever; H
     varies ONLY because it is RESTRICTED to the band.

     => H MEASURES HOW MUCH SPECTRAL WEIGHT SITS INSIDE THE BAND.  THAT
        IS A LOCALIZATION MEASURE, WHICH IS EXACTLY WHAT THE BANKED ROW
        ALREADY SAYS -- "MASS IS THE ENERGETIC PRICE OF LOCALIZATION".

     => AND IT IS NOT KINETIC.  A kinetic quantity needs a DISPERSION
        RELATION -- a nonconstant w(k) saying that different momenta cost
        differently.  THE CRYSTAL'S BAND WEIGHT IS FLAT BY CONSTRUCTION
        (every coefficient exactly 1), SO THERE IS NO DISPERSION AND
        THEREFORE NO KINETIC CONTENT.  Being quadratic in momentum-
        indexed coordinates is NECESSARY for a kinetic energy and is not
        SUFFICIENT: the weight is what makes it kinetic, and ours is
        absent.
""")
