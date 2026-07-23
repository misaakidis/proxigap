#!/usr/bin/env python3
"""track3_growth.py -- TRACK 3: growth law of max Nbar over the worst-case
(folding-vulnerable) family {wt(e_o)/n > gamma}, deg~n/2..n-1, weight ~ const frac.

Exploration established Nbar(adv_680) is k-INDEPENDENT in the stable window
(w>=~3): 18 at n=16, 34 at n=32 for k in {2,3,4,5}.  We therefore use k=2 (scan
cost C(n,2)=O(n^2)) to push n high, and MAXIMIZE Nbar over the narrow family
(random and structured indicator sets D, several weight ratios m/n, plus
maximal-weight-odd-part errors) at each n, recording max Nbar and its composition.

Fit max Nbar vs n across n in {16,32,64,128,256}:  O(1) / Theta(n) / Theta(n log n)
/ poly / super-poly.  Reuses validated probe_line (cluster_lemma_validate2.py).

Everything exact/exhaustive; challenge scan p-independent, field arith mod p (p
chosen in-phase: for the m~n/2 template gamma=w/n~1/2 so threshold ~ 1+log2 n, tiny).
"""
from itertools import combinations
from math import comb, log2
import random, sys, time
from experiments.track3_explore import (find_prime_1modn, mu_n, inv, lagrange_all,
    poly_degree, probe_line, wt, adv680, adv680_struct)

def pr(*a, **k):
    print(*a, **k); sys.stdout.flush()

def maxodd_error(dom, n, k, m, p, rnd):
    """A generator = odd decimation e_o of a maximal-weight non-antipodal error e
    on mu_n; f1 = a far word.  This is the 'maximal-weight-odd-part' relative.
    We build e_o directly as a high-weight, high-degree word on mu_n (weight ~ m),
    which is exactly the object the peel identity isolates."""
    # e_o: high-weight word, values random nonzero on a size-m support, deg ~ n-1
    supp = rnd.sample(range(n), m)
    f2 = [0]*n
    for x in supp: f2[x] = rnd.randrange(1, p)
    # f1: far word aligned to help clustering -- put f1 = -x*ind_supp (template-like)
    f1 = [0]*n
    for x in supp: f1[x] = (-dom[x]) % p
    return f1, f2

def family_max(dom, n, k, m, p, nrand=8, seed=0):
    """max Nbar over the narrow family at (n,k,m); returns (best, label, breakdown)."""
    best=-1; lab=None; bd=None
    # random indicator templates
    for s in range(nrand):
        r2=random.Random(1000*seed+s)
        f1,f2,D=adv680(dom,n,k,m,p,r2)
        rr=probe_line(dom,k,m,p,f1,f2,want_breakdown=True)
        if rr['clusterN']>best: best=rr['clusterN']; lab=f"ind_rand{s}"; bd=rr
    # structured indicators
    for which in ["interval","antipodal","cosetu"]:
        f1,f2,D=adv680_struct(dom,n,k,m,p,which)
        rr=probe_line(dom,k,m,p,f1,f2,want_breakdown=True)
        if rr['clusterN']>best: best=rr['clusterN']; lab="ind_"+which; bd=rr
    # maximal-weight-odd-part errors
    for s in range(nrand):
        r2=random.Random(9000*seed+s)
        f1,f2=maxodd_error(dom,n,k,m,p,r2)
        rr=probe_line(dom,k,m,p,f1,f2,want_breakdown=True)
        if rr['clusterN']>best: best=rr['clusterN']; lab=f"maxodd{s}"; bd=rr
    return best, lab, bd

def fit_report(ns, ys):
    """Fit ys vs ns to candidate growth laws; report which fits best (R^2)."""
    import math
    N=len(ns)
    def r2(pred):
        ybar=sum(ys)/N; ss_tot=sum((y-ybar)**2 for y in ys)
        ss_res=sum((y-pf)**2 for y,pf in zip(ys,pred))
        return 1-ss_res/ss_tot if ss_tot>0 else 1.0
    def linfit(xs):  # ys ~ a*xs + b least squares
        n=len(xs); sx=sum(xs); sy=sum(ys); sxx=sum(x*x for x in xs); sxy=sum(x*y for x,y in zip(xs,ys))
        den=n*sxx-sx*sx
        if den==0: return 0,sy/n
        a=(n*sxy-sx*sy)/den; b=(sy-a*sx)/n; return a,b
    out={}
    # constant
    ybar=sum(ys)/N; out['const']=(r2([ybar]*N), f"={ybar:.1f}")
    # linear a*n+b
    a,b=linfit(ns); out['linear(n)']=(r2([a*x+b for x in ns]), f"={a:.3f}n+{b:.2f}")
    # n log n
    xs=[x*math.log2(x) for x in ns]; a,b=linfit(xs); out['n_logn']=(r2([a*x+b for x in xs]), f"={a:.3f} n log2 n+{b:.2f}")
    # power law: log y = c + s log n
    lx=[math.log2(x) for x in ns]; ly=[math.log2(y) for y in ys]
    n_=len(lx); sx=sum(lx); sy=sum(ly); sxx=sum(x*x for x in lx); sxy=sum(x*y for x,y in zip(lx,ly))
    den=n_*sxx-sx*sx; s=(n_*sxy-sx*sy)/den; c=(sy-s*sx)/n_
    pred=[2**(c+s*x) for x in lx]
    ybar=sum(ys)/N; ss_tot=sum((y-ybar)**2 for y in ys); ss_res=sum((y-pf)**2 for y,pf in zip(ys,pred))
    out['power(n^s)']=(1-ss_res/ss_tot if ss_tot>0 else 1.0, f"~n^{s:.3f}")
    return out, s

if __name__=="__main__":
    pr("### TRACK 3: growth law of max Nbar over the worst-case indicator/odd-part family ###\n")
    pr("Using k=2 (Nbar is k-independent in the stable window w>=3).")
    pr("Family = {random+structured indicators 1_D, maximal-weight-odd-part errors},")
    pr("maximized over ~19 generators per (n, weight-ratio).\n")

    ladder = [16, 32, 64, 128, 256]
    ratios = [0.5]     # m/n ; the deployment n/2-weight template (main)
    k = 2
    results = {}  # ratio -> list of (n, maxNbar, label, breakdown)
    for ratio in ratios:
        pr(f"=== weight ratio m/n = {ratio} (agreement threshold = weight = |D|) ===")
        pr(f"  {'n':>5}{'m':>5}{'maxNbar':>9}{'n+2':>6}{'label':>14}{'spor_w':>8}{'act_g':>7}{'pers_w':>7}{'deg':>5}{'sec':>7}")
        rows=[]
        for n in ladder:
            m = round(ratio*n)
            if m<=k or m>=n: continue
            # in-phase prime: gamma=(m-k)/n ~ ratio, thresh ~ (1/(2*ratio))(1+log2 min(2m,n))
            w=m-k; K=min(2*m,n); thr=(1/(2*(w/n)))*(1+log2(K))
            p=find_prime_1modn(n, max(1000, int(2**(thr+3))))
            dom=mu_n(n,p)
            t0=time.time()
            nr = 8 if n<=128 else 5
            best,lab,bd = family_max(dom,n,k,m,p,nrand=nr,seed=1)
            dt=time.time()-t0
            sw=bd.get('n_spor_words','?'); ag=bd.get('n_active_gamma','?'); pw=bd.get('n_pers_words','?')
            pr(f"  {n:>5}{m:>5}{best:>9}{n+2:>6}{lab:>14}{sw:>8}{ag:>7}{pw:>7}{bd['d2']:>5}{dt:>7.1f}")
            rows.append((n,best,lab,bd))
        results[ratio]=rows

    pr("\n### GROWTH FIT (main ratio 0.5) ###")
    rows=results[0.5]
    ns=[r[0] for r in rows]; ys=[r[1] for r in rows]
    pr(f"  n     : {ns}")
    pr(f"  maxNbar: {ys}")
    fits,s = fit_report(ns,ys)
    for name,(r2v,desc) in sorted(fits.items(), key=lambda kv:-kv[1][0]):
        pr(f"    {name:<14} R^2={r2v:.5f}  {desc}")
    pr(f"  power-law exponent s = {s:.3f}  (s~1 => Theta(n); s>1 & rising => super-linear)")
    # explicit ratio test for O(1) vs Theta(n)
    pr("  successive ratios maxNbar(2n)/maxNbar(n):")
    for i in range(1,len(ys)):
        pr(f"    n {ns[i-1]}->{ns[i]}: {ys[i]/ys[i-1]:.3f}  (Theta(n) predicts ~2.0)")
