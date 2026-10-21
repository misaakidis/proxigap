# class (c) zeros of e_7 at N=32: which lie on a positive-dimensional torsion coset of the standard kinds?
import numpy as np, itertools, sys, collections, time
sys.path.insert(0,'/home/marios/source/proxigap/experiments')
import o026wd_census32 as C
N=32; ks=np.arange(1,N,2); z=np.exp(2j*np.pi/N)
M=np.load(C.DATA)["masks"].astype(np.uint64)
cls,s=C.classify(M)
cM=M[cls=="c"]; cs=s[cls=="c"]
print("class (c):",len(cM),flush=True)
def evals(pts,k):
    """e_0..e_k of a point set at the 16 embeddings; pts: array (..., n) of exponents"""
    sh=pts.shape[:-1]; E=np.zeros(sh+(k+1,len(ks)),complex); E[...,0,:]=1
    for i in range(pts.shape[-1]):
        x=z**(pts[...,i,None]*ks)                 # (..., 16)
        for r in range(k,0,-1): E[...,r,:]=E[...,r,:]+E[...,r-1,:]*x
    return E
tol=1e-7
def iszero(v): return np.abs(v).max(axis=-1)<tol
res=collections.Counter(); t0=time.time()
mech=np.full(len(cM),"",dtype=object)
for idx,m in enumerate(cM):
    T=np.array(C.bits(int(m)))
    found=None
    # free point: e_6 and e_7 of T\x vanish
    for i in range(14):
        rest=np.delete(T,i); E=evals(rest[None,:],7)[0]
        if iszero(E[6]) and iszero(E[7]): found="free point"; break
    if not found:
        # mirror pair / inverse tie: e_6(T \ {x,x'}) = 0
        pairs=np.array(list(itertools.combinations(range(14),2)))
        rests=np.array([np.delete(T,p) for p in pairs])
        E=evals(rests,6)
        if iszero(E[:,6,:]).any(): found="mirror pair (inverse tie)"
    if not found:
        for w in (3,4):
            subs=np.array(list(itertools.combinations(range(14),w)))
            Qs=T[subs]; Rs=np.array([np.delete(T,sb) for sb in subs])
            ER=evals(Rs,7); EQ=evals(Qs,w)
            gap=np.ones(len(subs),bool)
            for l in range(8-w,7): gap&=iszero(ER[:,l,:])
            cond=gap & iszero(ER[:,7,:]+EQ[:,w,:]*ER[:,7-w,:])
            if cond.any(): found="charge w=%d"%w; break
    if not found:
        # tie: scale a subset A (|A| <= 4) by u: all products e_i(A) e_{7-i}(B) vanish
        for a in (1,2,3,4):
            subs=np.array(list(itertools.combinations(range(14),a)))
            EA=evals(T[subs],a); EB=evals(np.array([np.delete(T,sb) for sb in subs]),7)
            ok=np.ones(len(subs),bool)
            for i in range(0,a+1):
                ok&= iszero(EA[:,i,:]) | iszero(EB[:,7-i,:])
            if ok.any(): found="tie |A|=%d"%a; break
    mech[idx]=found or "none (sporadic candidate)"
    if idx%5000==0: print(idx, "%.0f s"%(time.time()-t0), flush=True)
tab=collections.Counter(zip(mech,cs))
for k in sorted(tab): print(k,tab[k])
print("by mechanism:",collections.Counter(mech))
np.save("cosets32_mech.npy",np.array([str(x) for x in mech]))
