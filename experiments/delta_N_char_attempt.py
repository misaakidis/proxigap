"""delta_N^cond, exactly, and against my character formula.

Setup (fold_moment_recursion.md section 1, the w=2 -> w=1 rung):
  mu_n = <zeta> in F_p^*, fold a -> a^2 onto mu_h, h = n/2, eta = zeta^2.
  rep(eta^j) = zeta^j for j = 0..h-1   (one root per fibre, none antipodal)
  EVEN system (w=1 on mu_h):  sum c_i = sum c'_i
  ODD/sign layer: S(c,c') = #{(eps,eps') in {+-1}^k x {+-1}^k :
                              sum eps_i r_i = sum eps'_i r'_i},  r_i = rep(c_i)
  delta_N^cond = E[S | Sol, non-diagonal] / E[S | free pairs] - 1

Also evaluates my character prediction
  E[X|Sol] = sum_{u!=0} sum_v |A(u,v)|^{2k} / sum_v |B(v)|^{2k},
  A(u,v)=E_r[cos(2 pi u r/p) e_p(v r^2)],  B(v)=E_r[e_p(v r^2)]
to locate the discrepancy.
"""
import numpy as np, itertools
from collections import Counter

def setup(p,n):
    g=next(a for a in range(2,p) if pow(a,n,p)==1 and all(pow(a,n//q,p)!=1 for q in {2}))
    zeta=g
    h=n//2
    R=[pow(zeta,j,p) for j in range(h)]            # representatives
    C=[pow(zeta,2*j,p) for j in range(h)]          # mu_h, c_j = rep_j^2
    assert sorted(C)==sorted({pow(x,2,p) for x in R}), "fibre check"
    return R,C,h

def run(p,n,kap):
    R,C,h=setup(p,n)
    idx=list(range(h))
    # S depends only on the index tuples
    Rn=np.array(R)
    tot_free=0; cnt_free=0
    sol_S=[]; 
    # precompute all sign sums for a k-tuple of indices
    signs=list(itertools.product([1,-1],repeat=kap))
    def sumset(t):
        v=Rn[list(t)]
        return np.array([int(np.dot(s,v))%p for s in signs])
    cache={}
    def sums(t):
        if t not in cache: cache[t]=Counter(sumset(t).tolist())
        return cache[t]
    tuples=list(itertools.product(idx,repeat=kap))
    csum={t:sum(C[i] for i in t)%p for t in tuples}
    for t in tuples:
        st=sums(t)
        for t2 in tuples:
            st2=sums(t2)
            S=sum(st[x]*st2.get(x,0) for x in st)
            tot_free+=S; cnt_free+=1
            if csum[t]==csum[t2]:
                diag = sorted(t)==sorted(t2)
                if not diag: sol_S.append(S)
    E_free=tot_free/cnt_free
    E_sol=sum(sol_S)/len(sol_S)
    return E_free,E_sol,len(sol_S),h

def charpred(p,n,kap):
    R,C,h=setup(p,n)
    Rn=np.array(R); u=np.arange(p); v=np.arange(p)
    cosur=np.cos(2*np.pi*np.outer(u,Rn)/p)                 # p x h
    er2=np.exp(2j*np.pi*np.outer(v,(Rn**2)%p)/p)           # p x h
    A=(cosur[:,None,:]*er2[None,:,:]).mean(axis=2)         # p x p
    B=er2.mean(axis=1)                                     # p
    num=(np.abs(A[1:,:])**(2*kap)).sum()
    den=(np.abs(B)**(2*kap)).sum()
    free=(np.abs(A[1:,0])**(2*kap)).sum()
    return free, num/den

print(f"{'p':>5}{'n':>4}{'k':>3}{'h':>4}{'E[S|free]':>12}{'E[S|Sol,nd]':>13}"
      f"{'delta_N^cond':>14}   {'char: X_free':>13}{'char: X_sol':>12}")
for (p,n,kap) in [(97,16,2),(97,16,3),(193,16,3),(97,32,2),(193,32,3),(257,16,3)]:
    if (p-1)%n: continue
    Ef,Es,ns,h=run(p,n,kap)
    xf,xs=charpred(p,n,kap)
    print(f"{p:>5}{n:>4}{kap:>3}{h:>4}{Ef:>12.5f}{Es:>13.5f}{Es/Ef-1:>14.5f}   {xf:>13.5f}{xs:>12.5f}")
