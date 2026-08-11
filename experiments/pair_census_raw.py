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
def orbit_canon(v):
    best=None; w=v[:]
    for _ in range(u):
        w=[-w[-1]]+w[:-1]              # negacyclic shift; 32 shifts = full torsion orbit
        t=tuple(w)
        if best is None or t<best: best=t
    return best
LO,HI=45_000_000,4_290_000_000
S=200_000
carriers={}                             # orbit canon -> window prime
logNs=[]
for _ in range(S):
    v=[random.choice((-1,0,1)) for _ in range(m)]
    if not any(v): continue
    N=abs(tower_norm(v))
    logNs.append(math.log(N) if N>0 else 0)
    q=N
    while q%2==0: q//=2
    d=3
    while d*d<=q and d<70000:
        while q%d==0: q//=d
        d+=2
    if LO<=q<=HI:
        carriers[orbit_canon(v)]=q
n=len(carriers)
cnt=Counter(carriers.values())
multi=sum(1 for c in cnt.values() if c>=2)
pairs=sum(c*(c-1)//2 for c in cnt.values())
print(f"PAIR-CORRELATION CENSUS: {S} samples, {n} distinct carrier ORBITS (orbit-deduplicated)")
print(f"  primes collecting >=2 distinct carrier orbits: {multi}   total same-prime pairs: {pairs}")
# independence null: mu(q) prop (m/q)*A(q) over primes q=1 mod 32 in window; A = empirical P[N >= q]
logNs.sort()
import bisect
def A(t):
    i=bisect.bisect_left(logNs,math.log(t))
    return 1-i/len(logNs)
# integrate with prime density 1/(16 ln t)
import numpy as np
ts=np.exp(np.linspace(math.log(LO),math.log(HI),4000))
w=np.array([ (m/t)*A(t)/(16*math.log(t)) for t in ts])          # per-unit-t carrier density
Z=np.trapezoid(w,ts)                                             # total carrier probability (check vs n/S)
w2=np.array([ ((m/t)*A(t))**2/(16*math.log(t)) for t in ts])
S2=np.trapezoid(w2,ts)                                           # sum over primes of (per-prime prob)^2
print(f"  null check: predicted carrier fraction {Z:.4f} vs observed {n/S:.4f}")
Emu2=S2/Z**2                                                     # sum mu^2 for the conditional prime law
Ecoll=n*(n-1)/2*Emu2
print(f"  independence-null expected same-prime pairs: {Ecoll:.1f}  (sd ~ {math.sqrt(Ecoll):.1f})")
r=pairs/Ecoll
print(f"  OBSERVED/NULL = {r:.3f}")
print(f"  reading: <1 = orbit repulsion (prize-favorable), ~1 = Poisson, >1 = attraction (prize-hostile)")
