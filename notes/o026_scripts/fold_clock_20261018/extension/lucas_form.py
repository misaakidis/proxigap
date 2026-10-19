"""The polygon condition on the roots of the extension quadratic B x^2 + A x + D as a Lucas doubling.  With W_1 = -A and
W_{2k} = W_k^2 - 2 (B D)^k, one has W_N = B^N (x_+^N + x_-^N), so  Res_x(x^N - 1, B x^2 + A x + D) = D^N + B^N - W_N  and a core has an
extension in mu_N iff D^N + B^N - W_N = 0 mod p: n = log2 N doublings.  Verify at the model (N = 32, five doublings) on 2e5 random cores."""
import numpy as np, math
N,h,p=32,14,100129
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
rng=np.random.default_rng(9); M=200000
idx=np.argsort(rng.random((M,N)),axis=1)[:,:h-1]; mask=np.zeros((M,N),dtype=bool); np.put_along_axis(mask,idx,True,axis=1)
e=esym(pw[idx]); D=(e[2]*e[3]-e[1]*e[4])%p; A=(e[2]*e[2]-e[4])%p; B=(e[1]*e[2]-e[3])%p
W=(-A)%p; Q=(B*D)%p; qk=Q.copy()
for _ in range(int(math.log2(N))):
    W=(W*W-2*qk)%p; qk=(qk*qk)%p             # W_{2k} = W_k^2 - 2 (BD)^k, (BD)^{2k} = ((BD)^k)^2
Phi=(pow(2,0)*0 + np.array([pow(int(d),N,p) for d in D]) + np.array([pow(int(b),N,p) for b in B]) - W)%p
val=(D[:,None]+pw[None,:]*A[:,None]+(pw[None,:]*pw[None,:]%p)*B[:,None])%p
has_root=(val==0).any(axis=1)                   # a root anywhere in mu_N (including points of the core)
print("cores %d: Phi = D^N + B^N - W_N vanishes for %d cores; a polygon root exists for %d; agreement: %s"
      % (M,int((Phi==0).sum()),int(has_root.sum()),bool(np.array_equal(Phi==0,has_root))))
