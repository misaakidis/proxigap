# K(n) = max number of pairwise-disjoint 3-subsets of mu_n with collinear cubic locators, over F_p (one prime:
# an upper bound for characteristic 0, since mu_n -> F_p is injective and collinearity reduces).
import numpy as np, itertools, sys, time
from collections import Counter
def prim(p,n):
    for g in range(2,p):
        z=pow(g,(p-1)//n,p)
        if pow(z,n//2,p)!=1: return z
n=int(sys.argv[1]); p=int(sys.argv[2]); assert (p-1)%n==0
z=prim(p,n); Z=np.array([pow(z,i,p) for i in range(n)],dtype=np.int64)
tr=np.array(list(itertools.combinations(range(n),3)),dtype=np.int64)
x=Z[tr]
P=np.stack([(x[:,0]+x[:,1]+x[:,2])%p,(x[:,0]*x[:,1]%p+x[:,0]*x[:,2]%p+x[:,1]*x[:,2]%p)%p,x[:,0]*x[:,1]%p*x[:,2]%p],1)
def canon(t): return min(tuple(sorted((a+s)%n for a in t)) for s in range(n))
reps=[i for i,t in enumerate(map(tuple,tr.tolist())) if t[0]==0 and canon(t)==t]
R=np.random.default_rng(7); A,B,C=[np.uint64(int(v)) for v in R.integers(1,2**62,3)]
bits=np.zeros((len(tr),),dtype=object)
stat=Counter(); t0=time.time(); ex=[]
for c,r in enumerate(reps):
    sel=np.nonzero(~np.isin(tr,tr[r]).any(1))[0]
    d=(P[sel]-P[r])%p
    piv=np.where(d[:,0]!=0,0,np.where(d[:,1]!=0,1,2))
    v=d[np.arange(len(d)),piv]
    inv=np.ones_like(v); b=v.copy(); e=p-2
    while e:
        if e&1: inv=inv*b%p
        b=b*b%p; e>>=1
    dn=d*inv[:,None]%p
    key=dn[:,0].astype(np.uint64)*A+dn[:,1].astype(np.uint64)*B+dn[:,2].astype(np.uint64)*C+piv.astype(np.uint64)
    o=np.argsort(key); ks=key[o]
    dup=np.nonzero(ks[1:]==ks[:-1])[0]
    if len(dup)==0: continue
    for kv in np.unique(ks[dup]):
        js=sel[o[ks==kv]]
        ts=[set(tr[j].tolist()) for j in js]
        best=0
        for k in range(len(ts),1,-1):
            if any(all(not(ts[a]&ts[b]) for a,b in itertools.combinations(cc,2)) for cc in itertools.combinations(range(len(ts)),k)):
                best=k; break
        if best:
            prod=len(set(int(P[j,2]) for j in js))==1
            stat[(best+1,prod)]+=1
            if best+1>=4 and len(ex)<10: ex.append([tr[r].tolist()]+[tr[j].tolist() for j in js])
    if c%200==0: print(f"{c}/{len(reps)} {time.time()-t0:.0f}s {dict(stat)}",flush=True)
print(f"n={n} p={p}: reps {len(reps)}; lines through a rep with K pairwise-disjoint triples:",dict(stat))
print("K(n) <=", max([k for k,_ in stat] or [2]), " examples K>=4:",ex)
