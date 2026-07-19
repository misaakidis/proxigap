"""Can characters still contribute, via EXACT diagonal subtraction?

  E[S|Sol,nd] = (Sum_{Sol} S - Sum_{diag} S) / (|Sol| - |diag|)

Sum_{Sol}S and |Sol| are character-computable (verified below).  If Sum_{diag}S
and |diag| are combinatorially explicit, the difference is exact and delta_N^cond
<= 0 becomes an inequality between two closed forms.

CHECK: does the character identity reproduce Sum_{Sol}S exactly?  And how large
is the cancellation (diag vs total)?  If diag/total -> 1, the difference is a
small residue of two large character quantities -- the classic circularity.
"""
import numpy as np, itertools
from collections import Counter

def setup(p,n):
    g=next(a for a in range(2,p) if pow(a,n,p)==1 and all(pow(a,n//q,p)!=1 for q in {2}))
    h=n//2
    return [pow(g,j,p) for j in range(h)],[pow(g,2*j,p) for j in range(h)],h

def run(p,n,kap):
    R,C,h=setup(p,n); Rn=np.array(R)
    signs=list(itertools.product([1,-1],repeat=kap))
    tuples=list(itertools.product(range(h),repeat=kap))
    cache={t:Counter([int(np.dot(s,Rn[list(t)]))%p for s in signs]) for t in tuples}
    csum={t:sum(C[i] for i in t)%p for t in tuples}
    tot_S=0; nsol=0; diag_S=0; ndiag=0; nd_S=0; nnd=0
    for t in tuples:
        st=cache[t]
        for t2 in tuples:
            if csum[t]!=csum[t2]: continue
            S=sum(st[x]*cache[t2].get(x,0) for x in st)
            tot_S+=S; nsol+=1
            if sorted(t)==sorted(t2): diag_S+=S; ndiag+=1
            else: nd_S+=S; nnd+=1
    # character side
    u=np.arange(p); v=np.arange(p)
    cosur=np.cos(2*np.pi*np.outer(u,Rn)/p); er2=np.exp(2j*np.pi*np.outer(v,(Rn**2)%p)/p)
    A=(cosur[:,None,:]*er2[None,:,:]).mean(axis=2); B=er2.mean(axis=1)
    chr_totS=h**(2*kap)*(4**kap/p)*(np.abs(A)**(2*kap)).sum()/p
    chr_nsol=h**(2*kap)*(np.abs(B)**(2*kap)).sum()/p
    return dict(tot_S=tot_S,nsol=nsol,diag_S=diag_S,ndiag=ndiag,nd_S=nd_S,nnd=nnd,
                chr_totS=chr_totS.real,chr_nsol=chr_nsol.real)

print(f"{'p':>5}{'n':>4}{'k':>3} | {'Sum_Sol S':>11}{'char pred':>12} ok | "
      f"{'diag/total':>11}{'nondiag S':>11}{'delta_N':>9}")
for (p,n,kap) in [(97,16,2),(97,16,3),(193,16,3),(193,32,3)]:
    if (p-1)%n: continue
    d=run(p,n,kap)
    ok = abs(d['tot_S']-d['chr_totS'])/max(d['tot_S'],1) < 1e-6
    Ef=None
    frac=d['diag_S']/d['tot_S'] if d['tot_S'] else float('nan')
    print(f"{p:>5}{n:>4}{kap:>3} | {d['tot_S']:>11}{d['chr_totS']:>12.2f} {'OK' if ok else 'NO'} | "
          f"{frac:>11.6f}{d['nd_S']:>11}{'':>9}")
    print(f"        |Sol|={d['nsol']} (char {d['chr_nsol']:.1f}), diag={d['ndiag']}, nondiag={d['nnd']}")
