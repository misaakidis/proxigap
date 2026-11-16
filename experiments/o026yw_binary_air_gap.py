#!/usr/bin/env python3
"""O026 §239: a uniform binary AIR distance bound below half degree.

[P] If N divides p-1, p is prime, and 1 <= d < N/2, every degree-d
polynomial is nonbinary at t >= max(N-2d, ceil((N-d)/2)) points of mu_N.
Proof certificate: E((2f-1)^2-1)=(X^N-1)Q and
(2f-1) divides R=NQ(Q-E)+X(E'Q-EQ'); deg R=2t+2d-N,
with nonzero leading coefficient -2d*lc(E)*lc(Q).
[P] The strict degree fence is necessary: for p=N+1 congruent to 1 mod 4,
(1+(X-1)^(N/2))/2 is binary except at X=1.
[T] Exhaust all 7,736,091 polynomials of degrees <=3 over F17/F41 on mu8,
and degree <=5 over F13 on mu12; assert maxima and multiplicities.
The dyadic horizon for improving the root bound is N=8,d=3.
[M] Seeded polynomial-arithmetic checks independently validate the certificate.
[T] Check every square-shift boundary identity at p=17,257.
Place: split prime field only; p>N makes 2d a unit. No archimedean or
ramified estimates, no smoothness assumption, no Lean formalization.
Runtime: about 5 seconds with NumPy. The prize is not proved.
"""
import numpy as np
from math import ceil
from time import perf_counter

def root(p,n):
    return next(w for w in range(2,p) if len({pow(w,i,p) for i in range(n)})==n and pow(w,n,p)==1)

def census(n,p,D):
    start=perf_counter();w=root(p,n)
    xs=[pow(w,i,p) for i in range(n)]
    powers=np.array([[pow(x,j,p) for x in xs] for j in range(D+1)],dtype=np.int64)
    best={};count={};witness={}
    for startid in range(0,p**(D+1),20000):
        ids=np.arange(startid,min(startid+20000,p**(D+1)),dtype=np.int64)
        a=np.stack([(ids//p**j)%p for j in range(D+1)],axis=1)
        vals=(a@powers)%p
        scores=np.sum((vals==0)|(vals==1),axis=1)
        degrees=np.max(np.where(a!=0,np.arange(D+1),-1),axis=1)
        for d in range(1,D+1):
            ix=np.flatnonzero(degrees==d)
            if not len(ix):continue
            mx=int(scores[ix].max())
            assert mx<=min(2*d,(n+d)//2),(n,p,d,mx,a[ix[np.argmax(scores[ix])]])
            if d not in best or mx>best[d]:
                best[d]=mx;count[d]=0;witness[d]=a[ix[np.argmax(scores[ix])]].tolist()
            if mx==best[d]:count[d]+=int(np.sum(scores[ix]==mx))
    expected={(8,17):{1:(2,56),2:(4,28),3:(5,64)},(8,41):{1:(2,56),2:(4,12),3:(4,968)},(12,13):{1:(2,132),2:(4,270),3:(6,168),4:(8,30),5:(8,300)}}
    assert {d:(best[d],count[d]) for d in best}==expected[n,p]
    for d in best:print('N,p,d',n,p,d,'max binary agreement',best[d],'bound',min(2*d,(n+d)//2),'count',count[d],'witness',witness[d],flush=True)
    print('polynomials',p**(D+1),'seconds',perf_counter()-start,flush=True)

from random import Random

def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a

def add(a,b,p):
    return trim([((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p for i in range(max(len(a),len(b)))])
def neg(a,p):return [(-v)%p for v in a]
def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):c[i+j]=(c[i+j]+u*v)%p
    return trim(c)
def scale(a,k,p):return trim([v*k%p for v in a])
def deriv(a,p):return trim([i*a[i]%p for i in range(1,len(a))] or [0])
def divmodp(a,b,p):
    a=a[:];q=[0]*max(1,len(a)-len(b)+1); inv=pow(b[-1],-1,p)
    while a!=[0] and len(a)>=len(b):
        j=len(a)-len(b);v=a[-1]*inv%p;q[j]=v
        for i,u in enumerate(b):a[i+j]=(a[i+j]-v*u)%p
        trim(a)
    return trim(q),a

def check_identity(n,p,w,f,verbose=False):
    d=len(f)-1
    xs=[pow(w,i,p) for i in range(n)]
    bad=[x for x in xs if sum(c*pow(x,j,p) for j,c in enumerate(f))%p not in (0,1)]
    E=[1]
    for x in bad:E=mul(E,[-x%p,1],p)
    t=len(bad);s=add(scale(f,2,p),[-1%p],p)
    Q,rem=divmodp(mul(E,add(mul(s,s,p),[-1%p],p),p),[-1%p]+[0]*(n-1)+[1],p)
    assert rem==[0] and len(Q)-1==t+2*d-n
    R=add(scale(mul(Q,add(Q,neg(E,p),p),p),n,p),[0]+add(mul(deriv(E,p),Q,p),neg(mul(E,deriv(Q,p),p),p),p),p)
    assert divmodp(R,s,p)[1]==[0]
    assert len(R)-1==2*t+2*d-n
    assert R[-1]==(-2*d*E[-1]*Q[-1])%p
    assert t>=max(n-2*d,(n-d+1)//2)
    if verbose:print('n,p,f,bad,E,Q,R',n,p,f,bad,E,Q,R)


from math import comb

def primitive(p):
    n=p-1
    return next(w for w in range(2,p) if pow(w,n//2,p)!=1)

def check_boundary(p):
    n=p-1;d=n//2;w=primitive(p);inv2=pow(2,-1,p)
    xs=[pow(w,i,p) for i in range(n)]
    f=[(1+pow((x-1)%p,d,p))*inv2%p for x in xs]
    b=[v if v in (0,1) else 0 for v in f]
    assert sum(u!=v for u,v in zip(b,f))==1
    assert all(v in (0,1) for v in b)
    coeff=[comb(d,j)*pow(-1,d-j,p)*inv2%p for j in range(d+1)]
    coeff[0]=(coeff[0]+inv2)%p
    for x,v in zip(xs,f):assert sum(c*pow(x,j,p) for j,c in enumerate(coeff))%p==v
    energies=[sum((b[i]-b[(i+h)%n])**2 for i in range(n)) for h in range(n)]
    field_energies=[sum((f[i]-f[(i+h)%n])**2 for i in range(n))%p for h in range(n)]
    assert all(field_energies[h]==0 for h in range(0,n,2))
    assert all(energies[h]==sum((b[i]-b[(i+h)%n])**2 for i in range(n))%p for h in range(n))
    overlap=[j for j in range(n) if (coeff[j] if j<=d else 0) and (coeff[(-j)%n] if (-j)%n<=d else 0)]
    assert overlap==[0,d]
    h=max(range(2,n,2),key=lambda h:energies[h])
    print('p,N,root,degree',p,n,w,d)
    print('distance to f',1,'weight',sum(b),'reciprocal overlap of f',overlap)
    print('even shift',h,'binary mismatch count',energies[h],'field energy of f',field_energies[h])
    print('nonzero even-shift binary energies',sorted(set(energies[2::2])))
    signs=[0 if x==1 else (1 if pow((x-1)%p,d,p)==1 else -1) for x in xs]
    for shift in range(2,n,2):
        a=xs[shift]
        assert sum((signs[i]-signs[(i+shift)%n])**2 for i in range(n))==2*p
        chi_a_minus_one=1 if pow((a-1)%p,d,p)==1 else -1
        assert energies[shift]==n//2+1+chi_a_minus_one
    if p==17:print('bits',b,'f coefficients',coeff)

if __name__ == "__main__":
    for args in [(8,17,3),(8,41,3),(12,13,5)]:
        census(*args)
    rng=Random(0)
    for n,p,w in [(8,17,2),(8,41,3),(12,13,2),(16,17,3),(16,97,8),(16,257,2)]:
        for d in range(1,n//2):
            for _ in range(50):
                check_identity(n,p,w,[rng.randrange(p) for _ in range(d)]+[rng.randrange(1,p)])
    check_identity(8,17,2,[4,5,3,1],True)
    for p in (17,257):
        check_boundary(p)
    print("All exact census, differential certificate, and boundary checks passed.")
