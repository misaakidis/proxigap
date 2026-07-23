#!/usr/bin/env python3
"""track3_confirm.py -- TRACK 3 lean confirmations:
  (1) n=256 point on the ladder (max-achieving generators only) -> expect 258 = n+2
  (2) weight-ratio sweep m/n in {0.375,0.5,0.625}: closed form of Nbar vs (n,m)
  (3) k-robustness: Nbar(indicator) at k=3 for n in {32,64} == n+2 (not a k=2 artifact)
  (4) p-stability: Nbar settles to a gas-dead value as p grows (in-phase invariance)
Exact/exhaustive; reuses validated probe_line.
"""
import sys, time, random
from math import log2
from experiments.track3_explore import (find_prime_1modn, mu_n, probe_line, wt,
    adv680, adv680_struct)
def pr(*a,**k): print(*a,**k); sys.stdout.flush()

def best_indicator(dom,n,k,m,p,nrand=6,seed=1):
    best=-1;lab=None;bd=None
    for s in range(nrand):
        f1,f2,D=adv680(dom,n,k,m,p,random.Random(1000*seed+s))
        rr=probe_line(dom,k,m,p,f1,f2,want_breakdown=True)
        if rr['clusterN']>best: best,lab,bd=rr['clusterN'],f"rand{s}",rr
    for which in ["interval","antipodal","cosetu"]:
        f1,f2,D=adv680_struct(dom,n,k,m,p,which)
        rr=probe_line(dom,k,m,p,f1,f2,want_breakdown=True)
        if rr['clusterN']>best: best,lab,bd=rr['clusterN'],which,rr
    return best,lab,bd

if __name__=="__main__":
    pr("### TRACK 3 CONFIRMATIONS ###\n")

    pr("(1) n=256 ladder point (k=2, m=128), max over indicator family:")
    n,k,m=256,2,128; p=find_prime_1modn(n, 4000); dom=mu_n(n,p)
    t0=time.time(); best,lab,bd=best_indicator(dom,n,k,m,p,nrand=3,seed=1)
    pr(f"   n=256 m=128: maxNbar={best}  (n+2={n+2})  spor_w={bd['n_spor_words']} "
       f"act_g={bd['n_active_gamma']} deg={bd['d2']}  [{lab}, {time.time()-t0:.0f}s]\n")

    pr("(2) weight-ratio sweep: Nbar vs (n,m) for m/n in {0.375,0.5,0.625}, k=2")
    pr(f"   {'n':>4}{'m':>5}{'ratio':>7}{'Nbar':>6}{'n+2':>6}{'m+1':>6}{'spor_w':>8}{'act_g':>7}")
    for n in [32,64]:
        for ratio in [0.375,0.5,0.625]:
            m=round(ratio*n); k=2
            p=find_prime_1modn(n,4000); dom=mu_n(n,p)
            f1,f2,D=adv680(dom,n,k,m,p,random.Random(5))
            rr=probe_line(dom,k,m,p,f1,f2,want_breakdown=True)
            pr(f"   {n:>4}{m:>5}{ratio:>7.3f}{rr['clusterN']:>6}{n+2:>6}{m+1:>6}"
               f"{rr['n_spor_words']:>8}{rr['n_active_gamma']:>7}")
    pr("")

    pr("(3) k-robustness: indicator Nbar at k=3 (vs k=2) -- confirm not a k=2 artifact")
    for n in [32,64]:
        m=n//2; p=find_prime_1modn(n,4000); dom=mu_n(n,p)
        row=[]
        for k in [2,3]:
            f1,f2,D=adv680(dom,n,k,m,p,random.Random(5))
            rr=probe_line(dom,k,m,p,f1,f2)
            row.append((k,rr['clusterN']))
        pr(f"   n={n} m={m}: "+", ".join(f"k={k}:Nbar={v}" for k,v in row)+f"   (n+2={n+2})")
    pr("")

    pr("(4) p-stability: Nbar(indicator n=32,k=2,m=16) as p grows (in-phase invariance)")
    n,k,m=32,2,16
    for lo in [100,2000,50000,2000000,80000000]:
        p=find_prime_1modn(n,lo); dom=mu_n(n,p)
        f1,f2,D=adv680(dom,n,k,m,p,random.Random(5))
        rr=probe_line(dom,k,m,p,f1,f2)
        pr(f"   p={p:>10} (log2={log2(p):5.2f}): Nbar={rr['clusterN']}")
