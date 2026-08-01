#!/usr/bin/env python3
"""Does the 2-adic lambda_1 criterion survive independent outcomes -- and does Lambda_1 catch the rest?

TWO TASKS IN ONE PASS.

(1) INDEPENDENT OUTCOMES.  The lattices depend only on (n,p): the syndrome is (p_1,p_2)
whatever m is, so Lambda_1 = (p, zeta - z) in Z[zeta_32] (dim 16) and
Lambda_2 = (p, eta - u) in Z[zeta_16] (dim 8) are FIXED while m varies.  The predictor is
therefore a property of (n,p) alone, and N_sp(32,m,p) for m = 8, 12, 16 gives THREE
INDEPENDENT OUTCOME VARIABLES against one predictor.  (m = 20 would duplicate m = 12 by
complement duality m <-> n-m, so it is omitted; m = 16 = n/2 is the self-dual point.)

(2) THE OTHER FOUR.  At m = 8, lambda_1(Lambda_2) in the ramified prime caught 1409, 2113,
2689, 4001 but not 1153, 1217, 1249, 3457.  Only Lambda_2 was tested; Lambda_1 is untouched.
Since zeta = 1 mod (1 - zeta) as well, the same parity criterion applies there:
sum c_r even  <=>  lambda_1(Lambda_1) in (1 - zeta), the ramified prime above 2 in Z[zeta_32].

BOTH lambda_1's ARE EXACT.  For Lambda_2 the box {-2..2}^8 is enumerated directly (5^8).  For
Lambda_1 the natural box is {-1,0,1}^16 (c_r is a difference of indicators, so |c_r| <= 1) and
the minimum over it is found by meet-in-the-middle on the two halves, 3^8 = 6561 each.

N_sp is computed by meet-in-the-middle on the index set: hash all 2^16 subsets of the lower
half by (size, p_1, p_2), look up the complement from the upper half; then
N_sp = (G(0,0) - C(8, m/4))/n, with the divisibility by n asserted.
"""
import itertools, sys
import numpy as np
from math import comb

def pf(x):
    f,d=[],2
    while d*d<=x:
        while x%d==0: f.append(d); x//=d
        d+=1
    if x>1: f.append(x)
    return f
def isprime(p): return p>1 and all(p%d for d in range(2,int(p**0.5)+1))
def zeta_of(n,p):
    for c in range(2,p):
        if all(pow(c,(p-1)//q,p)!=1 for q in set(pf(p-1))):
            z=pow(c,(p-1)//n,p)
            if len({pow(z,j,p) for j in range(n)})==n: return z
    raise RuntimeError

def norm_ring(b, d):
    """N(sum b_s x^s) in Z[x]/(x^d + 1), exact, Bareiss."""
    M=[[0]*d for _ in range(d)]
    for k in range(d):
        for s in range(d):
            if b[s]==0: continue
            e=s+k
            if e<d: M[e][k]+=b[s]
            else:   M[e-d][k]-=b[s]
    A=[r[:] for r in M]; prev=1; sg=1
    for i in range(d-1):
        if A[i][i]==0:
            piv=next((r for r in range(i+1,d) if A[r][i]!=0),None)
            if piv is None: return 0
            A[i],A[piv]=A[piv],A[i]; sg=-sg
        for r in range(i+1,d):
            for c in range(i+1,d):
                A[r][c]=(A[r][c]*A[i][i]-A[r][i]*A[i][c])//prev
        prev=A[i][i]
    return sg*A[d-1][d-1]

V8=np.array(list(itertools.product(range(-2,3),repeat=8)),dtype=np.int64); S8=(V8*V8).sum(axis=1)
H3=np.array(list(itertools.product((-1,0,1),repeat=8)),dtype=np.int64);   Q3=(H3*H3).sum(axis=1)

def lam_Lambda2(p,u):
    U=np.array([pow(u,s,p) for s in range(8)],dtype=np.int64)
    sel=((V8@U)%p==0)&(S8>0)
    mn=S8[sel].min(); cand=V8[sel&(S8==mn)]
    return int(mn), min(abs(norm_ring(list(map(int,b)),8)) for b in cand), int(cand[0].sum())%2

def lam_Lambda1(p,z):
    Z=np.array([pow(z,r,p) for r in range(16)],dtype=np.int64)
    lo=(H3@Z[:8])%p; hi=(H3@Z[8:])%p
    best=None
    order=np.argsort(Q3)
    buck={}
    for i in range(len(H3)):
        buck.setdefault(int(lo[i]),[]).append(i)
    for j in order:
        tgt=int((-hi[j])%p)
        for i in buck.get(tgt,()):
            q=int(Q3[i]+Q3[j])
            if q==0: continue
            if best is None or q<best[0]:
                v=list(map(int,H3[i]))+list(map(int,H3[j]))
                best=(q,v)
        if best is not None and Q3[j]>best[0]: break
    q,v=best
    return q, abs(norm_ring(v,16)), sum(v)%2

if __name__=="__main__":
    n=32
    W=[p for p in range(n*n,4*n*n+1) if p%n==1 and isprime(p)]
    MS=[8,12,16]
    print(f"{'p':>6} | {'L2: sb2':>7} {'|N|/p':>6} {'par':>4} | {'L1: sc2':>7} {'|N|/p':>6} {'par':>4}"
          f" | " + " ".join(f"{'Nsp'+str(m):>7}" for m in MS))
    rows=[]
    for p in W:
        z=zeta_of(n,p); u=z*z%p
        s2,N2,par2=lam_Lambda2(p,u)
        s1,N1,par1=lam_Lambda1(p,z)
        # N_sp for each m by meet in the middle on the index set
        xs=[pow(z,j,p) for j in range(n)]; x2=[(v*v)%p for v in xs]
        tabA={}
        for mask in range(1<<16):
            k=bin(mask).count('1')
            a=b=0
            mm=mask; j=0
            while mm:
                if mm&1: a+=xs[j]; b+=x2[j]
                mm>>=1; j+=1
            tabA.setdefault((k,a%p,b%p),0)
            tabA[(k,a%p,b%p)]+=1
        nsp={}
        for m in MS:
            tot=0
            for mask in range(1<<16):
                k=bin(mask).count('1')
                if m-k<0 or m-k>16: continue
                a=b=0
                mm=mask; j=16
                while mm:
                    if mm&1: a+=xs[j]; b+=x2[j]
                    mm>>=1; j+=1
                tot+=tabA.get((m-k,(-a)%p,(-b)%p),0)
            blocks=comb(8,m//4)
            assert (tot-blocks)%n==0, (p,m,tot,blocks)
            nsp[m]=(tot-blocks)//n
        rows.append((p,par2,N2//p,par1,N1//p,[nsp[m] for m in MS]))
        print(f"{p:>6} | {s2:>7} {N2//p:>6} {par2:>4} | {s1:>7} {N1//p:>6} {par1:>4}"
              f" | " + " ".join(f"{nsp[m]:>7}" for m in MS))
        sys.stdout.flush()

    print("\n=== TASK 1: does par2 = 0 (lambda_1(L2) in the ramified prime) predict N_sp > 0? ===")
    for i,m in enumerate(MS):
        A=[r for r in rows if r[1]==0]; B=[r for r in rows if r[1]==1]
        hitA=sum(1 for r in A if r[5][i]>0); hitB=sum(1 for r in B if r[5][i]>0)
        print(f"   m={m:>3}: par2=0 -> N_sp>0 at {hitA}/{len(A)};   par2=1 -> N_sp>0 at {hitB}/{len(B)}"
              f"   one-sided clean: {hitA==len(A)}")
    print("\n=== TASK 2: does par1 (Lambda_1's parity) catch the ones par2 misses? ===")
    for i,m in enumerate(MS):
        miss=[r for r in rows if r[1]==1 and r[5][i]>0]
        ok  =[r for r in rows if r[1]==1 and r[5][i]==0]
        print(f"   m={m:>3}: among par2=1, N_sp>0 primes have par1 = "
              f"{[r[3] for r in miss]}, N_sp=0 primes have par1 = {[r[3] for r in ok]}")
    print("\n=== combined predictor: par2==0 OR par1==0 ===")
    for i,m in enumerate(MS):
        A=[r for r in rows if r[1]==0 or r[3]==0]; B=[r for r in rows if r[1]==1 and r[3]==1]
        hitA=sum(1 for r in A if r[5][i]>0); hitB=sum(1 for r in B if r[5][i]>0)
        print(f"   m={m:>3}: flagged {len(A)}/23, N_sp>0 among flagged {hitA}/{len(A)};"
              f"  unflagged N_sp>0 {hitB}/{len(B)}")
