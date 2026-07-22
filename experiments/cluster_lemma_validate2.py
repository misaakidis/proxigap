#!/usr/bin/env python3
"""cluster_lemma_validate2.py -- second-cell validation of the CLUSTER-COUNT LEMMA
in covered (in-phase) cells, testing the DEGREE-STRATIFIED theorem this session
establishes and locating its obstruction boundary.

New this session (cluster-count charge, successor to ca_transfer_probe.py and
cluster_count_validate.py).  Runs UNBUFFERED (flush=True) so background progress
is visible.

WHAT IS BEING VALIDATED (the theorem, not just a probe):

  (LOW-DEGREE SECTOR -- THM, this session).  For a non-degenerate line {f1+gamma f2}
  with f2 of POLYNOMIAL DEGREE d2, the injective coset-dictionary reduction
        c |-> d_c := c - gamma_c f2   (c a C-codeword clustering at gamma_c)
  lands d_c in Lambda(D, 1-(t+1)/n, f1),  D = C + <f2> subset RS[mu_n, d2+1].
  Hence   Nbar <= | Lambda( RS[mu_n, d2+1], agreement>=t+1, f1 ) |,
  and when the BIGGER code RS[mu_n,d2+1] is in-phase at excess w''=(t+1)-(d2+1)
  (norm-per-rung applied to the bigger code) that fixed-word list is condensate-
  classified = poly(n).  So the cluster lemma HOLDS as a THM whenever d2 < t and
  log2 p exceeds the bigger-code rigidity threshold.

  OBSTRUCTION (named, this session).  For HIGH-degree f2 (d2 >= t, incl. the 680
  adversarial template d2 ~ n-1) the augmented code D has NO in-phase RS superset;
  the provable bound |Lambda(RS[mu_n,d2+1],...)| becomes VACUOUS (the bigger code
  has nonpositive excess -> its list is all of the code).  What in-phase still buys
  is the ANNEALED benchmark A(t+1)=C(n,t+1) q^{k-t} << 1 (gas dead IN EXPECTATION);
  the residual quenched-vs-annealed gap IS the campaign's self-averaging conjecture.

WHAT THE TABLE SHOWS, per line:
  d2      = poly-degree of f2
  Nbar    = measured cluster count (distinct codewords clustering at some gamma), exact
  augList = |Lambda(RS[mu_n,d2+1], >=t+1, f1)|   -- the PROVABLE upper bound (exhaustive)
  bound?  = "THM" if the augmented bound is valid AND poly (d2<t and in-phase for
            the bigger code), else "vac" (obstruction sector: Nbar measured small but
            only self-averaging-conjecturally bounded)
  maxList = max fixed-word list over active gammas (should be <= Lambda0-scale in-phase)
  MCAbad  = # MCA-bad challenges (the harmless n/|F| floor in-phase)

Method is exact/exhaustive, p-INDEPENDENT in the challenge scan (every close codeword
has agreement>=m>k so it is a code-line a_T+gamma b_T for a k-subset T; enumerate all
C(n,k) code-lines, collect sporadic challenges from the finite candidate set, account
persistent all-gamma line-shared codewords separately).
"""
from itertools import combinations
from math import comb, log2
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
    if p>4_000_000: _INV=None; _P=None; return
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
def find_prime_1modn(n, lo):
    t=(lo//n+1)
    while True:
        cand=t*n+1
        if cand>lo and is_prime(cand): return cand
        t+=1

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
    ninv=inv(n,p); deg=0
    for j in range(n):
        c=0
        for x in range(n):
            c=(c + w[x]*inv(pow(dom[x],j,p),p))%p
        c=c*ninv%p
        if c!=0: deg=j
    return deg

def eval_poly_on_dom(dom, coeffs, p):
    """coeffs low->high; evaluate on all of dom."""
    return tuple(sum(coeffs[j]*pow(x,j,p) for j in range(len(coeffs)))%p for x in dom)

def is_line_shared_on_S(dom,S_idx,f2,k,p):
    S=list(S_idx)
    if len(S)<=k: return True
    base=S[:k]; c=lagrange_all(dom,base,f2,p)
    return all(c[i]==f2[i] for i in S)

def fixed_word_list(dom, code_dim, agr, f1, p):
    """|Lambda(RS[mu_n,code_dim], agreement>=agr, f1)|, exhaustive & p-independent.
    Every list member agrees on >=agr>=code_dim points, so equals interpolate(f1|T)
    for a code_dim-subset T of its >=agr agreement set.  Enumerate T, dedupe."""
    n=len(dom); words=set()
    if code_dim>n or agr>n: return 0
    for T in combinations(range(n), code_dim):
        c=lagrange_all(dom,T,f1,p)
        agree=sum(1 for x in range(n) if c[x]==f1[x])
        if agree>=agr: words.add(c)
    return len(words)

def probe_line(dom,k,m,p,f1,f2):
    n=len(dom)
    from collections import defaultdict, Counter
    close_at=defaultdict(dict); persistent=[]; cluster_words=set()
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
    maxlist=0; bad=0; pers_ok=True
    for (a,b) in persistent:
        Sp=frozenset(x for x in range(n) if a[x]==f1[x] and b[x]==f2[x])
        if len(Sp)>=m and not is_line_shared_on_S(dom,Sp,f2,k,p): pers_ok=False
        cluster_words.add(tuple(a))
    for g_,words in close_at.items():
        full=dict(words)
        for (a,b) in persistent:
            cv=tuple((a[x]+g_*b[x])%p for x in range(n))
            S=frozenset(x for x in range(n) if cv[x]==(f1[x]+g_*f2[x])%p)
            if len(S)>=m:
                full[cv]=S; cluster_words.add(cv)
        maxlist=max(maxlist,len(full))
        if any(not is_line_shared_on_S(dom,S,f2,k,p) for S in words.values()):
            bad+=1
    return dict(clusterN=len(cluster_words), maxlist=maxlist, bad=bad,
                n_pers=len(persistent), pers_ok=pers_ok,
                d2=poly_degree(dom,f2,n,p))

def make_degree_battery(dom,k,m,p,seed=0):
    """Lines with CONTROLLED f2 degree d2 = k-1, k, ..., n-1, plus adversarial templates.
    f1 fixed near-code so p(L)>0; f2 = eval of a random deg-d2 poly (exact degree)."""
    n=len(dom); rnd=random.Random(seed); lines=[]
    def rc(): return lagrange_all(dom,tuple(range(k)),[rnd.randrange(p) for _ in range(n)],p)
    def plant(cw,supp):
        v=list(cw)
        for x in supp: v[x]=(v[x]+rnd.randrange(1,p))%p
        return v
    u1=rc()
    f1=plant(u1,rnd.sample(range(n),n-m))
    for d2 in range(k-1, n):
        coeffs=[rnd.randrange(p) for _ in range(d2+1)]
        coeffs[d2]=rnd.randrange(1,p)  # exact degree d2
        f2=eval_poly_on_dom(dom,coeffs,p)
        lines.append((f"deg{d2}", f1, list(f2)))
    # adversarial 680 template (high degree): f2 = indicator of an m-subset
    D=rnd.sample(range(n),m); f2t=[0]*n; f1t=[0]*n
    for x in D: f2t[x]=1; f1t[x]=(-(dom[x]))%p
    lines.append(("adv_680", f1t, f2t))
    # coset-structured (antipodal) f2 -- the condensate structure, high degree
    d0=1
    while d0<=(m-k): d0*=2
    f2c=[1 if x<n//2 else (p-1) for x in range(n)]
    lines.append(("condensate", f1, f2c))
    return lines

def run_cell(n,k,m,p,tag,seed=0):
    build_inv(p)
    dom=mu_n(n,p); w=m-k; rho=k/n; dJ=1-rho**0.5; delta=(n-m)/n; t=m-1
    d0=1
    while d0<=w: d0*=2
    B=n//d0; lam0=comb(B,B//2); K=min(2*m,n); thresh=(1/(2*(w/n)))*(1+log2(K))
    inph=log2(p)>thresh
    pr("="*100)
    pr(f"CELL {tag}: n={n} k={k} m(agr)={m} w={w} rho={rho:.3f} delta={delta:.3f} "
       f"Johnson={dJ:.3f} -> {'PAST-J' if delta>dJ else 'below-J'}   t(spor)={t}")
    pr(f"  p={p} log2p={log2(p):.2f}  base-code thresh={thresh:.2f} -> "
       f"{'IN-PHASE' if inph else 'OUT(gas alive)'}   B={B} Lambda0=C({B},{B//2})={lam0}")
    # bigger-code (augmented-RS) in-phase boundary: d2 for which RS[mu_n,d2+1] is in-phase
    # at excess w''=(t+1)-(d2+1)=t-d2 : need log2p > (1/(2*(t-d2)/n))(1+log2 K'').
    d2max=None
    for d2 in range(k-1, t):
        wpp=t-d2
        if wpp<=0: continue
        thr=(1/(2*(wpp/n)))*(1+log2(K))
        if log2(p)>thr: d2max=d2
    pr(f"  augmented-RS in-phase up to d2 <= {d2max} (bigger code RS[mu_n,d2+1] covered => Nbar poly THM)")
    pr(f"  {'line':<11}{'d2':>4}{'Nbar':>6}{'augList':>9}{'bound?':>8}{'maxList':>9}{'MCAbad':>8}{'persOK':>8}")
    rows=[]
    for name,f1,f2 in make_degree_battery(dom,k,m,p,seed):
        r=probe_line(dom,k,m,p,f1,f2)
        d2=r['d2']
        code_dim=d2+1
        valid = (code_dim<=n) and (t+1>=code_dim) and (d2max is not None and d2<=d2max)
        aug = fixed_word_list(dom, code_dim, t+1, f1, p) if code_dim<=n and t+1>=code_dim else -1
        btag = "THM" if valid else "vac"
        pr(f"  {name:<11}{d2:>4}{r['clusterN']:>6}{aug:>9}{btag:>8}{r['maxlist']:>9}"
           f"{r['bad']:>8}{str(r['pers_ok']):>8}")
        rows.append((name,d2,r['clusterN'],aug,btag,r['maxlist'],r['bad']))
    viol=[row for row in rows if row[4]=="THM" and row[3]>=0 and row[2]>row[3]]
    pr(f"  [check] THM-sector Nbar<=augList violations: {len(viol)} "
       f"{'(OK)' if not viol else '!!! '+str(viol)}")
    pr("")
    return rows

def blowup_demo(p=10337, n=16, k=5, m=8, seed=11):
    """B10 near-codeword blowup: f1 near c0 AND f2 near v (v != 0) on a common m-subset
    => the family c0 + gamma*v is a (t+1)-cluster at EVERY gamma => Nbar = |F|.
    Demonstrates the naive (raw-line) lemma is FALSE; leader reps are forced."""
    build_inv(p); dom=mu_n(n,p); rnd=random.Random(seed)
    c0=lagrange_all(dom,tuple(range(k)),[rnd.randrange(p) for _ in range(n)],p)
    vv=lagrange_all(dom,tuple(range(k)),[rnd.randrange(p) for _ in range(n)],p)
    S=rnd.sample(range(n), m)
    f1=[c0[x] if x in S else rnd.randrange(p) for x in range(n)]
    f2=[vv[x] if x in S else rnd.randrange(p) for x in range(n)]
    cnt=0
    for gamma in range(p):
        c=tuple((c0[x]+gamma*vv[x])%p for x in range(n))
        agr=sum(1 for x in range(n) if c[x]==(f1[x]+gamma*f2[x])%p)
        if agr>=m: cnt+=1
    pr("="*100)
    pr(f"B10 BLOWUP DEMO (n={n},k={k},m={m},p={p}): f1 near c0, f2 near v!=0, common |S|={m}")
    pr(f"  # gammas where c0+gamma*v is a (t+1)-cluster: {cnt} of {p}  -> Nbar = O(|F|)")
    pr(f"  => naive lemma FALSE on raw lines; TRUE only on coset-leader reps (B10 translation).")
    pr("")

if __name__=="__main__":
    # anchor: reproduce the probe cell rate (k=5,m=8,w=3) in-phase + control
    run_cell(16,5,8,10337,"ANCHOR probe-rate k5m8 (in-phase)")
    run_cell(16,5,8,97,"ANCHOR control (gas alive)")
    # NEW cell A: k=4, m=7, w=3, past Johnson (delta=0.5625 > dJ=0.5)
    # in-phase threshold ~12.82 bits -> need p > ~7250
    pA=find_prime_1modn(16, 8000)
    run_cell(16,4,7,pA,"NEW-A k4m7 (in-phase)")
    run_cell(16,4,7,97,"NEW-A control")
    # NEW cell B: k=3, m=6, w=3, past Johnson (delta=0.625 > dJ=0.567)
    pB=find_prime_1modn(16, 5000)
    run_cell(16,3,6,pB,"NEW-B k3m6 (in-phase)")
    run_cell(16,3,6,97,"NEW-B control")
    # the load-bearing carve-out: naive lemma is FALSE on raw lines
    blowup_demo()
