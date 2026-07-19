"""
Verify the signed -> constant-weight decoupling that closes w=2.

Tilted model: eta_a in {0,1} iid Bernoulli(q), q = m/s.  pi_hat(xi)=prod_a(1-q+q e_p(xi.v_a)).
  rho_tilt = max_z Pr[sum eta_a v_a = z] = max_z ifft2(pi_hat).
Claim A (tilted Halasz):  rho_tilt <= 32/s^2 + e^{-q(1-q)s/2}.
Core inequality:          Lambda_max = max_z X_z^{(m)} <= rho_tilt / (q^m (1-q)^{s-m}).
Final:                    Lambda_max <= 33 * (p^2/s^2) * max(1,A) * O(1),  A=C(s,m)/p^2.
All checked against EXACT enumeration of X_z.
"""
import itertools, math
import numpy as np

def primitive_root(p):
    fac={}; n=p-1; d=2
    while d*d<=n:
        while n%d==0: fac[d]=1; n//=d
        d+=1
    if n>1: fac[n]=1
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

def subgroup(p,s):
    g=primitive_root(p); h=pow(g,(p-1)//s,p)
    return [pow(h,i,p) for i in range(s)]

def analyze(p,s,m):
    G=subgroup(p,s); a=np.array(G); a2=(a*a)%p
    # exact X_z and Lambda_max
    X=np.zeros((p,p))
    for comb in itertools.combinations(range(s),m):
        s1=int(a[list(comb)].sum()%p); s2=int(a2[list(comb)].sum()%p)
        X[s1,s2]+=1
    C=math.comb(s,m); A=C/p**2; Lmax=X.max(); X0=X[0,0]
    # tilted model
    q=m/s
    x1=np.arange(p).reshape(p,1); x2=np.arange(p).reshape(1,p)
    pihat=np.ones((p,p),dtype=complex)
    for j in range(s):
        ph=np.exp(2j*math.pi*((x1*int(a[j])+x2*int(a2[j]))%p)/p)
        pihat*=(1-q+q*ph)
    pi=np.fft.ifft2(pihat).real
    rho_tilt=pi.max()
    Sq=np.abs(pihat).sum()
    # bounds
    halasz_bound=32/s**2+math.exp(-q*(1-q)*s/2)
    weightfac=q**m*(1-q)**(s-m)
    core_bound=rho_tilt/weightfac                       # Lambda_max <= this
    binom_mode=C*weightfac                              # Pr[Bin(s,q)=m]
    final_bound=33*(p**2/s**2)*max(1.0,A)               # crude poly*max(1,A)
    return dict(m=m,C=C,A=A,Lmax=int(Lmax),X0=int(X0),
                rho_tilt=rho_tilt, rho_x_s2=rho_tilt*s**2,
                halasz_bound=halasz_bound, Sq=Sq, Sq_bound=32*p**2/s**2+p**2*math.exp(-s/8),
                core_bound=core_bound, core_ok=(Lmax<=core_bound+1e-6),
                binom_mode=binom_mode, final_bound=final_bound, final_ok=(Lmax<=final_bound))

p,s=163,18
print(f"p={p} s={s} w=2   [32/s^2={32/s**2:.4f}]")
print(f"{'m':>2} {'A':>8} {'Lmax':>5} {'rho_tilt':>9} {'rho*s^2':>8} {'Hbnd':>7} "
      f"{'core_bnd':>9} {'core_ok':>7} {'final_bnd':>10} {'fin_ok':>6}")
for m in [4,5,6,7,8,9,10,12]:
    r=analyze(p,s,m)
    print(f"{m:>2} {r['A']:>8.3f} {r['Lmax']:>5} {r['rho_tilt']:>9.5f} {r['rho_x_s2']:>8.3f} "
          f"{r['halasz_bound']:>7.3f} {r['core_bound']:>9.1f} {str(r['core_ok']):>7} "
          f"{r['final_bound']:>10.0f} {str(r['final_ok']):>6}")
