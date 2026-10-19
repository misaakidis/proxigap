"""Exhaustive exact-zero census of the TRUE horizon minor D_n(E) = e_{2n} e_{2n-3} - e_{2n-4} e_{2n+1} (framework 389) on all C(32,14)
= 23 063 040 configurations E of mu_32, every window n = 2..6.  Exact vanishing in Z[zeta_32] is detected as vanishing modulo two
independent 30-bit primes = 1 mod 32 (false positives ~2^-60 per test) and then verified exactly in Z[zeta_32].  Each exact zero is
classified: (i) paired (u = 0); (ii) u = 2 with the pairs' squares W antipodal in mu_16 (mu_4-cosets); (iii) u = 4 reflection quadruple
(W = W0 u {kappa}, W0 antipodal, U = {x, kappa/x, x', kappa/x'}); (iv) other.  ~5 min."""
import numpy as np, itertools, time, sys
from math import comb
t0=time.time(); N,t=32,14; m=N//2
def primes_1mod(lo,k,mod):
    out=[]; p=lo-(lo%mod)+1
    while len(out)<k:
        if all(p%q for q in range(2,int(p**.5)+1)): out.append(p)
        p+=mod
    return out
ps=primes_1mod(2**30,2,N)
def prim_root_mod(p):
    def f(n):
        out=[]; d=2
        while d*d<=n:
            while n%d==0: out.append(d); n//=d
            d+=1
        if n>1: out.append(n)
        return out
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in set(f(p-1))): return g
W=[]; PW=[]
for p in ps:
    g=prim_root_mod(p); w=pow(g,(p-1)//N,p); W.append(w); PW.append(np.array([pow(w,i,p) for i in range(N)],dtype=np.int64))
ns=list(range(2,7))
zeros={n:[] for n in ns}
CH=500000; total=comb(N,t); done=0
it=itertools.combinations(range(N),t)
while True:
    block=list(itertools.islice(it,CH))
    if not block: break
    idx=np.array(block,dtype=np.int64); done+=len(block)
    ok=np.ones((len(ns),len(block)),dtype=bool)
    for p,pw in zip(ps,PW):
        vals=pw[idx]; e=[np.ones(len(block),dtype=np.int64)]+[np.zeros(len(block),dtype=np.int64) for _ in range(t)]
        for j in range(t):
            v=vals[:,j]
            for k in range(t,0,-1): e[k]=(e[k]+e[k-1]*v)%p
        for a,n in enumerate(ns):
            D=(e[2*n]*e[2*n-3]-e[2*n-4]*e[2*n+1])%p
            ok[a]&=(D==0)
    for a,n in enumerate(ns):
        for i in np.nonzero(ok[a])[0]: zeros[n].append(tuple(int(x) for x in idx[i]))
    if done%(5*CH)==0: print("  %d / %d (%.0f s)"%(done,total,time.time()-t0),flush=True)
print("enumerated %d configurations in %.0f s"%(done,time.time()-t0))
# exact verification in Z[zeta_32] (basis zeta^0..zeta^15, zeta^16 = -1)
def zmul(a,b):
    c=[0]*m
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    k=i+j
                    if k>=m: c[k-m]-=x*y
                    else: c[k]+=x*y
    return c
def zunit(i):
    c=[0]*m; i%=N
    if i>=m: c[i-m]=-1
    else: c[i]=1
    return c
def zadd(a,b): return [x+y for x,y in zip(a,b)]
def esym_exact(E):
    e=[[0]*m for _ in range(t+1)]; e[0][0]=1
    for i in E:
        u=zunit(i)
        for k in range(t,0,-1): e[k]=zadd(e[k],zmul(e[k-1],u))
    return e
def classify(E):
    S=set(E); pairs=sorted({min(i,(i+m)%N) for i in E if (i+m)%N in S}); U=sorted(i for i in E if (i+m)%N not in S)
    Wsq=sorted({(2*i)%N for i in pairs})          # squares live in mu_16 = even residues; antipode in mu_16 is +16
    u=len(U)
    if u==0: return "paired"
    Wset=set(Wsq); Wanti=all(((b+m)%N) in Wset for b in Wsq)
    if u==2 and Wanti: return "mu4-cosets+2 singles"
    if u==4:
        for kap in Wsq:                             # kappa = e^2, the one pair not in a mu_4-coset
            W0=[b for b in Wsq if b!=kap]
            if all(((b+m)%N) in set(W0) for b in W0):
                # reflection: U = {x, kappa/x, x', kappa/x'}: indices satisfy i + i' = kap (mod N)
                Us=set(U); refl=all(((kap-i)%N) in Us for i in U)
                if refl: return "reflection quadruple"
    return "OTHER(u=%d)"%u
from collections import Counter
for n in ns:
    Z=zeros[n]; cnt=Counter(); bad=0
    for E in Z:
        e=esym_exact(E); D=zadd(zmul(e[2*n],e[2*n-3]),[-x for x in zmul(e[2*n-4],e[2*n+1])])
        if any(D): bad+=1; continue
        cnt[classify(E)]+=1
    print("n = %d (positions %d,%d,%d,%d): exact zeros %d (false positives %d): %s"%(n,2*n,2*n-3,2*n-4,2*n+1,len(Z)-bad,bad,dict(cnt)))
    others=[E for E in Z if classify(E).startswith("OTHER")][:6]
    if others: print("    examples of OTHER:",others)
print("elapsed %.0f s"%(time.time()-t0))
