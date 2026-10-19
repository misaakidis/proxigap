"""Investigating (H): the core-singles decomposition of the window minor.  T = A u U with A the antipodal pairs of T (core, B = A^2 a subset
of mu_{N/2}) and U the pair-free singles.  Claim [P]: D(T) = D(U) + e1(U) (e1(B)^2 - e2(B)) - e1(B) e3(U), where D = e2 e3 - e1 e4.
(1) verify modulo two primes at conductors 32 and 256 on random T; (2) at the model (conductor 32, slice 14, p = 100129) sample 3e6 hole sets,
count accidents by the number a of antipodal pairs against the random rate; (3) the stratum sizes at the prize conductor."""
import numpy as np, math, random, time
from math import comb
t0=time.time()
def prim_root_mod(p):
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in set(f(p-1))): return g
def f(n):
    out=[]; d=2
    while d*d<=n:
        while n%d==0: out.append(d); n//=d
        d+=1
    if n>1: out.append(n)
    return out
def esym(vals,p,k=4):
    e=[1]+[0]*k
    for v in vals:
        for j in range(k,0,-1): e[j]=(e[j]+e[j-1]*v)%p
    return e
def D(vals,p): e=esym(vals,p); return (e[2]*e[3]-e[1]*e[4])%p
def check(N,p,trials):
    g=prim_root_mod(p); w=pow(g,(p-1)//N,p); assert pow(w,N//2,p)==p-1
    pw=[pow(w,i,p) for i in range(N)]; h=N//2-2
    for _ in range(trials):
        T=random.sample(range(N),h); S=set(T)
        A=[i for i in T if (i+N//2)%N in S]; U=[i for i in T if (i+N//2)%N not in S]
        B=[pw[(2*i)%N] for i in A if i<N//2]           # one representative per pair, squared
        eU=esym([pw[i] for i in U],p); eB=esym(B,p,2)
        lhs=D([pw[i] for i in T],p); rhs=(D([pw[i] for i in U],p)+eU[1]*(eB[1]*eB[1]-eB[2])-eB[1]*eU[3])%p
        assert lhs==rhs,(N,p,T)
    return True
random.seed(3)
for N,p in ((32,100129),(32,97),(256,2**20*3*11*19*4+1 if False else 0)):
    if p==0: continue
    check(N,p,300); print("conductor %d, p = %d: identity holds on 300 random hole sets" % (N,p))
# a prime = 1 mod 256 for the conductor-256 check
p=257
while not (p%256==1 and all(p%q for q in range(2,int(p**.5)+1))): p+=256
check(256,p,100); print("conductor 256, p = %d: identity holds on 100 random hole sets (%.0f s)" % (p,time.time()-t0))
# (2) accidents by number of antipodal pairs at the model
N,p,h=32,100129,14; g=prim_root_mod(p); w=pow(g,(p-1)//N,p); pw=np.array([pow(w,i,p) for i in range(N)],dtype=np.int64)
rng=np.random.default_rng(11); M=3_000_000
idx=np.argsort(rng.random((M,N)),axis=1)[:,:h]          # random 14-subsets
# number of antipodal pairs
mask=np.zeros((M,N),dtype=bool); np.put_along_axis(mask,idx,True,axis=1)
a=(mask[:,:N//2]&mask[:,N//2:]).sum(axis=1)
# power sums p1..p4 mod p, then e1..e4 by Newton mod p
x=pw[idx]; P=[None]+[ (np.power(x,k)%p).sum(axis=1)%p for k in (1,2,3,4)]
# careful: x^k overflow; recompute powers mod p
xk=x.copy(); P=[None]
for k in (1,2,3,4):
    P.append(xk.sum(axis=1)%p); xk=(xk*x)%p
inv=lambda n: pow(n,p-2,p)
e1=P[1]%p; e2=((e1*P[1]-P[2])*inv(2))%p; e3=((e2*P[1]-e1*P[2]+P[3])*inv(3))%p; e4=((e3*P[1]-e2*P[2]+e1*P[3]-P[4])*inv(4))%p
Dv=(e2*e3-e1*e4)%p
exact=(a==h//2)
print("model: %d samples, exact zeros (a=7) %d, all of them D=0: %s" % (M,exact.sum(),bool((Dv[exact]==0).all())))
print("  a   samples   accidents   random(samples/p)")
for aa in range(0,h//2):
    sel=(a==aa); n=sel.sum(); acc=int((Dv[sel]==0).sum())
    print("  %d  %8d  %6d   %8.1f" % (aa,n,acc,n/p))
print("  total accidental %d vs random %.1f" % (int((Dv==0).sum())-int(exact.sum()), (M-exact.sum())/p))
# (3) stratum sizes at the prize
N,h=256,126; X=comb(N,h); print("prize strata |X_a| = C(128,a) C(128-a,126-2a) 2^(126-2a):")
for aa in (20,25,31,35,40,50,55,60,61,62,63):
    s=comb(128,aa)*comb(128-aa,h-2*aa)*2**(h-2*aa); print("  a=%2d  log2|X_a| = %7.2f  fraction 2^%7.2f  random accidents 2^%7.2f  per-core singles configs 2^%6.2f" % (aa,math.log2(s),math.log2(s/X),math.log2(s)-254.86, math.log2(comb(128-aa,h-2*aa)*2**(h-2*aa))))
print("elapsed %.0f s" % (time.time()-t0))
