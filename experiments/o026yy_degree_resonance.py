#!/usr/bin/env python3
"""O026 §241: the full binary degree-balance inequality and its resonance.

[P] For N|p-1 and nonconstant f of degree 1<=d<N, let t count evaluations
outside {0,1}. Unless s=2f-1 is +/-X^(N/2), or p=N+1 and
s=+/-(X-c)^(N/2), one has 2t+d+max(0,2d-N)>=N, and t>=N-2d.
The exceptions require even N and d=N/2; their actual t is 0 or 1.
[P] The shared-locator certificate R from §239 has degree t+q for 2d<N,
with leading coefficient -2d*lc(E)*lc(Q), or 2q for 2d>N, with leading
coefficient N*lc(Q)^2; q=t+2d-N. At 2d=N its degree is <=2t.
[P] R=0 forces the rational eigenfunction X Y'=N Y, Y=1-E/Q;
small pole multiplicities force Y=0 or c X^(N-p), and polynomiality then
forces p=N+1. This is a symbolic proof, not an inference from the census.
[T] Exhaust all 24,169,642 polynomials in degree boxes (N,p,D)=(4,5,3),
(5,11,3),(6,7,4),(8,17,5). Assert minima and multiplicities outside the
proved resonance. N=8,d=5 is the positive above-half dyadic horizon.
[M] 2,060 seeded independent certificate checks across degrees and fields.
[T] Check every translated power in six small field/domain instances.
Place: split prime, no archimedean/ramified estimates; smoothness not needed.
Runtime about 16 seconds with NumPy. Uses §239's polynomial utilities.
No novelty or Lean-formalization claim. The prize is not proved.
"""
from o026yw_binary_air_gap import add,neg,mul,scale,deriv,divmodp
from random import Random
from math import comb

def root(p,n):
    return next(w for w in range(2,p) if pow(w,n,p)==1 and len({pow(w,i,p) for i in range(n)})==n)

def certificate(n,p,f):
    d=len(f)-1;w=root(p,n);xs=[pow(w,i,p) for i in range(n)]
    bad=[x for x in xs if sum(c*pow(x,j,p) for j,c in enumerate(f))%p not in (0,1)]
    E=[1]
    for x in bad:E=mul(E,[-x%p,1],p)
    t=len(bad);s=add(scale(f,2,p),[-1%p],p)
    Q,rem=divmodp(mul(E,add(mul(s,s,p),[-1%p],p),p),[-1%p]+[0]*(n-1)+[1],p)
    assert rem==[0];q=len(Q)-1;assert q==t+2*d-n
    R=add(scale(mul(Q,add(Q,neg(E,p),p),p),n,p),[0]+add(mul(deriv(E,p),Q,p),neg(mul(E,deriv(Q,p),p),p),p),p)
    assert divmodp(R,s,p)[1]==[0]
    if 2*d<n:
        assert len(R)-1==t+q
        assert R[-1]==(-2*d*E[-1]*Q[-1])%p
    elif 2*d>n:
        assert len(R)-1==2*q
        assert R[-1]==n*Q[-1]**2%p
    if R!=[0]:
        assert 2*t+d+max(0,2*d-n)>=n
    else:
        assert 2*d==n
        candidates=[0] if p!=n+1 else list(range(p))
        assert any(s==[sign*comb(d,j)*pow(-c,d-j,p)%p for j in range(d+1)] for c in candidates for sign in (1,-1))
    return t,R==[0]


import numpy as np
from math import comb
from time import perf_counter

def root(p,n):
    return next(w for w in range(2,p) if pow(w,n,p)==1 and len({pow(w,i,p) for i in range(n)})==n)

def census(n,p,D):
    start=perf_counter();w=root(p,n);xs=[pow(w,i,p) for i in range(n)]
    powers=np.array([[pow(x,j,p) for x in xs] for j in range(D+1)],dtype=np.int64)
    exceptions=set()
    if n%2==0 and n//2<=D:
        d=n//2;iv=pow(2,-1,p)
        for c in (range(p) if p==n+1 else [0]):
            for sign in (1,-1):
                coeff=[sign*comb(d,j)*pow(-c,d-j,p)*iv%p for j in range(d+1)];coeff[0]=(coeff[0]+iv)%p
                exceptions.add(sum(a*p**i for i,a in enumerate(coeff)))
    best={};counts={};witness={};exception_seen=0
    for first in range(0,p**(D+1),20000):
        ids=np.arange(first,min(first+20000,p**(D+1)),dtype=np.int64)
        coeff=np.stack([(ids//p**j)%p for j in range(D+1)],axis=1)
        vals=(coeff@powers)%p
        bad=np.sum((vals!=0)&(vals!=1),axis=1)
        degrees=np.max(np.where(coeff!=0,np.arange(D+1),-1),axis=1)
        exceptional=np.isin(ids,list(exceptions));exception_seen+=int(exceptional.sum())
        valid=(degrees>=1)&(~exceptional)
        assert np.all((2*bad+degrees+np.maximum(0,2*degrees-n))[valid]>=n)
        assert np.all((bad+2*degrees)[valid]>=n)
        for d in range(1,D+1):
            ix=np.flatnonzero(valid&(degrees==d))
            if not len(ix):continue
            mn=int(bad[ix].min())
            if d not in best or mn<best[d]:best[d]=mn;counts[d]=0;witness[d]=coeff[ix[np.argmin(bad[ix])]].tolist()
            if mn==best[d]:counts[d]+=int(np.sum(bad[ix]==mn))
    assert exception_seen==len(exceptions)
    expected={
      (4,5):{1:(2,12),2:(1,8),3:(0,12)},
      (5,11):{1:(3,20),2:(2,60),3:(1,70)},
      (6,7):{1:(4,30),2:(2,18),3:(2,102),4:(0,6)},
      (8,17):{1:(6,56),2:(4,28),3:(3,64),4:(2,64),5:(1,32)},
    }
    assert {d:(best[d],counts[d]) for d in best}==expected[n,p]
    print('N,p,D',n,p,D,'polynomials',p**(D+1),'resonant exceptions',exception_seen,flush=True)
    for d in best:print('d,min nonbinary,count,witness',d,best[d],counts[d],witness[d],flush=True)
    print('seconds',perf_counter()-start,flush=True)

if __name__ == "__main__":
    rng=Random(1);trials=0
    for n,p in [(3,7),(4,5),(5,11),(8,17),(12,13),(16,17),(16,97),(16,257),(32,97)]:
        for d in range(1,n):
            for _ in range(20):
                certificate(n,p,[rng.randrange(p) for _ in range(d)]+[rng.randrange(1,p)])
                trials+=1
    assert trials==2060
    print("Seeded certificate checks:",trials)
    for n,p in [(4,5),(8,17),(12,13),(16,17),(16,97),(16,257)]:
        d=n//2;iv=pow(2,-1,p);resonances=0
        for c in range(p):
            for sign in (1,-1):
                f=[sign*comb(d,j)*pow(-c,d-j,p)*iv%p for j in range(d+1)]
                f[0]=(f[0]+iv)%p
                t,resonant=certificate(n,p,f)
                assert resonant==(c==0 or p==n+1)
                if resonant:
                    assert t==(c!=0)
                    resonances+=1
        assert resonances==(2*p if p==n+1 else 2)
        print("Translated-power check:",n,p,"resonances",resonances)
    for args in [(4,5,3),(5,11,3),(6,7,4),(8,17,5)]:
        census(*args)
    print("All full-degree certificate and exact-census assertions passed.")
