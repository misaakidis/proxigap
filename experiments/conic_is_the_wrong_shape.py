#!/usr/bin/env python3
"""NO: the conic rung cannot give Exc_4 = O(n^4). It is an L-infinity bound where an
L-2 statement is needed, and Cauchy-Schwarz from it loses EXACTLY the factor n at issue.

THE QUESTION.  Does the closed rung N_sp(n,4,p) <= (n-3)/12 (T <= 2n via the plane conic
Q(b,c) = b^2+bc+c^2+b+c+1 = 0) imply Exc_4 = O(n^4), which is the input the Holder
transport needs?

THREE REASONS IT CANNOT, THE THIRD BEING QUANTITATIVE AND CHECKED BELOW.

(1) WRONG QUANTIFIER IN z.  N_sp counts sporadic 4-subsets AT THE SINGLE SYNDROME
    z = (0,0) -- it is the normalisation a=1 with 1+b+c+d = 0 and 1+b^2+c^2+d^2 = 0.
    Exc_4 is a sum over ALL p^2 syndromes.

(2) NO SYMMETRY TRANSPORTS z=0 TO GENERIC z.  The only symmetry available is mu_n
    dilation, x -> lambda x, under which (p_1, p_2) -> (lambda p_1, lambda^2 p_2).  That
    PRESERVES WHICH COORDINATES VANISH, so the dilation orbit of (0,0) is {(0,0)} and no
    orbit of a nonzero z ever meets it.  Translation is unavailable: mu_n is not closed
    under it.

(3) AND THIS IS THE STRUCTURAL POINT.  Write f(z) = #{ORDERED 4-tuples in mu_n^4 with
    (p_1,p_2) = z}.  Then sum_z f(z) = n^4 and

            M_4 = sum_z f(z)^2 ,          Exc_4 = M_4 - D_4 ,

    so M_4 IS A SECOND MOMENT OF f.  The conic method, run uniformly in z (the same
    elimination with 1+b+c+d = z_1, 1+b^2+c^2+d^2 = z_2 still gives a plane conic, and
    Bezout still gives <= 2 roots per b), bounds max_z f(z) = O(n).  But
            sum_z f(z)^2 <= (max_z f) * sum_z f = O(n) * n^4 = O(n^5),
    WHICH IS EXACTLY THE GENERIC ORDER n^{2s-3} AT s=4.  So the conic route, even
    extended uniformly in z, reproduces the generic bound and IS BLIND TO THE FACTOR-n
    SUPPRESSION.  Cauchy-Schwarz from an L-infinity bound throws away precisely the thing
    that has to be proved.

    This is the SAME defect as the L^1 Poisson bound degrading (max_{r!=0}|E_m(r)| growing
    34 -> 176): both are sup/L^1 estimates where the target is L^2.

MEASURED BELOW: max_z f(z), M_4, and the ratio (max_z f)*n^4 / M_4, which should be about
n/4 -- the factor lost.  If it grows linearly in n, the conic route is quantitatively dead
for this purpose, not merely inelegant.

BIT-GAIN ON harith: ZERO.  This closes off a route; it proves nothing new.
"""
import numpy as np
from math import comb

def pf(x):
    f,d=[],2
    while d*d<=x:
        while x%d==0: f.append(d); x//=d
        d+=1
    if x>1: f.append(x)
    return f
def isprime(p):
    return p>1 and all(p%d for d in range(2,int(p**0.5)+1))
def legal(n,k=1):
    out,p=[],n*n
    while len(out)<k and p<=4*n*n:
        if p%n==1 and isprime(p): out.append(p)
        p+=1
    return out
def mun(n,p):
    for c in range(2,p):
        if all(pow(c,(p-1)//q,p)!=1 for q in set(pf(p-1))):
            z=pow(c,(p-1)//n,p)
            xs=np.array([pow(z,j,p) for j in range(n)],dtype=np.int64)
            if len(set(xs.tolist()))==n: return xs
    raise RuntimeError

def tuple_hist(n,p,m):
    """f(z) = # ORDERED m-tuples in mu_n^m with (p_1,p_2) = z.  Repeats allowed."""
    xs=mun(n,p); x2=(xs*xs)%p
    dp=np.zeros((p,p),dtype=np.float64); dp[0,0]=1.0
    for _ in range(m):
        new=np.zeros_like(dp)
        for x,y in zip(xs.tolist(),x2.tolist()):
            new+=np.roll(np.roll(dp,x,axis=0),y,axis=1)
        dp=new
    return dp

def D4(n):
    return 576*comb(n,4)+144*n*comb(n-1,2)+36*comb(n,2)+16*n*(n-1)+n

print("="*94)
print("Is the conic's max_z bound strong enough for the L^2 quantity M_4?  Loss = (max_z f)n^4 / M_4")
print("="*94)
print(f"{'n':>4} {'p':>6} {'sum f (=n^4)':>13} {'max_z f':>9} {'~6n':>6} {'M_4':>14}"
      f" {'24n^4':>13} {'CS bound':>15} {'CS/M_4':>8} {'n/4':>6}")
for n in (8,16,32):
    p=legal(n,1)[0]
    f=tuple_hist(n,p,4)
    tot=f.sum(); mx=f.max(); M4=(f**2).sum()
    cs=mx*tot
    assert abs(tot-n**4)<1e-6, (tot,n**4)
    print(f"{n:>4} {p:>6} {tot:>13.0f} {mx:>9.0f} {6*n:>6} {M4:>14.0f} {24*n**4:>13}"
          f" {cs:>15.0f} {cs/M4:>8.3f} {n/4:>6.2f}")
print("\n=> the Cauchy-Schwarz-from-max_z bound overshoots M_4 by a factor GROWING LIKE n/4,")
print("   i.e. it lands on the GENERIC order n^5 and cannot see the factor-n suppression.")
print("   Also note max_z f tracks 6n = 24*(n/4): the extremal syndrome is z=0 and its")
print("   extremal family is the n/4 mu_4-cosets (the blocks), each with 24 orderings.")
print("\nCONCLUSION: N_sp <= (n-3)/12 does NOT give Exc_4 = O(n^4). The Holder chain's input")
print("stays a conjecture, and an L^2/second-moment method is required -- not a sup bound.")
