# Large-kappa w=2 (degree-1) rung ratio in the SPARSE regime, via the |P|^{2kappa} trick.
# R_k(2,mu_n)=(1/p^2) sum_{t,u}|P(t,u)|^{2k}, P=sum_{a in mu_n}e_p(ta+ua^2)
# R_k(1,mu_{n/2})=(1/p) sum_t|Q(t)|^{2k},     Q=sum_{a in mu_{n/2}}e_p(ta)
# rung rho = R_k(2,mu_n)/(2^k R_k(1,mu_{n/2})); delta_N ~ rho-1 (with diagonal bookkeeping folded in).
import numpy as np
def isp(m):
    d=2
    while d*d<=m:
        if m%d==0:return False
        d+=1
    return m>=2
def sub(n,p):
    for g in range(2,p):
        z=pow(g,(p-1)//n,p); S=[pow(z,i,p) for i in range(n)]
        if len(set(S))==n: return np.array(S)
    raise RuntimeError
def Ptab(mu,p):  # |P(t,u)| over t,u  (p x p)
    a=mu%p; a2=(a*a)%p
    T=np.arange(p)
    # P[t,u]=sum_a e_p(t a + u a^2)
    EA=np.exp(2j*np.pi*(np.outer(T,a)%p)/p)      # p x n  (t,a)
    EA2=np.exp(2j*np.pi*(np.outer(a2,T)%p)/p)     # n x p  (a,u)
    return np.abs(EA@EA2)                          # p(t) x p(u)
def Qtab(mu,p):
    a=mu%p; T=np.arange(p)
    return np.abs(np.exp(2j*np.pi*(np.outer(T,a)%p)/p).sum(axis=1))
print("large-kappa w=2 (degree-1) rung, sparse regime")
print(f"  {'n':>3} {'p':>6} {'rho_d':>6} {'kappa':>5} {'R2/D2':>9} {'rung_rho':>9} {'deltaN':>9}")
for (p,n) in [(1153,8),(4289,8),(1153,16),(4289,16),(4289,32)]:
    if not isp(p): continue
    mun=sub(n,p); muh=sub(n//2,p)
    P=Ptab(mun,p); Q=Qtab(muh,p)
    for kappa in [3,6,10,16]:
        R2=(P**(2*kappa)).sum()/p**2            # R_kappa(2,mu_n)
        R1=(Q**(2*kappa)).sum()/p               # R_kappa(1,mu_{n/2})=|Sol|
        # diagonal D_kappa(2,mu_n)=kappa! n^kappa ; annealed off-diag main handled by 2^kappa bookkeeping
        rung=R2/((2.0**kappa)*R1) if R1>0 else float('nan')
        import math
        D2=math.factorial(kappa)*n**kappa
        print(f"  {n:>3} {p:>6} {n/np.sqrt(p):>6.3f} {kappa:>5} {R2/D2:>9.4f} {rung:>9.4f} {rung-1:>+9.4f}")
    print()
