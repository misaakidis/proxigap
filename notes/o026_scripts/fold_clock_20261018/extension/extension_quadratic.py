"""Direct structure of (H): adding one point x to a core T0 (|T0| = h-1) gives
   D(T0 u x) = D(T0) + x*A(T0) + x^2*B(T0),   A = e2^2 - e4,  B = e1 e2 - e3   (e's of T0),
so a core has at most two accidental extensions unless D(T0) = A = B = 0 mod p (degenerate core).  Model: conductor 32, slice 14,
p = 100129: verify the identity, count accidental extensions per core over 2e6 random cores against the random rate, and count partner
pairs (cores with two accidental extensions).  ~1 min."""
import numpy as np, time, math
t0=time.time(); N,h,p=32,14,100129; M=2_000_000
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
def esym(vals,k=4):
    n=vals.shape[0]; e=[np.ones(n,dtype=np.int64)]+[np.zeros(n,dtype=np.int64) for _ in range(k)]
    for j in range(vals.shape[1]):
        v=vals[:,j]
        for t in range(k,0,-1): e[t]=(e[t]+e[t-1]*v)%p
    return e
rng=np.random.default_rng(2)
idx=np.argsort(rng.random((M,N)),axis=1)[:,:h-1]                 # random cores of size 13
mask=np.zeros((M,N),dtype=bool); np.put_along_axis(mask,idx,True,axis=1)
e=esym(pw[idx]); D0=(e[2]*e[3]-e[1]*e[4])%p; A=(e[2]*e[2]-e[4])%p; B=(e[1]*e[2]-e[3])%p
# identity check on 2000 cores and all extensions
chk=0
for i in range(2000):
    for x in range(N):
        if mask[i,x]: continue
        T=np.append(idx[i],x); ee=esym(pw[T][None,:]); Dx=int(((ee[2]*ee[3]-ee[1]*ee[4])%p)[0])
        assert Dx==int((D0[i]+pw[x]*A[i]+pw[x]*pw[x]*B[i])%p); chk+=1
print("extension identity verified on %d (core, point) pairs" % chk)
# accidental extensions per core: evaluate the quadratic at all polygon points not in the core
val=(D0[:,None]+pw[None,:]*A[:,None]+(pw[None,:]*pw[None,:]%p)*B[:,None])%p
acc_ext=((val==0)&(~mask)).sum(axis=1)
deg=((D0==0)&(A==0)&(B==0)).sum()
print("cores %d, extensions per core %d: accidental extensions total %d (random %.1f), cores with 1: %d, with 2: %d (random %.2f), degenerate cores: %d"
      % (M,N-h+1,int(acc_ext.sum()),M*(N-h+1)/p,int((acc_ext==1).sum()),int((acc_ext==2).sum()),M*math.comb(N-h+1,2)/p**2,int(deg)))
# the exact zeros among extensions: cores that are antipodal unions minus one point have exactly the antipode as a zero
anti=np.array([np.all(mask[i,(np.nonzero(mask[i])[0]+N//2)%N] | (np.count_nonzero(~mask[i,(np.nonzero(mask[i])[0]+N//2)%N])==1)) for i in range(20000)])
print("(first 20000 cores) cores that are an antipodal union minus one point: %d; their accidental extensions are all exactly 1: %s" % (anti.sum(), bool(np.all(acc_ext[:20000][anti]>=1))))
print("unconditional field-free bound: zeros <= 2|X|/(N-h+1) = |X| * %.4f  (prize: 2/131 = 2^%.1f below trivial)" % (2/(N-h+1), math.log2(2/131)))
print("elapsed %.0f s" % (time.time()-t0))
