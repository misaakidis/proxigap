#!/usr/bin/env python3
"""track3_explore.py -- TRACK 3: direct computation of Nbar for the precisely
characterized worst-case (folding-vulnerable) family, EXPLORATORY pass.

Goal (this file): understand the STRUCTURE of Nbar for the 680 indicator template
and its relatives before pushing n high:
  - is Nbar(adv_680) ~ const in k at fixed n?  (the notes measured 18 across
    k=3,4,5 at n=16 -- if so we can use small k to reach large n)
  - what is the exact composition of the clustering codewords (persistent vs
    sporadic; the gamma-family)?
  - is Nbar(in-phase) stable as p grows (gas-dead / self-averaged value)?

Exact / exhaustive; the challenge scan is p-independent (every close codeword is a
code-line a_T + gamma b_T for a k-subset T), field arithmetic uses p.  Reuses the
validated probe_line logic from cluster_lemma_validate2.py.
"""
from itertools import combinations
from math import comb, log2
import random, sys

def pr(*a, **k):
    print(*a, **k); sys.stdout.flush()

def primefactors(n):
    fs,d=set(),2
    while d*d<=n:
        while n%d==0: fs.add(d); n//=d
        d+=1
    if n>1: fs.add(n)
    return fs
def is_prime(x):
    if x<2: return False
    for q in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if x%q==0: return x==q
    d=x-1; r=0
    while d%2==0: d//=2; r+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        y=pow(a,d,x)
        if y in (1,x-1): continue
        for _ in range(r-1):
            y=y*y%x
            if y==x-1: break
        else: return False
    return True
def find_prime_1modn(n, lo):
    t=(lo//n+1)
    while True:
        cand=t*n+1
        if cand>lo and is_prime(cand): return cand
        t+=1
def mu_n(n,p):
    assert (p-1)%n==0
    for gg in range(2,p):
        h=pow(gg,(p-1)//n,p)
        if pow(h,n,p)==1 and all(pow(h,n//q,p)!=1 for q in primefactors(n)):
            return [pow(h,i,p) for i in range(n)]
    raise RuntimeError("no gen")
def inv(a,p): return pow(a%p,-1,p)

def lagrange_all(dom, T_idx, vals, p):
    xs=[dom[i] for i in T_idx]; ys=[vals[i] for i in T_idx]; out=[]
    for y in dom:
        acc=0
        for j,xj in enumerate(xs):
            num=ys[j]; den=1
            for l,xl in enumerate(xs):
                if l==j: continue
                num=num*(y-xl)%p; den=den*(xj-xl)%p
            acc=(acc+num*inv(den,p))%p
        out.append(acc%p)
    return tuple(out)

def poly_degree(dom, w, n, p):
    ninv=inv(n,p); deg=-1
    for j in range(n):
        c=0
        for x in range(n):
            c=(c + w[x]*inv(pow(dom[x],j,p),p))%p
        c=c*ninv%p
        if c!=0: deg=j
    return deg

def is_line_shared_on_S(dom,S_idx,f2,k,p):
    S=list(S_idx)
    if len(S)<=k: return True
    base=S[:k]; c=lagrange_all(dom,base,f2,p)
    return all(c[i]==f2[i] for i in S)

def probe_line(dom,k,m,p,f1,f2, want_breakdown=False):
    """Nbar = # distinct codewords clustering (agreement>=m with g_gamma=f1+gamma f2)
    for SOME gamma.  Exact/exhaustive."""
    n=len(dom)
    from collections import defaultdict, Counter
    close_at=defaultdict(dict); persistent=[]; cluster_words=set()
    n_pers_words=0; n_spor_words=0
    for T in combinations(range(n),k):
        a=lagrange_all(dom,T,f1,p); b=lagrange_all(dom,T,f2,p)
        pers=k; gxs=[]
        for x in range(n):
            if x in T: continue
            Ax=(a[x]-f1[x])%p; Bx=(b[x]-f2[x])%p
            if Bx==0:
                if Ax==0: pers+=1
            else: gxs.append(((-Ax)*inv(Bx,p))%p)
        if pers>=m:
            persistent.append((a,b)); continue
        need=max(1,m-pers)
        for g_,c_ in Counter(gxs).items():
            if c_>=need:
                cv=tuple((a[x]+g_*b[x])%p for x in range(n))
                S=frozenset(x for x in range(n) if cv[x]==(f1[x]+g_*f2[x])%p)
                if len(S)>=m:
                    close_at[g_][cv]=S; cluster_words.add(cv)
    spor_words=set(cluster_words)
    for (a,b) in persistent:
        cluster_words.add(tuple(a))
    pers_words=set(tuple(a) for (a,b) in persistent)
    # gamma-families from persistent lines that ALSO cluster at some gamma
    for g_,words in close_at.items():
        for (a,b) in persistent:
            cv=tuple((a[x]+g_*b[x])%p for x in range(n))
            S=frozenset(x for x in range(n) if cv[x]==(f1[x]+g_*f2[x])%p)
            if len(S)>=m: cluster_words.add(cv)
    res=dict(clusterN=len(cluster_words), n_pers=len(persistent),
             d2=poly_degree(dom,f2,n,p))
    if want_breakdown:
        res['n_pers_words']=len(pers_words)
        res['n_spor_words']=len(spor_words)
        res['n_active_gamma']=len(close_at)
    return res

def wt(v,p): return sum(1 for x in v if x%p!=0)

def adv680(dom,n,k,m,p,rnd):
    """the 680 indicator template: f2=1_D (|D|=m), f1=-x on D else 0."""
    D=rnd.sample(range(n),m); f2=[0]*n; f1=[0]*n
    for x in D: f2[x]=1; f1[x]=(-dom[x])%p
    return f1,f2,D

def adv680_struct(dom,n,k,m,p,which):
    """structured indicator sets D."""
    if which=="interval":
        D=list(range(m))
    elif which=="antipodal":  # first m/2 and their antipodes
        h=n//2; half=m//2; D=list(range(half))+[x+h for x in range(m-half)]
    elif which=="cosetu":     # union of mu_4 cosets to hit high weight
        D=[]
        j=0
        while len(D)<m:
            for c in (0, n//4, n//2, 3*n//4):
                if len(D)<m and (j+c)%n not in D: D.append((j+c)%n)
            j+=1
        D=D[:m]
    else: raise ValueError(which)
    f2=[0]*n; f1=[0]*n
    for x in D: f2[x]=1; f1[x]=(-dom[x])%p
    return f1,f2,D

if __name__=="__main__":
    pr("### TRACK 3 EXPLORATION: structure of Nbar for the 680 indicator template ###\n")

    # ----- (A) k-dependence of Nbar(adv_680) at fixed n -----
    pr("(A) k-dependence of Nbar for the adv_680 template at n=16 (in-phase p)")
    n=16
    for m in [8]:
        for k in range(2, m):
            w=m-k
            p=find_prime_1modn(n, 20000)  # comfortably in-phase for small n
            dom=mu_n(n,p); rnd=random.Random(42)
            f1,f2,D=adv680(dom,n,k,m,p,rnd)
            r=probe_line(dom,k,m,p,f1,f2,want_breakdown=True)
            pr(f"   n={n} k={k} m={m} w={w}: Nbar={r['clusterN']:>4}  "
               f"deg(f2)={r['d2']}  wt(f2)={wt(f2,p)}  "
               f"[pers_words={r['n_pers_words']} spor_words={r['n_spor_words']} "
               f"active_gamma={r['n_active_gamma']}]")
    pr("")

    # ----- (B) p-stability (in-phase gas-dead value) at n=16, k=4, m=8 -----
    pr("(B) p-stability of Nbar(adv_680): does it settle to a gas-dead value?")
    n,k,m=16,4,8
    for p in [find_prime_1modn(n,x) for x in (200, 2000, 20000, 200000, 2000000)]:
        dom=mu_n(n,p); rnd=random.Random(42)
        f1,f2,D=adv680(dom,n,k,m,p,rnd)
        r=probe_line(dom,k,m,p,f1,f2)
        w=m-k; K=min(2*m,n); thr=(1/(2*(w/n)))*(1+log2(K))
        pr(f"   p={p:>9} log2p={log2(p):5.2f} (inphase>{thr:.1f}? "
           f"{'Y' if log2(p)>thr else 'N'}): Nbar={r['clusterN']}")
    pr("")

    # ----- (C) growth of Nbar(adv_680) in n, at SMALL fixed k -----
    pr("(C) growth of Nbar(adv_680) in n at small fixed k (m=k+w), various structures")
    for (k,w) in [(2,4),(3,4)]:
        pr(f"   -- k={k}, w={w} (m={k+w}) --")
        for n in [8,16,32,64]:
            if k+w> n: continue
            m=k+w
            p=find_prime_1modn(n, max(50000, n*n*40))
            dom=mu_n(n,p); rnd=random.Random(7)
            best=0; bestlab=None
            # random samples
            for s in range(6):
                r2=random.Random(100+s)
                f1,f2,D=adv680(dom,n,k,m,p,r2)
                rr=probe_line(dom,k,m,p,f1,f2)
                if rr['clusterN']>best: best=rr['clusterN']; bestlab=f"rand{s}"
            # structured
            for which in ["interval","antipodal","cosetu"]:
                f1,f2,D=adv680_struct(dom,n,k,m,p,which)
                rr=probe_line(dom,k,m,p,f1,f2)
                if rr['clusterN']>best: best=rr['clusterN']; bestlab=which
            pr(f"      n={n:>3} m={m}: max Nbar over family = {best:>4}  ({bestlab})   "
               f"[n={n}, n-1={n-1}, 2n={2*n}]")
    pr("\n(done exploration)")
