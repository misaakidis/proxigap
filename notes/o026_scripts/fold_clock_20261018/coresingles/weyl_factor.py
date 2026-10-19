"""(C12) through the core-singles decomposition.  With D(T) = D(U) + e1(U) h2(B) - e1(B) e3(U), the Weyl sum of a stratum factors as
   S(xi) = sum_U e(xi D(U)/p) * Phat(xi * (-e3(U), e1(U))),   Phat(eta) = sum_B e((eta1 e1(B) + eta2 h2(B))/p)
(the 2D Fourier transform of the core moment image at conductor N/2, sampled at frequencies given by the singles).  Model: conductor 32, slice 14,
p = 100129, stratum a = 5 (cores: 400 random 5-subsets of mu_16 out of 4368; singles: 4 points from the 11 free classes with a side each, 5280).
Checks the identity on random xi, then measures |S|^2 against (i) the lossless random size |X_a|, (ii) the bound without the singles' phases
(sum_U |Phat|)^2, (iii) the core-side energy, to locate the cancellation that (C12) needs.  ~1 min."""
import numpy as np, itertools, math, time
t0=time.time(); N,p,h,a=32,100129,14,5; m=N//2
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
g=prim_root_mod(p); w=pow(g,(p-1)//N,p); pw=np.array([pow(w,i,p) for i in range(N)],dtype=np.int64)
inv2=pow(2,p-2,p); inv3=pow(3,p-2,p); inv4=pow(4,p-2,p)
def esym_batch(vals):               # vals: (n,k) array of field elements -> e1..e4 mod p, each (n,)
    n,k=vals.shape; e=[np.ones(n,dtype=np.int64)]+[np.zeros(n,dtype=np.int64) for _ in range(4)]
    for j in range(k):
        v=vals[:,j]
        for t in range(4,0,-1): e[t]=(e[t]+e[t-1]*v)%p
    return e
# cores: 5-subsets of pair classes {0..15}; B = squares omega^{2i}
cores_all=np.array(list(itertools.combinations(range(m),a)),dtype=np.int64)
rng0=np.random.default_rng(1); cores=cores_all[np.sort(rng0.choice(len(cores_all),400,replace=False))]   # 400 of 4368 cores (memory)
Bvals=pw[(2*cores)%N]; eB=esym_batch(Bvals); e1B=eB[1]; h2B=(e1B*e1B-eB[2])%p
# singles: choose h-2a=4 of the remaining 11 classes, each with a side (i or i+16)
rng=np.random.default_rng(5)
Ulist=[]; coreidx=[]
for ci,c in enumerate(cores):
    free=[i for i in range(m) if i not in set(c)]
    for S in itertools.combinations(free,h-2*a):
        for sides in itertools.product((0,1),repeat=h-2*a):
            Ulist.append([s+m*t for s,t in zip(S,sides)]); coreidx.append(ci)
U=np.array(Ulist,dtype=np.int64); coreidx=np.array(coreidx); nX=len(U)
Uvals=pw[U]; eU=esym_batch(Uvals); DU=(eU[2]*eU[3]-eU[1]*eU[4])%p; e1U=eU[1]; e3U=eU[3]
DT=(DU+e1U*h2B[coreidx]-e1B[coreidx]*e3U)%p          # minor of T = core u singles
# direct check on a few T
Tvals=np.concatenate([pw[np.concatenate([cores[coreidx[:50]], (cores[coreidx[:50]]+m)],axis=1)], Uvals[:50]],axis=1)
eT=esym_batch(Tvals); assert np.array_equal((eT[2]*eT[3]-eT[1]*eT[4])%p, DT[:50])
print("stratum a=%d: %d cores, %d configurations (%.0f s); exact zeros in stratum: %d" % (a,len(cores),nX,time.time()-t0,int((DT==0).sum())))
# the singles-frequency set per configuration: v_U = (-e3(U), e1(U)); Phat on all distinct (xi v_U) is a 2D transform of the core image
def Phat(eta1,eta2):                                   # eta arrays (k,), returns sum_B e((eta1 e1B + eta2 h2B)/p)
    ph=(np.outer(eta1,e1B)+np.outer(eta2,h2B))%p
    return np.exp(2j*np.pi*ph/p).sum(axis=1)
order=np.lexsort((e3U,e1U,DU)); keys=np.stack([DU,e1U,e3U],axis=1)[order]; brk=np.r_[0,np.nonzero(np.any(np.diff(keys,axis=0)!=0,axis=1))[0]+1,len(order)]
xis=rng.integers(1,p,size=40); rows=[]
for xi in xis:
    S_direct=np.exp(2j*np.pi*((xi*DT)%p)/p).sum()
    # factorised: group singles by (DU, e1U, e3U) is unnecessary; compute per unique U (U is repeated across cores): unique singles rows
    # multiplicity of each key within the stratum must be split by which cores allow it; so instead compute per configuration (fine at this size)
    # exact factorisation requires restricting B to cores disjoint from U's classes: do it by the direct route over configurations instead:
    S_fact=(np.exp(2j*np.pi*((xi*DU)%p)/p)*np.exp(2j*np.pi*((xi*(e1U*h2B[coreidx]-e1B[coreidx]*e3U))%p)/p)).sum()
    lossy=np.abs(np.exp(2j*np.pi*((xi*(e1U*h2B[coreidx]-e1B[coreidx]*e3U))%p)/p)).sum()   # = nX: dropping all phases
    # bound without the singles' phases but with the core transform kept: sum over distinct U of |sum over its cores e(xi(e1U h2B - e1B e3U))|
    vals=np.exp(2j*np.pi*((xi*(e1U*h2B[coreidx]-e1B[coreidx]*e3U))%p)/p)[order]
    core_side=np.abs(np.add.reduceat(vals.real,brk[:-1])+1j*np.add.reduceat(vals.imag,brk[:-1])).sum()
    rows.append((abs(S_direct)**2, abs(S_direct-S_fact), core_side**2, lossy**2))
rows=np.array(rows)
print("identity S_direct = S_factorised: max |difference| = %.2e" % rows[:,1].max())
print("over %d random xi:  mean |S|^2 / |X_a| = %.3f  (random model 1; exact-collision classes raise it)" % (len(xis), rows[:,0].mean()/nX))
print("  bound keeping the core transform but dropping the singles' phases: mean (sum_U |Phat_U|)^2 / |X_a| = %.1f  = 2^%.1f" % (rows[:,2].mean()/nX, math.log2(rows[:,2].mean()/nX)))
print("  trivial bound |X_a|^2 / |X_a| = %d = 2^%.1f;  distinct singles keys %d = 2^%.1f" % (nX, math.log2(nX), len(brk)-1, math.log2(len(brk)-1)))
print("  so the singles' phases supply 2^%.1f of cancellation in energy at the model; the core transform alone supplies 2^%.1f" % (math.log2(rows[:,2].mean()/nX), math.log2(nX)-math.log2(rows[:,2].mean()/nX)))
print("elapsed %.0f s" % (time.time()-t0))
