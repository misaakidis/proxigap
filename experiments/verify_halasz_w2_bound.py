"""
Verify the rigorous w=2 bound:  S <= 32 p^2/s^2 + p^2 e^{-s/8},   rho_+- <= 32/s^2 + e^{-s/8}.
Ingredients checked:
  (a) R_2 = #{(a,b,c,d) in mu_s^4 : a+b=c+d, a^2+b^2=c^2+d^2} = 2s^2 - s  (diagonal-exact).
  (b) 4th moment identity  sum_eta |P(eta)|^4 = p^2 R_2,  P(eta)=sum_a e_p(eta.v_a).
  (c) measured S  <=  analytic bound.
"""
import itertools, math
import numpy as np
from collections import Counter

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

def R2_direct(p,s):
    G=subgroup(p,s)
    c=Counter()
    for a in G:
        for b in G:
            c[((a+b)%p,(a*a+b*b)%p)]+=1
    return sum(v*v for v in c.values())

def fourth_moment_P(p,s):
    """sum_eta |P(eta)|^4 via FFT of the (sum a, sum a^2)-pair histogram is overkill;
       compute directly: P(eta)=sum_a e_p(eta.v_a); |P|^4 summed = p^2 * R_2 (identity check)."""
    G=subgroup(p,s); a=np.array(G); a2=(a*a)%p
    e1=np.arange(p).reshape(p,1); e2=np.arange(p).reshape(1,p)
    P=np.zeros((p,p),dtype=complex)
    for j in range(s):
        P+=np.exp(2j*math.pi*((e1*int(a[j])+e2*int(a2[j]))%p)/p)
    return float(np.sum(np.abs(P)**4).real)

def S_measured(p,s):
    G=subgroup(p,s); a=np.array(G); a2=(a*a)%p
    x1=np.arange(p).reshape(p,1); x2=np.arange(p).reshape(1,p)
    absprod=np.ones((p,p))
    for j in range(s):
        val=(x1*int(a[j])+x2*int(a2[j]))%p
        absprod*=np.abs(np.cos(2*math.pi*val/p))
    return float(absprod.sum())

print(f"{'p':>5} {'s':>3} {'R2':>7} {'2s^2-s':>7} {'sum|P|^4':>12} {'p^2*R2':>12} "
      f"{'S':>9} {'bound':>10} {'S<=bound':>8}  {'rho_bnd=32/s^2':>13}")
for p,s in [(37,6),(163,18),(577,24)]:
    R2=R2_direct(p,s); tgt=2*s*s-s
    m4=fourth_moment_P(p,s); id_=p*p*R2
    S=S_measured(p,s)
    bound=32*p*p/s**2 + p*p*math.exp(-s/8)
    print(f"{p:>5} {s:>3} {R2:>7} {tgt:>7} {m4:>12.1f} {id_:>12} "
          f"{S:>9.2f} {bound:>10.1f} {str(S<=bound):>8}  {32/s**2:>13.4f}")
