"""Two windows at once (rung 3): D1 = e2 e3 - e1 e4 and D2 = e3 e4 - e2 e5 are both quadratic in an added point x:
   D_i(T0 u x) = D_i(T0) + x A_i(T0) + x^2 B_i(T0),  and T0 u x has both minors in P iff x is a common root mod p, which (when it exists)
is x_c(T0) = (D1 B2 - D2 B1)/(B1 A2 - B2 A1) and exists iff p | Res_x(Q1, Q2) =: R(T0).  Check at the model by brute force over cores."""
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
def esym(vals,k=5):
    n=vals.shape[0]; e=[np.ones(n,dtype=np.int64)]+[np.zeros(n,dtype=np.int64) for _ in range(k)]
    for j in range(vals.shape[1]):
        v=vals[:,j]
        for t in range(k,0,-1): e[t]=(e[t]+e[t-1]*v)%p
    return e
rng=np.random.default_rng(4); M=400000
idx=np.argsort(rng.random((M,N)),axis=1)[:,:h-1]; mask=np.zeros((M,N),dtype=bool); np.put_along_axis(mask,idx,True,axis=1)
e=esym(pw[idx])
# D_i(T0 u x) coefficients: from e_k(T0 u x) = e_k + x e_{k-1}
# D1 = e2 e3 - e1 e4 -> D1 + x(e2^2 - e4 + e1 e3 - e1 e3) ... derive generically by evaluating at three x values and interpolating (exact mod p)
def Dpair(ev):  # ev: list e0..e5 arrays -> (D1, D2)
    return ((ev[2]*ev[3]-ev[1]*ev[4])%p, (ev[3]*ev[4]-ev[2]*ev[5])%p)
def coeffs_in_x(k):   # quadratic coefficients of D_k(T0 u x) via evaluation at x = 0,1,2 (as field elements)
    vals=[]
    for xv in (0,1,2):
        ev=[(e[t]+xv*e[t-1])%p if t>0 else e[0] for t in range(6)]
        vals.append(Dpair(ev)[k])
    c0=vals[0]; c1=(vals[1]-vals[0]); c2=(vals[2]-vals[0]); # f(1)=c0+a+b, f(2)=c0+2a+4b
    b=((c2-2*c1)*pow(2,p-2,p))%p; a=(c1-b)%p
    return c0%p,a%p,b
D1,A1,B1=coeffs_in_x(0); D2,A2,B2=coeffs_in_x(1)
# brute force: for each core, the polygon points x (off the core) with both minors zero
v1=(D1[:,None]+pw[None,:]*A1[:,None]+(pw[None,:]**2%p)*B1[:,None])%p
v2=(D2[:,None]+pw[None,:]*A2[:,None]+(pw[None,:]**2%p)*B2[:,None])%p
both=(v1==0)&(v2==0)&(~mask)
num=(D1*B2-D2*B1)%p; den=(B1*A2-B2*A1)%p
hits=np.nonzero(both.any(axis=1))[0]
ok=0
for i in hits:
    xs=np.nonzero(both[i])[0]
    for x in xs:
        assert (num[i]-pw[x]*den[i])%p==0, (i,x)      # x_c = num/den
        ok+=1
# resultant of the two quadratics (Sylvester 4x4) vanishes mod p exactly where a common root exists (including roots outside the polygon)
def res(a1,b1,c1,a2,b2,c2):   # Res(a1 x^2+b1 x+c1, a2 x^2+b2 x+c2) = (a1 c2 - a2 c1)^2 - (a1 b2 - a2 b1)(b1 c2 - b2 c1)
    u=(a1*c2-a2*c1)%p; v=(a1*b2-a2*b1)%p; t=(b1*c2-b2*c1)%p
    return (u*u - v*t)%p
R=res(B1,A1,D1,B2,A2,D2)
print("cores %d: cores with a polygon point off the core where both windows vanish: %d (random %.2f for one condition times 1/p: %.1e); common-root formula verified on all %d" % (M,len(hits),M*19/p,M*19/p/p,ok))
print("cores with R = 0 mod p (common root anywhere in F_p): %d (random %.1f); among them, root in the polygon off the core: %d" % (int((R==0).sum()), M/p, len(hits)))
print("exact-type cores (antipodal union minus one point) among R = 0: %d" % sum(1 for i in np.nonzero(R==0)[0] if np.count_nonzero(mask[i,(np.nonzero(mask[i])[0]+N//2)%N]==False)==1))
