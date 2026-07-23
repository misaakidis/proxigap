#!/usr/bin/env python3
"""a2_second_moment.py -- Lemma A2 via SECOND MOMENT / concentration.

Target: Nbar = #{c in C=RS[mu_n,k] : exists gamma, agr(c, f1+gamma f2) >= a}
for a HIGH-degree generator f2 (the C1 residual sector). Reduction 2.1:
Nbar <= |Lambda(D,>=a,f1)|, D = C+<f2>.

The clean reduction this note leans on (verified separately):
    Nbar <= |Gamma| * Lambda0,   Gamma = {gamma : Lambda(C,>=a, f1-gamma f2) >= 1},
with Lambda0 = poly the FROZEN-STRIP theorem (fixed word of C, any word). So the
whole residual is |Gamma| <= poly in the worst case over small-e2 f2.

B8 (Lean) gives the ANNEALED first moment E_{f2}[Nbar] <= A(a) << 1 in-phase. This
script attacks the SECOND moment: quench BOTH words with controlled excess agreement
e2 = m2 - k of f2 with C, and measure
   mu = E[Nbar], E2 = E[Nbar^2], Var, ratio E2/mu (the "second-moment ratio"),
   MAX over the sampled family, and the JOINT (e2, Nbar) law.

Central questions:
  (Q1) Within small-e2 (f2 far from C), is E[Nbar^2] ~ mu (Poisson-controlled,
       so heavy tail thin) or inflated (heavy tail -> some f2 have large Nbar)?
  (Q2) Is large Nbar CONFINED to larger e2 (the e2 dial)? -> supports angle (b):
       classify the bad-f2 family as the large-e2 near-generators.
  (Q3) How does the MAX over the small-e2 family behave vs poly(n)? (angle (a))

Exact/exhaustive per f2, p-independent challenge scan (code-line a_T + gamma b_T).
Small-n (16) is CONSISTENCY evidence only; cannot separate poly(n) from O(1).
"""
from itertools import combinations
from math import comb, log2
from collections import Counter, defaultdict
import random, sys

def pr(*a, **k):
    print(*a, **k); sys.stdout.flush()

def egcd(a,b):
    if b==0: return (a,1,0)
    g,x,y=egcd(b,a%b); return (g,y,x-(a//b)*y)
_INV=None; _P=None
def build_inv(p):
    global _INV,_P
    if _P==p and _INV is not None: return
    if p>8_000_000: _INV=None; _P=None; return
    t=[0]*p; t[1]=1
    for a in range(2,p): t[a]=(-(p//a)*t[p%a])%p
    _INV=t; _P=p
def inv(a,p):
    a%=p
    if _INV is not None and _P==p: return _INV[a]
    return egcd(a,p)[1]%p
def primefactors(n):
    fs,d=set(),2
    while d*d<=n:
        while n%d==0: fs.add(d); n//=d
        d+=1
    if n>1: fs.add(n)
    return fs
def mu_n(n,p):
    assert (p-1)%n==0
    for g in range(2,p):
        h=pow(g,(p-1)//n,p)
        if pow(h,n,p)==1 and all(pow(h,n//q,p)!=1 for q in primefactors(n)):
            return [pow(h,i,p) for i in range(n)]
    raise RuntimeError("no gen")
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

def build_lagrange_cache(dom,k,p):
    """For each k-subset T and each x in dom, the k Lagrange weights L_{T,j}(x)
    so interpolate(word|T)(x) = sum_j word[T[j]] * L_{T,j}(x). Precomputed once."""
    n=len(dom); subsets=list(combinations(range(n),k)); cache={}
    for T in subsets:
        xs=[dom[i] for i in T]
        W=[]  # W[xidx] = [L_{T,0}(x),...,L_{T,k-1}(x)]
        for x in dom:
            row=[]
            for j,xj in enumerate(xs):
                num=1; den=1
                for l,xl in enumerate(xs):
                    if l==j: continue
                    num=num*(x-xl)%p; den=den*(xj-xl)%p
                row.append(num*inv(den,p)%p)
            W.append(row)
        cache[T]=W
    return subsets, cache

def interp_on_dom(word, T, W, p):
    ys=[word[i] for i in T]
    return tuple(sum(ys[j]*W[x][j] for j in range(len(ys)))%p for x in range(len(W)))

def m2_excess(word,k,subsets,cache,p):
    """m2 = max_{u in C} agr(u, word); e2 = m2-k. Exhaustive over k-subsets."""
    n=len(cache[subsets[0]]); best=k
    for T in subsets:
        c=interp_on_dom(word,T,cache[T],p)
        agr=sum(1 for x in range(n) if c[x]==word[x])
        if agr>best: best=agr
    return best-k

def nbar_exact(f1,f2,m,subsets,cache,p):
    """Nbar = #distinct codewords c with agr(c, f1+gamma f2)>=m for some gamma.
    Code-line enumeration a_T+gamma b_T over k-subsets T (p-independent)."""
    n=len(cache[subsets[0]]); cluster=set()
    for T in subsets:
        W=cache[T]
        a=interp_on_dom(f1,T,W,p); b=interp_on_dom(f2,T,W,p)
        pers=len(T); gxs=[]
        for x in range(n):
            if x in T: continue
            Ax=(a[x]-f1[x])%p; Bx=(b[x]-f2[x])%p
            if Bx==0:
                if Ax==0: pers+=1
            else: gxs.append(((-Ax)*inv(Bx,p))%p)
        if pers>=m:
            cluster.add(tuple(a)); continue   # all-gamma line-shared (persistent)
        need=max(1,m-pers)
        for g_,c_ in Counter(gxs).items():
            if c_>=need:
                cv=tuple((a[x]+g_*b[x])%p for x in range(n))
                agr=sum(1 for x in range(n) if cv[x]==(f1[x]+g_*f2[x])%p)
                if agr>=m: cluster.add(cv)
    return len(cluster)

def rand_word(p,n,rnd): return [rnd.randrange(p) for _ in range(n)]

def plant_word(codeword,agree_pts,p,n,rnd):
    """word agreeing with codeword on exactly `agree_pts` positions (rest randomized off)."""
    S=set(rnd.sample(range(n),agree_pts)); w=list(codeword)
    for x in range(n):
        if x not in S:
            d=rnd.randrange(1,p); w[x]=(w[x]+d)%p
    return w

def stats(xs):
    N=len(xs); mu=sum(xs)/N; e2=sum(v*v for v in xs)/N
    var=e2-mu*mu; mx=max(xs)
    return dict(N=N,mu=mu,E2=e2,var=var,mx=mx,
                ratio=(e2/mu if mu>0 else float('nan')),
                fisher=(var/mu if mu>0 else float('nan')))

def run(n,k,m,p,nsamp=3000,seed=1):
    build_inv(p); dom=mu_n(n,p); w=m-k; rho=k/n
    dJ=1-rho**0.5; delta=(n-m)/n
    d0=1
    while d0<=w: d0*=2
    B=n//d0; lam0=comb(B,B//2); K=min(2*m,n)
    thr=(1/(2*(w/n)))*(1+log2(K)); inph=log2(p)>thr
    Aa=comb(n,m)*p**(k+1-m)  # annealed A(a), a=m ; dim D = k+1
    pr("="*104)
    pr(f"CELL n={n} k={k} m(agr=a)={m} w={w} rho={rho:.3f} delta={delta:.3f} "
       f"Johnson={dJ:.3f} {'PAST-J' if delta>dJ else 'below-J'}")
    pr(f"  p={p} log2p={log2(p):.2f} base thresh={thr:.2f} "
       f"{'IN-PHASE' if inph else 'OUT(gas)'}  Lambda0=C({B},{B//2})={lam0}  "
       f"annealed A(a)=C(n,a)q^(k+1-a)={Aa:.3e}")
    subsets,cache=build_lagrange_cache(dom,k,p)
    rnd=random.Random(seed)

    # ---- Ensemble 1: BOTH words random (quenched, generic e2 -- typically small) ----
    pr("\n[E1] both words random (quenched); e2 typically 0..O(1). measuring Nbar law + (e2,Nbar) joint")
    nb=[]; joint=defaultdict(list); e2hist=Counter()
    for _ in range(nsamp):
        f1=rand_word(p,n,rnd); f2=rand_word(p,n,rnd)
        N=nbar_exact(f1,f2,m,subsets,cache,p); nb.append(N)
        e2=m2_excess(f2,k,subsets,cache,p); e2hist[e2]+=1; joint[e2].append(N)
    s=stats(nb)
    pr(f"  Nbar: N={s['N']} mean={s['mu']:.4f} E[N^2]={s['E2']:.4f} var={s['var']:.4f} "
       f"MAX={s['mx']} | E2/mu={s['ratio']:.3f} Fisher var/mu={s['fisher']:.3f}")
    pr(f"  Nbar histogram: {dict(sorted(Counter(nb).items()))}")
    pr(f"  e2 histogram   : {dict(sorted(e2hist.items()))}")
    pr(f"  (e2 -> Nbar): " + "  ".join(
        f"e2={e2}: n={len(v)} meanN={sum(v)/len(v):.3f} maxN={max(v)}"
        for e2,v in sorted(joint.items())))

    # ---- Ensemble 2: e2 DIAL (plant f2 at controlled agreement with a codeword) ----
    pr("\n[E2] e2 dial: f2 planted to agree with a codeword on j positions (j=k..m+2); f1 random")
    pr(f"  {'plant_j':>8}{'e2~':>6}{'samp':>6}{'meanNbar':>10}{'E[N^2]':>10}{'maxNbar':>9}{'E2/mu':>8}")
    for j in range(k, min(m+3,n)+1):
        nb2=[]; e2s=[]
        S=max(300, nsamp//6)
        r2=random.Random(1000+j)
        for _ in range(S):
            cw=interp_on_dom(rand_word(p,n,r2),tuple(range(k)),cache[tuple(range(k))],p)
            f2=plant_word(cw,j,p,n,r2)
            f1=rand_word(p,n,r2)
            nb2.append(nbar_exact(f1,f2,m,subsets,cache,p))
            e2s.append(m2_excess(f2,k,subsets,cache,p))
        st=stats(nb2); meane2=sum(e2s)/len(e2s)
        pr(f"  {j:>8}{meane2:>6.1f}{st['N']:>6}{st['mu']:>10.4f}{st['E2']:>10.3f}"
           f"{st['mx']:>9}{st['ratio']:>8.2f}")
    pr("")

if __name__=="__main__":
    # in-phase past-Johnson cell (the anchor rate of cluster_lemma_validate2)
    run(16,5,8,10337,nsamp=3000,seed=1)
    # a second in-phase rate
    run(16,4,7,8017,nsamp=3000,seed=2)
    # gas-alive control (out of phase): expect inflated Nbar / heavy tail
    run(16,5,8,97,nsamp=3000,seed=3)
