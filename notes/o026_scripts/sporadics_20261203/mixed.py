# Mixed cubic-line capacity: max number of pairwise-disjoint mixed triples {x, x', k} (x, x' in mu_L, k in mu_2L \ mu_L)
# whose cubic locators are collinear, over F_p.  Labels are exponents mod 2L; even = mu_L, odd = records.
# Reps: rotation by even roots and inversion (both preserve parity).  Mode "small": numpy, 31-bit p (char-0 upper bound).
# Mode "big": exact Python integers mod p (the prize prime), multiprocessing, exact keys.
import sys, itertools, time
from collections import defaultdict
L=int(sys.argv[1]); mode=sys.argv[2]; p=int(sys.argv[3],0); n=2*L
assert (p-1)%n==0
def prim(p,n):
    for g in range(2,10**6):
        z=pow(g,(p-1)//n,p)
        if pow(z,n//2,p)!=1: return z
z=prim(p,n); Z=[pow(z,i,p) for i in range(n)]
ev=list(range(0,n,2)); od=list(range(1,n,2))
tr=[(a,b,k) for a,b in itertools.combinations(ev,2) for k in od]
def canon(t):
    best=None
    for s in range(0,n,2):
        for sg in (1,-1):
            u=tuple(sorted(((sg*v)+s)%n for v in t)); best=u if best is None or u<best else best
    return best
def key3(t): # canonical sort with parity: (even, even, odd)
    e=sorted(v for v in t if v%2==0); o=[v for v in t if v%2]; return (e[0],e[1],o[0])
reps=sorted({key3(canon(t)) for t in tr})
def pts(t):
    x=[Z[i] for i in t]
    return ((x[0]+x[1]+x[2])%p,(x[0]*x[1]+x[0]*x[2]+x[1]*x[2])%p,x[0]*x[1]%p*x[2]%p)
def maxdisj(ts):
    for k in range(len(ts),1,-1):
        for cc in itertools.combinations(range(len(ts)),k):
            if all(not(set(ts[a])&set(ts[b])) for a,b in itertools.combinations(cc,2)): return k
    return 0
if mode=="small":
    import numpy as np
    T=np.array(tr,dtype=np.int64); X=np.array(Z,dtype=np.int64)[T]
    P=np.stack([(X[:,0]+X[:,1]+X[:,2])%p,(X[:,0]*X[:,1]%p+X[:,0]*X[:,2]%p+X[:,1]*X[:,2]%p)%p,X[:,0]*X[:,1]%p*X[:,2]%p],1)
    idx={t:i for i,t in enumerate(tr)}
    A,B,C=[np.uint64(v) for v in (0x9E3779B97F4A7C15,0xC2B2AE3D27D4EB4F,0x165667B19E3779F9)]
    stat=defaultdict(int); t0=time.time(); ex=[]
    for c,rt in enumerate(reps):
        r=idx[rt]
        sel=np.nonzero(~np.isin(T,T[r]).any(1))[0]
        d=(P[sel]-P[r])%p
        piv=np.where(d[:,0]!=0,0,np.where(d[:,1]!=0,1,2)); v=d[np.arange(len(d)),piv]
        inv=np.ones_like(v); b=v.copy(); e=p-2
        while e:
            if e&1: inv=inv*b%p
            b=b*b%p; e>>=1
        dn=d*inv[:,None]%p
        key=dn[:,0].astype(np.uint64)*A+dn[:,1].astype(np.uint64)*B+dn[:,2].astype(np.uint64)*C+piv.astype(np.uint64)
        o=np.argsort(key); ks=key[o]
        for kv in np.unique(ks[np.nonzero(ks[1:]==ks[:-1])[0]]):
            js=sel[o[ks==kv]]; m=maxdisj([tr[j] for j in js])
            if m:
                prod=len({int(P[j,2]) for j in list(js)+[r]})==1
                stat[(m+1,prod)]+=1
                if len(ex)<4: ex.append((rt,[tr[j] for j in js]))
        if c%500==0: print(f"{c}/{len(reps)} {time.time()-t0:.0f}s {dict(stat)}",flush=True)
    print(f"L={L} p={p} small: reps {len(reps)} lines {dict(stat)} examples {ex}")
else:
    import multiprocessing as mp; Pool=mp.get_context("fork").Pool
    PT=[pts(t) for t in tr]; IDX={t:i for i,t in enumerate(tr)}
    def work(rt):
        r=IDX[rt]; s=set(rt); P0=PT[r]
        sel=[j for j,t in enumerate(tr) if not s.intersection(t)]
        D=[((PT[j][0]-P0[0])%p,(PT[j][1]-P0[1])%p,(PT[j][2]-P0[2])%p) for j in sel]
        pv=[0 if d[0] else (1 if d[1] else 2) for d in D]; vals=[D[i][pv[i]] for i in range(len(D))]
        # batch inversion
        pre=[1]*(len(vals)+1)
        for i,v in enumerate(vals): pre[i+1]=pre[i]*v%p
        inv=pow(pre[-1],p-2,p); invs=[0]*len(vals)
        for i in range(len(vals)-1,-1,-1):
            invs[i]=inv*pre[i]%p; inv=inv*vals[i]%p
        g=defaultdict(list)
        for i,j in enumerate(sel):
            d=D[i]; iv=invs[i]; g[(pv[i],d[0]*iv%p,d[1]*iv%p,d[2]*iv%p)].append(j)
        out=defaultdict(int)
        for js in g.values():
            if len(js)>=2:
                m=maxdisj([tr[j] for j in js])
                if m: out[(m+1,len({PT[j][2] for j in js+[r]})==1)]+=1
        return dict(out)
    t0=time.time(); stat=defaultdict(int)
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 7) as pool:
        for c,o in enumerate(pool.imap_unordered(work,reps,chunksize=4)):
            for k,v in o.items(): stat[k]+=v
            if c%200==0: print(f"{c}/{len(reps)} {time.time()-t0:.0f}s {dict(stat)}",flush=True)
    print(f"L={L} p={p} big: reps {len(reps)} lines {dict(stat)}")
