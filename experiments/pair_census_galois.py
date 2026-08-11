import random, math
from collections import Counter
random.seed(17)
m=16; u=32
def negmulmod(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tower_norm(v):
    cur=v[:]; mm=len(cur)
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        pr=negmulmod(cur,neg,mm)
        cur=[pr[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
def galois(v,c):
    w=[0]*m
    for j in range(m):
        if v[j]:
            e=(c*j)%u
            w[e%m]+=(1 if e<m else -1)*v[j]
    return w
def full_canon(v):
    best=None
    for c in range(1,u,2):
        g=galois(v,c)
        w=g[:]
        for _ in range(u):
            w=[-w[-1]]+w[:-1]
            t=tuple(w)
            if best is None or t<best: best=t
    return best
LO,HI=45_000_000,4_290_000_000
S=200_000
carriers={}
for _ in range(S):
    v=[random.choice((-1,0,1)) for _ in range(m)]
    if not any(v): continue
    N=abs(tower_norm(v))
    q=N
    while q%2==0: q//=2
    d=3
    while d*d<=q and d<70000:
        while q%d==0: q//=d
        d+=2
    if LO<=q<=HI:
        carriers[full_canon(v)]=q
n=len(carriers)
cnt=Counter(carriers.values())
pairs=sum(c*(c-1)//2 for c in cnt.values())
multi=sum(1 for c in cnt.values() if c>=2)
print(f"GALOIS-DEDUPLICATED pair census: {n} distinct Galois classes among carriers")
print(f"  primes with >=2 distinct classes: {multi}   same-prime pairs: {pairs}")
# shape-honest null: binned empirical marginal; P_b = #primes = 1 mod 32 in bin
import numpy as np
qs=np.array(sorted(cnt.elements()))
B=24
edges=np.exp(np.linspace(math.log(LO),math.log(HI),B+1))
def li(x): 
    # crude logarithmic integral via series on log
    pass
    return 0
Epairs=0.0
for b in range(B):
    a,bb=edges[b],edges[b+1]
    nb=int(((qs>=a)&(qs<bb)).sum())
    if nb<2: continue
    # primes = 1 mod 32 in [a,bb): ~ (bb/ln bb - a/ln a)/16
    Pb=(bb/math.log(bb)-a/math.log(a))/16
    Epairs+=nb*(nb-1)/2/Pb
print(f"  null (binned empirical marginal): expected pairs = {Epairs:.2f}")
print(f"  OBSERVED/NULL = {pairs/max(Epairs,1e-9):.2f}   (~1 Poisson, >1 attraction, <1 repulsion)")
# distribution of class-multiplicities among multi-primes
mm_=Counter(c for c in cnt.values() if c>=2)
print(f"  multiplicity histogram of multi-primes: {dict(sorted(mm_.items()))}")
