import numpy as np, sympy
def Gmat(p,s):
    g=sympy.primitive_root(p); zeta=pow(g,(p-1)//s,p)
    mu=np.array([pow(zeta,k,p) for k in range(s)])
    t=np.arange(p)
    M=np.exp(2j*np.pi*(np.outer(t,mu)%p)/p)
    a2=(mu*mu)%p
    Ph=np.exp(2j*np.pi*(np.outer(a2,t)%p)/p)
    return M@Ph, zeta

for (p,s) in [(257,16),(1153,32)]:
    G,zeta=Gmat(p,s); A=np.abs(G)
    # Idea 3: check |G(zeta*t, zeta^2*u)| == |G(t,u)|
    z2=(zeta*zeta)%p
    err=0; N=4000
    rng=np.random.default_rng(0)
    for _ in range(N):
        tt=int(rng.integers(0,p)); uu=int(rng.integers(0,p))
        err=max(err, abs(A[(zeta*tt)%p,(z2*uu)%p]-A[tt,uu]))
    # quantify: is the large-values set a union of orbits? bin |G|, check orbit-constancy on the top set
    thr=np.sqrt(s)*s**0.2   # ~ s^0.7
    big=set(zip(*np.where(A>thr)))
    # for each big cell, its orbit under (t,u)->(zeta t, zeta^2 u): all should be big
    orbit_closed=0; checked=0
    for (tt,uu) in list(big)[:2000]:
        checked+=1
        ok=True
        ct,cu=tt,uu
        for _ in range(s):
            ct=(zeta*ct)%p; cu=(z2*cu)%p
            if A[ct,cu]<=thr-1e-9: ok=False;break
        orbit_closed+=ok
    # Gaussian tail cross-check N(lambda)=#{|G|>=lambda} vs p^2 exp(-lambda^2/s)
    print(f"\n=== s={s} p={p} ===")
    print(f"  Idea3 symmetry |G(ζt,ζ²u)|=|G(t,u)| max abs err over {N} cells: {err:.2e}")
    print(f"  large-values set (|G|>s^0.7≈{thr:.1f}): {len(big)} cells; orbit-closed fraction: {orbit_closed}/{checked}")
    print(f"  {'λ':>8} {'meas N(λ)':>10} {'p²e^(-λ²/s)':>12}")
    for e in [0.5,0.6,0.7,0.8]:
        lam=s**e
        meas=int((A>=lam).sum())
        pred=p*p*np.exp(-lam*lam/s)
        print(f"  {('s^%.1f'%e):>8} {meas:>10} {pred:>12.0f}")
