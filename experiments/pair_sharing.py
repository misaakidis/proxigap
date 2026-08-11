import itertools
from collections import defaultdict

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o

u=16; m=8
def shift(v): return (-v[-1],)+v[:-1]
def orbit_rep(v):
    best=None; w=v
    for _ in range(2*m):
        for s in (w, tuple(-c for c in w)):
            if best is None or s<best: best=s
        w=shift(w)
    return best

def resultant(v1,v2):
    # Res of the two polys (degree <= m-1) via Sylvester determinant, exact integer (small sizes)
    import math
    d1=max(j for j,c in enumerate(v1) if c!=0); d2=max(j for j,c in enumerate(v2) if c!=0)
    n=d1+d2
    if n==0: return 0
    M=[[0]*n for _ in range(n)]
    for r in range(d2):
        for j,c in enumerate(v1[:d1+1]): M[r][r+d1-j]=c   # standard layout
    for r in range(d1):
        for j,c in enumerate(v2[:d2+1]): M[d2+r][r+d2-j]=c
    # integer determinant by fraction-free Bareiss
    import copy
    A=copy.deepcopy(M); sign=1; prev=1
    for k in range(n-1):
        if A[k][k]==0:
            sw=next((r for r in range(k+1,n) if A[r][k]!=0),None)
            if sw is None: return 0
            A[k],A[sw]=A[sw],A[k]; sign=-sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                A[i][j]=(A[i][j]*A[k][k]-A[i][k]*A[k][j])//prev
        prev=A[k][k]
    return sign*A[n-1][n-1]

primes=[p for p in range(65,3000) if is_prime(p) and (p-1)%u==0]
share=defaultdict(list)   # (rep1,rep2) -> [primes]
for p in primes:
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    reps=set()
    for v in itertools.product((-1,0,1),repeat=m):
        if any(v) and sum(a*b for a,b in zip(v,pw))%p==0:
            reps.add(orbit_rep(v))
    reps=sorted(reps)
    for i in range(len(reps)):
        for j in range(i+1,len(reps)):
            share[(reps[i],reps[j])].append(p)

counts=[len(ps) for ps in share.values()]
mx=max(counts) if counts else 0
print(f"primes tested (>64, ==1 mod 16): {len(primes)}   co-resonant non-orbit pairs: {len(share)}")
print(f"max # of large primes shared by one pair: {mx}   (resultant budget predicts <= 3)")
hist=defaultdict(int)
for c in counts: hist[c]+=1
print(f"histogram #shared-primes -> #pairs: {dict(sorted(hist.items()))}")
# verify mechanism on the multi-sharing pairs: product of shared primes divides Res (or Res = 0)
bad=0; res0=0; checked=0
for (v1,v2),ps in share.items():
    if len(ps)>=2:
        R=resultant(list(v1),list(v2)); checked+=1
        if R==0: res0+=1; continue
        pr=1
        for p in ps: pr*=p
        if R%pr!=0: bad+=1
print(f"pairs sharing >=2 primes: {checked}; Res=0 among them: {res0}; product-divides-Res failures: {bad}")
import math
print(f"budget check: |Res| <= m^(m-1) = 8^7 = {8**7} = 2^{math.log2(8**7):.0f}; log_65(2^21) = {21/math.log2(65):.2f} -> <= 3")
