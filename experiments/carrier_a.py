import random, math, sys, time
from collections import Counter
random.seed(31)
m=32; u=64
def negmul(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tnorm(v):
    cur=v[:]; mm=m
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        pr=negmul(cur,neg,mm)
        cur=[pr[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
SMALL=[p for p in range(2,2000) if all(p%d for d in range(2,int(p**.5)+1))]
def mr(n):
    if n<2: return False
    for sp in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%sp==0: return n==sp
    d=n-1;r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def galois_shift_canon(v):
    best=None
    for c in range(1,u,2):
        g=[0]*m
        for j in range(m):
            if v[j]:
                e=(c*j)%u; g[e%m]+=(1 if e<m else -1)*v[j]
        w=g[:]
        for _ in range(u):
            w=[-w[-1]]+w[:-1]
            t=tuple(w)
            if best is None or t<best: best=t
    return best
LO=int(math.exp(m*math.log(3)))    # 3^32 = 2^50.72
HI=1<<54                            # sub-phase B window
S=int(sys.argv[1]) if len(sys.argv)>1 else 250000
print(f"# carrier pair-correlation m=32 sub-phase-B window [2^{math.log2(LO):.2f}, 2^54], {S} vectors")
carriers={}    # canon -> prime
t0=time.time()
tested=0
for _ in range(S):
    v=[random.choice((-1,0,1)) for _ in range(m)]
    if not any(v): continue
    tested+=1
    N=abs(tnorm(v))
    for p in SMALL:
        while N%p==0: N//=p
    if LO<=N<=HI and mr(N):     # rough part is a single window prime
        carriers[galois_shift_canon(v)]=N
n=len(carriers)
cnt=Counter(carriers.values())
pairs=sum(c*(c-1)//2 for c in cnt.values())
multi=sum(1 for c in cnt.values() if c>=2)
# shape-honest null: bin carrier primes, expected pairs = sum C(n_b,2)/P_b, P_b=#primes=1 mod u in bin
import numpy as np
qs=sorted(cnt.elements())
B=20; edges=np.exp(np.linspace(math.log(LO),math.log(HI),B+1))
E=0.0
for b in range(B):
    a_,b_=edges[b],edges[b+1]
    nb=sum(1 for q in set(qs) if a_<=q<b_)   # distinct primes in bin
    if nb<2: continue
    Pb=(b_/math.log(b_)-a_/math.log(a_))/u   # #primes = 1 mod u in [a_,b_)
    E+=nb*(nb-1)/2/Pb
print(f"# time {time.time()-t0:.0f}s   carriers (distinct Galois classes): {n}   carrier rate {n/tested*100:.3f}%")
print(f"# primes carrying >=2 distinct classes: {multi}   same-prime pairs observed: {pairs}")
print(f"# independence-null expected pairs: {E:.2f}")
if E>0: print(f"# a = observed/null = {pairs/E:.3f}   (<1 repulsion [prize-favorable], ~1 Poisson, >1 attraction)")
