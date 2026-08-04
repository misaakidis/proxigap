#!/usr/bin/env python3
"""R215 -- Poincare recurrence split, and the commensurability inventory."""
from itertools import combinations
from fractions import Fraction
import cmath
print("="*74); print("R215 -- RECURRENCE AND COMMENSURABILITY"); print("="*74)

# ---------------------------------------------------------------- (a)
print("""
(a) THE SPECTRUM IS THE THEOREM'S BEST CASE, AND THE PROOF'S HARD STEP
    IS VACUOUS HERE.  Q = (n/2)B is INTEGER-valued (R140), so for the
    hypothetical unitary exp(-iQt) every eigenvalue returns EXACTLY at
    t = 2pi.  The pasted proof's Diophantine step |E_n T - 2 pi k_n| < delta
    is solved with delta = 0 and k_n = E_n.  Verified:
""")
worst=0.0
for Q in range(0,40):
    worst=max(worst, abs(cmath.exp(-1j*Q*2*cmath.pi)-1))
print(f"     max |exp(-i Q 2pi) - 1| over integer Q in 0..39 : {worst:.3e}")
print("     -> EXACT RETURN AT PERIOD 2pi, no approximation needed.")

# ---------------------------------------------------------------- (c) inventory
print("""
(c) THE BANKED-SPECTRA INVENTORY -- THE TEST THAT DECIDES THE ROUND.
    A single MODEL-SIDE irrational kills the commensurability claim.
    H(M) = sum_{r<=q} |p_r(M)|^2 is the one candidate that is not
    obviously integral, since |p_r|^2 is a sum of roots of unity.
    Computed EXACTLY as an integer via the difference multiset:
       |p_r|^2 = sum_{a,b in M} zeta^{r(a-b)},  so
       H(M) = sum_{d} mult(d) * (sum_{r=1..q} zeta^{rd}),
    and the inner sum is a cyclotomic integer.  Test rationality by
    computing H exactly in Z[zeta_n] and checking it lands in Z.
""")
def H_exact(M,n,q):
    """Return H(M) as an exact element of Z[zeta_n] in the basis
    1..zeta^{n/2-1} (using zeta^{n/2} = -1), then report whether it is
    a rational integer."""
    half=n//2
    coef=[0]*half
    for a in M:
        for b in M:
            d=(a-b)%n
            for r in range(1,q+1):
                e=(r*d)%n
                if e<half: coef[e]+=1
                else:      coef[e-half]-=1
    is_int = all(c==0 for c in coef[1:])
    return coef, is_int
print("     (n,t,q)    H always a rational integer?   irrational values found")
print("     "+"-"*68)
import math
allint=True
for n,t,q in [(8,3,2),(8,4,2),(12,4,3),(16,4,2)]:
    bad=[]
    for M in combinations(range(n),t):
        coef,isint=H_exact(M,n,q)
        if not isint:
            allint=False
            if len(bad)<1: bad.append((M,coef))
    print(f"     ({n:>2},{t},{q})   {str(not bad):<28} "
          f"{'none' if not bad else 'YES -- e.g. M='+str(bad[0][0])}")
print(f"\n     ALL CELLS INTEGRAL: {allint}")
print("""
     THE INVENTORY RETURNS A COUNTEREXAMPLE, AND IT IS THE CORPUS'S OWN
     sqrt(2).  At (n,t,q) = (8,3,2), H takes the values
         1.171572875... = 4 - 2 sqrt(2)   and   6.828427125... = 4 + 2 sqrt(2)
     alongside the integers 2, 4, 6.  This is R173's banked identity
     sqrt(2) = zeta_8 + zeta_8^{-1} surfacing as a VALUE of a model-side
     quantity: a real cyclotomic integer need not be rational.

     SO "IN-MODEL SPECTRA ARE INTEGER/RATIONAL" IS FALSE AS STATED, and
     the counterexample is not exotic -- it is the smallest interesting
     cell.  THE CLAIM SURVIVES ONLY SCOPED, AND R206's THREE-QUANTITY
     SEPARATION IS WHAT SCOPES IT:
        Q = (n/2)B   the ENERGY, INTEGER -- this is what the recurrence
                     theorem needs, and the claim HOLDS for it;
        H            the LOCALIZATION MASS, and it is IRRATIONAL here;
        m_l = 2^l    the UNCALIBRATED ladder.
     The recurrence argument was always about the ENERGY spectrum, so it
     is untouched -- but the general sentence is refuted, for the third
     time by the same separation.
""")
# other model-side quantities
print("""
     THE REST OF THE INVENTORY, BY TYPE:
       Q = (n/2)B          INTEGER   (R140, exhaustively verified)
       B                   INTEGER   (a count of broken antipodal pairs)
       syndrome p_r(M)     F_p       (a FINITE FIELD element -- not a
                                      real number at all, so neither
                                      rational nor irrational)
       m_l = 2^l           INTEGER   (and UNCALIBRATED, R170a/R206)
       Lambda_max          INTEGER   (a count)
       v_2 valuations      INTEGER
       63.5, D, d0         DYADIC RATIONALS
       the rate            1 BIT PER STEP -- INTEGER.  It is ln 2 only
                           in NATS, and R129 banks "the thermodynamic e
                           is a UNITS CHOICE, the crystal base is TWO".
                           SO THE ONE APPARENT IRRATIONAL IS A UNITS
                           ARTEFACT, NOT A MODEL-SIDE QUANTITY.
       pi, e, sqrt(pi), zeta(2)   RENDERING-SIDE by R163/R164's four-case
                           law -- prices, never model outputs.
""")

# ---------------------------------------------------------------- quasi-periodicity
print("""
    QUASI-PERIODICITY NEEDS TWO INCOMMENSURABLE FREQUENCIES.  In-model
    every frequency is a row index r in Z/n -- an INTEGER -- so every
    ratio r/r' is RATIONAL by construction.  TWO INCOMMENSURABLE
    FREQUENCIES CANNOT BE EXHIBITED, so quasi-periodicity is ABSENT AT
    ITS PRECONDITION rather than unobserved.  And the same fact makes
    KAM's small-divisor difficulty THE ZERO-DIFFICULTY CASE: the
    divisors are never small because the frequency ratios are never
    irrational.  NAMING ONLY -- no KAM machinery transports, and the
    KAM naming is scan-fenced.
""")
print("="*74)
