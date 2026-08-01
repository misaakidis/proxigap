#!/usr/bin/env python3
"""n = 64: does the two-form description survive?  And FRI's odd part IS our surface variable.

THE FRI IDENTIFICATION, exact.  FRI folds on a smooth domain by the even/odd split
f(x) = f_e(x^2) + x f_o(x^2), keeping f_e + beta f_o on the squared domain.  With
y = x^2 and the antipodal pair {x, -x} = {zeta^r, zeta^{r+n/2}},
        f_e(eta^r) = (f(zeta^r) + f(zeta^{r+n/2}))/2 = a_r / 2
        f_o(eta^r) = (f(zeta^r) - f(zeta^{r+n/2}))/(2 zeta^r) = c_r / (2 zeta^r)
SO OUR ANTIPODAL SUM IS TWICE FRI's EVEN PART AND OUR ANTIPODAL DIFFERENCE IS TWICE ITS ODD
PART, TWISTED BY A UNIT.  Hence ||c||^2 = 4||f_o||^2 and the banked surface tension is
        Q_2 = n ||c||^2 = 4n ||f_o||^2 ,
i.e. THE SURFACE ENERGY IS THE ENERGY OF FRI's ODD PART -- exactly the part the fold
compresses into one random combination.  A sporadic nucleus is therefore a configuration
whose FRI ODD PART IS A MINIMAL VECTOR OF Lambda_1.  (The corpus already banks "FRI folding
is literally our fold", FRI_TRANSFER.md:65, and tracks e_2 of the odd part in
coset_Nt_geometry_primer.md:251; the identification of the odd part with c and of Q_2 with
its energy is the sharpening.)

THE n = 64 TEST.  At n = 32 every sporadic nucleus was zeta^a lambda_1 or
zeta^a (i-1) lambda_1, with i = zeta^8 and (1 - zeta^8) = (1 - zeta)^8 the ramified prime.
At n = 64 the analogue is i = zeta^16, dim 32, and (1 - zeta^16) = (1 - zeta)^16 with the
same |1-i|_sigma = sqrt2 at every place, so the same exact doubling 4 -> 8.  This constructs
the candidates from a short vector of Lambda_1 and asks whether they realise genuine
sporadics: p_1 = 0 is automatic for c in Lambda_1, so only p_2 = 0 and block-freeness are
tested, over the small set of ways to complete c to an 8-subset.
"""
import itertools, sys
import numpy as np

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

def lll(Bi, delta=0.99, cap=4000):
    Bi=[list(map(int,v)) for v in Bi]; n=len(Bi)
    def gs():
        Bs=[]; mu=[[0.0]*n for _ in range(n)]
        for i in range(n):
            v=[float(t) for t in Bi[i]]
            for j in range(i):
                d=sum(t*t for t in Bs[j])
                mu[i][j]=sum(a*b for a,b in zip(Bi[i],Bs[j]))/d if d>1e-9 else 0.0
                v=[a-mu[i][j]*b for a,b in zip(v,Bs[j])]
            Bs.append(v)
        return Bs,mu
    Bs,mu=gs(); k=1; it=0
    while k<n and it<cap:
        it+=1
        red=False
        for j in range(k-1,-1,-1):
            if abs(mu[k][j])>0.5:
                q=int(round(mu[k][j])); Bi[k]=[a-q*b for a,b in zip(Bi[k],Bi[j])]; red=True
        if red: Bs,mu=gs()
        if sum(t*t for t in Bs[k])>=(delta-mu[k][k-1]**2)*sum(t*t for t in Bs[k-1]): k+=1
        else:
            Bi[k],Bi[k-1]=Bi[k-1],Bi[k]; Bs,mu=gs(); k=max(k-1,1)
    return Bi

if __name__=="__main__":
    n=64; d=n//2
    W=[p for p in range(n*n,4*n*n+1) if p%n==1 and isprime(p)][:5]
    print(f"n = {n}, dim {d}, i = zeta^{d//2}, ramified multiplier (1 - zeta^{d//2}) = (1-zeta)^{d//2}")
    print(f"{'p':>6} {'lam sum c^2':>12} {'in {-1,0,1}?':>13} {'form found':>34} {'sporadics built':>16}")
    for p in W:
        z=zeta_of(n,p); Z=[pow(z,r,p) for r in range(d)]
        B=[[p]+[0]*(d-1)]
        for s in range(1,d):
            v=[(-Z[s])%p]+[0]*(d-1); v[s]=1; B.append(v)
        R=lll(B)
        R.sort(key=lambda v:sum(t*t for t in v))
        lam=R[0]; sq=sum(t*t for t in lam)
        inbox=all(abs(t)<=1 for t in lam)
        def shift(c,k):
            c=list(c)
            for _ in range(k%n): c=[-c[d-1]]+c[:d-1]
            return c
        # candidates
        cands=[]
        for a in range(n):
            A=shift(lam,a); cands.append(("zeta^%d*lam"%a,A))
            Bv=shift(lam,a+d//2)
            cands.append(("zeta^%d*(i-1)*lam"%a,[Bv[i]-A[i] for i in range(d)]))
        found=[]; forms=set()
        cos=[frozenset((t+ (n//4)*k)%n for k in range(4)) for t in range(n//4)]
        xs=[pow(z,j,p) for j in range(n)]; x2=[(v*v)%p for v in xs]
        for nm,c in cands:
            if any(abs(t)>1 for t in c): continue
            nzp=[r for r in range(d) if c[r]!=0]; k=len(nzp)
            if k>8 or (8-k)%2: continue
            zeros=[r for r in range(d) if c[r]==0]
            for extra in itertools.combinations(zeros,(8-k)//2):
                S=set()
                for r in nzp: S.add(r if c[r]==1 else r+d)
                for r in extra: S.add(r); S.add(r+d)
                if any(cc<=S for cc in cos): continue
                if sum(x2[j] for j in S)%p==0 and sum(xs[j] for j in S)%p==0:
                    found.append(tuple(sorted(S))); forms.add(nm.split('*',1)[1])
        print(f"{p:>6} {sq:>12} {str(inbox):>13} {str(sorted(forms)) if forms else 'none':>34}"
              f" {len(set(found)):>16}")
        sys.stdout.flush()
