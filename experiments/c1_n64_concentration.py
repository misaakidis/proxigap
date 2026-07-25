import sys, random, time
from collections import Counter
sys.path.insert(0,'experiments')
from c1_pi_newton import norm as pnorm
from c1_chebotarev_char0_lib import fD_of, double_exponents
n=64; lo,hi=n*n,4*n*n
def odd(m):
    m=abs(m)
    while m and m%2==0: m//=2
    return m
def isprime(m):
    if m<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if m%p==0: return m==p
    d=m-1;r=0
    while d%2==0: d//=2;r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,m)
        if x in (1,m-1): continue
        for _ in range(r-1):
            x=x*x%m
            if x==m-1: break
        else: return False
    return True
def phid(g,n): return all(g.get(e,0)==g.get((e+n//2)%n,0) for e in range(n))
rng=random.Random(17); t0=time.time()
qc=Counter(); qpos=Counter(); Nac=Counter(); posNa=Counter(); tot=0
while tot<800 and time.time()-t0<1500:
    ms=tuple(sorted(rng.randrange(n) for _ in range(3)))
    ms2=tuple(sorted(rng.randrange(n) for _ in range(3)))
    if ms==ms2: continue
    f=fD_of(ms,ms2)
    if not f: continue
    Na=pnorm(f,n)
    if Na==0: continue
    q=odd(Na)
    if not(q>1 and isprime(q) and lo<=q<=hi): continue
    g=double_exponents(f,n)
    if not g or phid(g,n): continue
    Rh=abs(pnorm(f,n//2))
    if Rh==0: continue
    tot+=1; qc[q]+=1; Nac[abs(Na)]+=1
    if Rh%q==0: qpos[q]+=1; posNa[abs(Na)]+=1
print(f"window-both {tot}")
print(f"  q multiplicities        : {dict(qc)}")
print(f"  q mod 64                : {{{', '.join(f'{q}:{q%64}' for q in qc)}}}")
print(f"  positives by q          : {dict(qpos)}")
print(f"  distinct |Na| values    : {len(Nac)}  (top: {Nac.most_common(6)})")
print(f"  positives by |Na|       : {dict(posNa)}  -> {len(posNa)} distinct Norm types")
