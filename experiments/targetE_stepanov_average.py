import numpy as np, sympy
def Gmat(p,s):
    g=sympy.primitive_root(p); zeta=pow(g,(p-1)//s,p)
    mu=np.array([pow(zeta,k,p) for k in range(s)])
    t=np.arange(p)
    M=np.exp(2j*np.pi*(np.outer(t,mu)%p)/p)
    a2=(mu*mu)%p
    Ph=np.exp(2j*np.pi*(np.outer(a2,t)%p)/p)
    return M@Ph, zeta

print("On-average Stepanov / large-values: which EFFECTIVE moment does the band need?")
print("R_3 = (1/p^2) sum |P|^6.  Bound N(λ)≤C(s/λ²)^k integrates to R_3~s^{6-k}.  Need k=3 for s^3.\n")
for (p,s) in [(1153,32),(4289,64)]:
    G,zeta=Gmat(p,s); A=np.abs(G).ravel()
    R3=(A**6).sum()/p**2
    R2=(A**4).sum()/p**2
    # band decomposition of R_3 by λ=|P|
    edges=np.array([0]+[s**e for e in np.linspace(0.30,1.0,15)])
    print(f"=== s={s} p={p}: R3={R3:.0f} (R3/s^3={R3/s**3:.3f}), R2={R2:.0f} (=2s^2-s={2*s*s-s}) ===")
    print(f"  {'band λ':>16} {'#cells N':>10} {'R3 contrib':>11} {'cum R3/s^3':>11} {'4th-Cheb N':>11}")
    cum=0
    for i in range(len(edges)-1):
        lo,hi=edges[i],edges[i+1]
        mask=(A>=lo)&(A<hi)
        contrib=(A[mask]**6).sum()/p**2
        cum+=contrib
        Ncells=int(mask.sum())
        cheb=min(p*p, p*p*R2/max(lo,1e-9)**4)   # N(λ)≤ Σ|P|^4/λ^4
        print(f"  [{lo:6.1f},{hi:6.1f}) {Ncells:>10} {contrib:>11.0f} {cum/s**3:>11.3f} {cheb:>11.0f}")
    # effective exponent: fit N(λ)~(s/λ^2)^k over the moderate band, and the R3-weighted effective k
    lam=np.array([s**e for e in np.linspace(0.5,0.72,8)])
    Nl=np.array([ (A>=x).sum() for x in lam ])
    x=np.log(s/lam**2); y=np.log(np.maximum(Nl,1)/p**2)
    k=np.polyfit(x,y,1)[0]
    # implied R3 exponent 6-k
    print(f"  moderate-band large-values fit: N(λ)/p^2 ~ (s/λ²)^k with k={k:.2f}  ->  R3~s^{{{6-k:.2f}}}")
    print(f"  (proved 4th moment supports k=2 -> s^4; pointwise CZ -> s^{{11/3}}=3.67; record s^{{18/5}}=3.60 needs k=2.40; target s^3 needs k=3)\n")
