"""Why no accidental cores: exact h2(B) = e1^2 - e2 in Z[zeta_16] for all 8008 6-subsets B of mu_16, their norms, and the primes dividing them;
plus the direct count at small primes and the base rate on random (non-polygon) 6-sets."""
import itertools, math, random
N=16; m=8
def mul(a,b):                       # in Z[zeta_16], basis 1..zeta^7, zeta^8 = -1
    c=[0]*m
    for i,x in enumerate(a):
        if x==0: continue
        for j,y in enumerate(b):
            if y==0: continue
            k=i+j
            if k>=m: c[k-m]-=x*y
            else: c[k]+=x*y
    return c
def unit(i):
    c=[0]*m
    if i%N>=m: c[i%N-m]=-1
    else: c[i%N]=1
    return c
def add(a,b): return [x+y for x,y in zip(a,b)]
def norm(c):                        # product over the 8 embeddings, via complex evaluation then rounding (norm < 2^50)
    import cmath
    v=1
    for k in range(1,N,2):
        z=cmath.exp(2j*cmath.pi*k/N); v*=sum(cj*z**j for j,cj in enumerate(c))
    return round(v.real)
def h2(B):
    e1=[0]*m
    for i in B: e1=add(e1,unit(i))
    e2=[0]*m
    for i,j in itertools.combinations(B,2): e2=add(e2,unit(i+j))
    return add(mul(e1,e1),[-x for x in e2])
def factor(n):
    out=[]; n=abs(n); d=2
    while d*d<=n and d<3_000_000:
        while n%d==0: out.append(d); n//=d
        d+=1
    if n>1: out.append(n)
    return out
cores=list(itertools.combinations(range(N),6)); norms={}; zero=0
for B in cores:
    c=h2(B); nv=norm(c)
    if nv==0: zero+=1; continue
    norms[B]=nv
print("6-subsets of mu_16: %d; exact zeros of h2: %d; nonzero norms: min %d max %d" % (len(cores), zero, min(norms.values()), max(norms.values())))
from collections import Counter
primes=Counter(); res=Counter()
for nv in norms.values():
    for q in set(factor(nv)): primes[q]+=1; res[q%32]+=1
print("distinct primes dividing some norm: %d; residues mod 32 of those primes (prime -> count of cores): %s" % (len(primes), sorted(res.items())))
big=[(q,c) for q,c in primes.items() if q%32==1]; print("primes = 1 mod 32 dividing some norm:", sorted(big)[:20], "...", len(big))
print("largest 10 primes seen:", sorted(primes)[-10:])
# base rate on random 6-sets of F_p^* (not the polygon) at p = 100129
p=100129; random.seed(2); n=0; M=200000
for _ in range(M):
    B=random.sample(range(1,p),6); e1=sum(B)%p; e2=sum(a*b for a,b in itertools.combinations(B,2))%p
    if (e1*e1-e2)%p==0: n+=1
print("random 6-sets of F_p^*, p=%d: %d of %d with h2=0, expected %.1f" % (p,n,M,M/p))
