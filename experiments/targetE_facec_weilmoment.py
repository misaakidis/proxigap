import numpy as np, sympy, itertools
from collections import Counter

def direct_R3(p,s,mu):
    # R3 = #{(a,b) in mu^3 x mu^3: sum a=sum b, sum a^2=sum b^2}
    C=Counter()
    for tri in itertools.product(range(s),repeat=3):
        A=[mu[i] for i in tri]
        C[(sum(A)%p, sum(x*x for x in A)%p)]+=1
    return sum(v*v for v in C.values())

def analyze(p,s):
    g=sympy.primitive_root(p); zeta=pow(g,(p-1)//s,p)
    mu=np.array([pow(zeta,k,p) for k in range(s)],dtype=np.int64)
    t=np.arange(p)
    M=np.exp(2j*np.pi*(np.outer(t,mu)%p)/p)            # p x s : e_p(t a)
    a2=(mu*mu)%p
    Phase=np.exp(2j*np.pi*(np.outer(a2,t)%p)/p)        # s x p : e_p(u a^2), col=u
    G=M@Phase                                          # p x p : G[t,u]
    absG=np.abs(G)
    R3=(absG**6).sum()/p**2
    slice0=(absG[:,0]**6).sum()/p**2                   # u=0 (linear)
    slicep=R3-slice0
    maxlin=absG[1:,0].max()                            # t!=0, u=0
    # quadratic slice max (u!=0):
    Q=absG[:,1:]
    maxquad=Q.max()
    # count how many (t,u) have |G|>2*sqrt(s): the "resonant" cells
    thr=2*np.sqrt(s)
    res_lin=int((absG[1:,0]>thr).sum())
    res_quad=int((Q>thr).sum())
    D3=6*s**3
    return dict(s=s,p=p,R3=R3,D3=D3,excess=R3-D3,
                slice0=slice0,slicep=slicep,
                maxlin=maxlin,maxquad=maxquad,sqrt_s=np.sqrt(s),s_triv=s,
                res_lin=res_lin,res_quad=res_quad,
                Rcheck=direct_R3(p,s,mu) if s<=32 else None)

# prize primes s ~ sqrt(p)
for (p,s) in [(257,16),(1153,32),(4289,64)]:
    d=analyze(p,s)
    chk="" if d['Rcheck'] is None else f" (direct={d['Rcheck']}, match={abs(d['Rcheck']-round(d['R3']))<1e-3})"
    print(f"\n=== s={s} p={p}  rho={s/np.sqrt(p):.2f} ===")
    print(f"  R3={d['R3']:.1f}{chk}   D3=6s^3={d['D3']}   excess={d['excess']:.1f}")
    print(f"  slice u=0 (linear/E3+)= {d['slice0']:.1f}   slice u!=0 (quadratic)= {d['slicep']:.1f}")
    print(f"  max|G| linear(u=0,t!=0)= {d['maxlin']:.2f}   quadratic(u!=0)= {d['maxquad']:.2f}   sqrt(s)={d['sqrt_s']:.2f}   trivial=s={d['s_triv']}")
    print(f"  resonant cells |G|>2sqrt(s):  linear={d['res_lin']}   quadratic={d['res_quad']}")
