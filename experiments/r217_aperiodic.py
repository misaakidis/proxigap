#!/usr/bin/env python3
"""R217 -- the aperiodic composition: typing the 8s."""
from fractions import Fraction
print("="*74); print("R217 -- TYPING THE COMPOSITION"); print("="*74)

# Pell / half-companion
P=[0,1]; H=[1,1]
for k in range(2,14):
    P.append(2*P[-1]+P[-2]); H.append(H[-1]+2*P[k-1])
print("\n  n :  P_n     H_n      (1+sqrt2)^n = H_n + P_n sqrt2")
for n in range(1,11):
    print(f"  {n:<3}  {P[n]:<7} {H[n]}")
print(f"\n  P_8 = {P[8]}, H_8 = {H[8]}  -> 408 and 577.  SOURCED on the Pell page.")

# verify the identity exactly in Z[sqrt2]
a,b=1,1   # a + b sqrt2
for _ in range(7):
    a,b = a+2*b, a+b
print(f"  (1+sqrt2)^8 computed in Z[sqrt2]: {a} + {b} sqrt2  -> matches: "
      f"{(a,b)==(H[8],P[8])}")

# substitution matrices
def mateig(M):
    (p,q),(r,s)=M
    tr=p+s; det=p*s-q*r
    disc=tr*tr-4*det
    return tr,det,disc
for name,M in [("Pell/silver substitution [[1,2],[1,1]]",((1,2),(1,1))),
               ("A5 inflation sigma^2  [[3,2],[4,3]]",((3,2),(4,3)))]:
    tr,det,disc=mateig(M)
    print(f"\n  {name}: trace {tr}, det {det}, disc {disc}")
    print(f"     eigenvalues = ({tr} +- sqrt({disc}))/2")
print("     -> 1 +- sqrt2 and 3 +- 2 sqrt2 = (1 +- sqrt2)^2.  CONSISTENT.")

# zeta_8
import cmath
z=cmath.exp(2j*cmath.pi/8)
print(f"\n  zeta_8 + zeta_8^-1 = {(z+1/z).real:.10f}  = sqrt2 "
      f"({abs((z+1/z).real-2**0.5)<1e-12})   [R173's banked identity]")

print("""
==============================================================================
THE TYPING -- AND THE THREE 8s COLLAPSE TO TWO
==============================================================================

  8 #1  THE SYMMETRY ORDER.  Ammann-Beenker has 8-FOLD rotational symmetry.
        TYPE: the order of a rotation, i.e. an element of a point group.
        ITS LINK TO sqrt2 IS STRUCTURAL AND SOURCED-ADJACENT: zeta_8 +
        zeta_8^{-1} = sqrt2 exactly (R173), so an 8-fold symmetry FORCES
        sqrt2 into the relevant ring, hence the silver ratio 1+sqrt2 as the
        fundamental unit, hence Pell numbers as its power coefficients.
        THIS ARROW IS REAL.

  8 #2  THE POWER INDEX in (1+sqrt2)^8.
  8 #3  THE PELL INDEX in P_8 = 408.
        THESE TWO ARE THE SAME 8 BY DEFINITION, not two facts:
        (1+sqrt2)^n = H_n + P_n sqrt2 is an IDENTITY, so the n-th power and
        the n-th Pell number carry the same index necessarily.  THE BRIEF'S
        "THREE 8s" ARE TWO.

  AND THE TWO SURVIVORS ARE OF DIFFERENT TYPES WITH NO MAP BETWEEN THEM:
        #1 is A ROTATIONAL ORDER (an element's order in a point group);
        #2/#3 is AN INDEX INTO A SEQUENCE (which power one happens to take).
  NOTHING about 8-fold symmetry selects the EIGHTH power.  A 12-fold tiling
  would still have SOME inflation power, and the corpus's 408 would still sit
  at Pell index 8.  THE NUMERAL AGREEMENT IS A COINCIDENCE OF INDEXING.

  => THE CHAIN THAT IS SOURCED AND REAL:
        8-fold symmetry -> sqrt2 -> silver ratio -> Pell numbers.
     => THE STEP THAT IS NOT:
        ... -> WHY INDEX 8?  Nothing supplies it, and 408/577 appear on
        NONE of the tiling/silver/quasicrystal pages.  The attachment is the
        corpus's own, and R134 already priced 408's Pell membership as
        NULL-ORDINARY.
""")
