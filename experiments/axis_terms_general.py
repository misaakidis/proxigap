"""Axis (sparse-xi) terms of R_kappa, at general kappa AND general w.

R_kappa = #{(a,b) in mu_n^{2k} : sum a_i^j = sum b_i^j, j <= w}
        = p^{-w} sum_{xi in F_p^w} |P(xi)|^{2k},   P(xi) = sum_{a in mu_n} e_p(xi . (a,...,a^w)).

Stratify by SUPPORT of xi.  The |S| = 1 strata are the "axis" terms and are
CLOSED FORM at every kappa and every w:  for S = {j},

    P(xi) = sum_a e_p(xi_j a^j) = g_j * sum_{b in mu_{n/g_j}} e_p(xi_j b),  g_j = gcd(j,n),

so  sum_{xi_j != 0} |P|^{2k} = g_j^{2k} * ( p * R^{(1)}_k(n/g_j) - (n/g_j)^{2k} ),
where R^{(1)}_k(m) = #{(a,b) in mu_m^{2k} : sum a_i = sum b_i} is the w=1 moment.

CLAIMS CHECKED (each can fail):
  C1  Fourier identity R_kappa = p^{-w} sum_xi |P|^{2k}.
  C2  support-stratification sums back to R_kappa.
  C3  the |S|=1 closed form above, per axis j.
  C4  origin stratum = n^{2k}/p^w = N_kappa exactly.
"""
import numpy as np, itertools
from math import gcd

def mu(p,n):
    g=next(a for a in range(2,p) if pow(a,(p-1)//2,p)!=1 or True)
    # explicit: find element of exact order n
    for a in range(2,p):
        if pow(a,n,p)==1 and all(pow(a,n//q,p)!=1 for q in set(_pf(n))):
            return [pow(a,i,p) for i in range(n)]
    raise RuntimeError

def _pf(n):
    f=set(); d=2
    while d*d<=n:
        while n%d==0: f.add(d); n//=d
        d+=1
    if n>1: f.add(n)
    return f

def R_direct(M,p,w,kap):
    """brute force R_kappa"""
    n=len(M); pw=[[pow(a,j,p) for j in range(1,w+1)] for a in M]
    from collections import Counter
    c=Counter()
    for tup in itertools.product(range(n),repeat=kap):
        key=tuple(sum(pw[i][j] for i in tup)%p for j in range(w))
        c[key]+=1
    return sum(v*v for v in c.values())

def P_table(M,p,w):
    """P[xi] for all xi in F_p^w, as a dict keyed by xi tuple"""
    A=np.array([[pow(a,j,p) for j in range(1,w+1)] for a in M])  # n x w
    out={}
    for xi in itertools.product(range(p),repeat=w):
        ph=(A@np.array(xi))%p
        out[xi]=np.sum(np.exp(2j*np.pi*ph/p))
    return out

def R1(m,p,kap,M_full,n):
    """w=1 moment over mu_m, m | n"""
    step=n//m; Mm=[M_full[i*step] for i in range(m)]
    from collections import Counter
    c=Counter()
    for tup in itertools.product(range(m),repeat=kap):
        c[sum(Mm[i] for i in tup)%p]+=1
    return sum(v*v for v in c.values())

print(f"{'p':>5}{'n':>4}{'w':>3}{'k':>3}  {'R_direct':>10}{'R_fourier':>11}  C1  C2  C3(axes)  C4")
for (p,n,w,kap) in [(41,8,2,2),(41,8,2,3),(73,8,2,2),(73,8,3,2),(41,4,2,3),
                    (73,4,3,3),(41,8,3,2),(73,8,2,3)]:
    if (p-1)%n: continue
    M=mu(p,n)
    Rd=R_direct(M,p,w,kap)
    Pt=P_table(M,p,w)
    Rf=sum(abs(v)**(2*kap) for v in Pt.values())/p**w
    c1=abs(Rd-Rf)/Rd<1e-8
    # stratify by support
    strata={}
    for xi,v in Pt.items():
        S=tuple(j for j in range(w) if xi[j]!=0)
        strata[S]=strata.get(S,0.0)+abs(v)**(2*kap)
    c2=abs(sum(strata.values())/p**w-Rd)/Rd<1e-8
    # C3: closed form on each single-support axis
    c3=True; det=[]
    for j in range(1,w+1):
        S=(j-1,)
        obs=strata.get(S,0.0)
        g=gcd(j,n)
        pred=g**(2*kap)*(p*R1(n//g,p,kap,M,n)-(n//g)**(2*kap))
        ok=abs(obs-pred)/max(abs(pred),1)<1e-8
        det.append(f"j={j}:{'ok' if ok else 'FAIL'}")
        c3 &= ok
    # C4: origin
    c4=abs(strata.get((),0.0)-n**(2*kap))<1e-6
    print(f"{p:>5}{n:>4}{w:>3}{kap:>3}  {Rd:>10}{Rf:>11.1f}  "
          f"{'ok' if c1 else 'FAIL':>3} {'ok' if c2 else 'FAIL':>3}  "
          f"{','.join(det):<16} {'ok' if c4 else 'FAIL'}")
