# Derived claim:  [u^1] of e_j(T) mod 2   ==   |A_odd| * C(m-1, j-1)  mod 2,
# where A_odd = singles of T at ODD addresses, u = 1+x, R/2R = F_2[x]/(x^d+1) = F_2[u]/(u^d).
# (Doubles contribute nothing at u^1 because Q^2 has no odd u-power in char 2.)
import itertools, random
from math import comb
n=16; d=n//2; m=n-(n//2+2)          # n=16, d=8, m=6
def ej(T,j):                         # e_j of {zeta^t} in Z[x]/(x^d+1), integer coeffs
    E=[[0]*d for _ in range(j+1)]; E[0][0]=1
    for t in T:
        for k in range(j,0,-1):
            src=E[k-1]; dst=E[k]
            for i in range(d):
                v=src[i]
                if not v: continue
                s=i+t
                if s<d: dst[s]+=v
                elif s<2*d: dst[s-d]-=v
                else: dst[s-2*d]+=v
    return E[j]
rng=random.Random(0); bad=0; tot=0; rows=[]
for _ in range(4000):
    T=tuple(sorted(rng.sample(range(n),m)))
    A=[c for c in T if ((c+d)%n) not in T]          # singles (as absolute addresses)
    Aodd=sum(1 for c in A if c%2)
    for j in range(1,m):
        a=ej(T,j)
        u1=sum(a[i] for i in range(d) if i%2) % 2   # [u^1] = sum of odd-index coeffs mod 2
        pred=(Aodd*comb(m-1,j-1))%2
        tot+=1
        if u1!=pred: bad+=1
print(f"n={n} m={m}  m-1={m-1}={bin(m-1)}   checks={tot}  MISMATCHES={bad}")
print(f"  C(m-1,j-1) mod 2 for j=1..{m-1}: {[comb(m-1,j-1)%2 for j in range(1,m)]}")
print(f"  -> u^1 digit CONSTRAINS |A_odd| for j in {[j for j in range(1,m) if comb(m-1,j-1)%2]}")
for nn in (16,32,256):
    mm=nn//2-2
    print(f"  n={nn:>4} m={mm:>3}={bin(mm)}  m-1={mm-1}={bin(mm-1)}  constrained odd j: {[j for j in range(1,min(mm,20)) if j%2 and comb(mm-1,j-1)%2]}{' ...' if mm>20 else ''}")
