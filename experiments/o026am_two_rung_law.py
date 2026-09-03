"""O026am -- THE ANTIPODAL LAW AS A TWO-RUNG THEOREM: the odd part at the first odd rung is a single pair.

Setting.  v = 2^J = v(e1(S)).  At rung 2v the odd classes of S mod 2v form fibres R u (R+v) over a unit set R c Z/v (|R| odd);
the antipodal law says |R| = 1.  At rung 4v the odd classes are a SECTION of those fibres (the core C, |C| = 2|R|) plus fibres
at scale 2v over a representative set qbar c Z/2v, and the bit-1 classes fold to bbar.  Writing z = qbar + bbar, the rung-4v
law e3(A4) = e1(A4) F(e1(B4)) splits (§42 expansion) into
     (fold)   F(z) c1bar = c3bar,
     (carry)  sigma3(qbar) + qbar (F(z) + c2bar) + c3bar + wrap(c1 F(z~)) + wrap(c3) = 0,   LINEAR in qbar,
because the two wrap(c1 F(q~)) terms cancel and c(qbar) + qbar F(bbar) = sigma3(qbar) + qbar F(z).  So for each R (up to
translation), each section, and each z from the fold equation, the rung-4v law is one F2-linear solve.
RESULT [M]: v = 4 (rungs 8 -> 16): every |R| = 1 configuration has solutions, none of the 192 (R, section) configurations with
|R| = 3 has any -- in agreement with the brute force over all 33,554,432 rung-16 multiplicity patterns (solutions only at
|R| = 1).  v = 8 (rungs 16 -> 32), |R| = 3: see the printed line (run with arguments 8 1 3).
Run: python3 experiments/o026am_two_rung_law.py [v] [sizes...]      (default: 4 1 3, a few seconds; 8 1 3 takes ~hours)"""
import sys, itertools, time; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import pmul, sig, dig, wpow
from o026_radial_escape import superset_zeta
from collections import Counter
import numpy as np
def ek(S,k,n):
    r=0
    for c in itertools.combinations(S,k): r^=1<<(sum(c)%n)
    return r
def comps(u,n): return (u&((1<<n)-1))^(u>>n), u>>n
def frob_up(f,n):
    r=0
    for t in range(n):
        if f>>t&1: r^=1<<(2*t)
    return r
def solve_linear(cols, target, n):
    """count q in R_n (bitmask) with sum_t q_t cols[t] = target over F2; returns number of solutions (0 or 2^k)."""
    # gaussian elimination on n x n over F2 with augmented target
    rows=[(cols[t], 1<<t) for t in range(n)]  # column vectors
    # build matrix M with M q = target: M[:,t] = cols[t]; solve via row reduction on the transpose trick: use bitmask columns
    piv={}; 
    for col,tag in rows:
        x=col
        while x:
            d=(x&-x).bit_length()-1
            if d in piv: x^=piv[d]
            else: piv[d]=x; break
    x=target
    while x:
        d=(x&-x).bit_length()-1
        if d in piv: x^=piv[d]
        else: return 0
    return 1<<(n-len(piv))
def two_rung_count(v, R, eps_bits):
    """rung 2v: odd classes R u (R+v) in Z/2v; rung 4v: odd classes = section of those (eps chooses u or u+2v) plus fibres over qbar.
    Returns the number of (z, qbar) solutions of the rung-4v law e3(A4) = e1(A4) F(e1(B4)), B4-fold = qbar + z."""
    n=2*v; h=4*v
    A2=sorted(set(R)|{r+v for r in R})
    C=[u + (n if eps_bits>>i&1 else 0) for i,u in enumerate(A2)]        # the section (core) in Z/4v
    c1,c2,c3=ek(C,1,h),ek(C,2,h),ek(C,3,h); c1b,c2b,c3b=comps(c1,n)[0],comps(c2,n)[0],comps(c3,n)[0]
    total=0; zs=0
    # fold equation F(z) c1bar = c3bar pins z mod w^{(n - v(c1bar))/2}: enumerate by digit lifting on z
    W=[wpow(k,n) for k in range(n)]; zlist=[]
    def ext(z,K):
        if K==n: zlist.append(z); return
        for b in (0,1):
            g=z^(W[K] if b else 0)
            fold=pmul(sig(g,2,n),c1b,n)^c3b
            if any(dig(fold,n)[:min(n,2*K+2)]): continue
            ext(g,K+1)
    ext(0,0)
    for z in zlist:
        if pmul(sig(z,2,n),c1b,n)!=c3b: continue
        zs+=1
        const = c3b ^ comps(pmul(c1, frob_up(z,n), h), n)[1] ^ comps(c3,n)[1]   # c3bar + wrap(c1 F(z~)) + wrap(c3)
        coef = sig(z,2,n) ^ c2b                                              # F(z) + c2bar
        cols=[sig(1<<t,3,n) ^ pmul(1<<t, coef, n) for t in range(n)]         # linear map q -> sigma3(q) + q coef
        total += solve_linear(cols, const, n)
    return zs, total
import sys as _s
PS=[int(a) for a in _s.argv[2:]] or [1,3]
for v in (int(_s.argv[1]) if len(_s.argv)>1 else 4,):
    t0=time.time(); res=Counter(); seen=set()
    for p in PS:
        for R in itertools.combinations(range(v), p):
            # translation symmetry: normalise R so that min(R) = 0
            Rn=tuple(sorted((r-R[0])%v for r in R))
            if Rn in seen: continue
            seen.add(Rn)
            for eps in range(1<<(2*p)):
                zs,tot=two_rung_count(v, list(Rn), eps)
                res[(p, 'has solutions' if tot else 'none')]+=1
    print(f"v={v} (rungs {2*v} -> {4*v}): (|R|, whether some (section, z, qbar) satisfies the rung-{4*v} law) over all R up to translation and all sections: {dict(sorted(res.items()))}   {time.time()-t0:.0f}s", flush=True)
    if v == 4 and PS == [1, 3]:
        assert res[(1, 'has solutions')] == 4 and res[(3, 'none')] == 192 and (3, 'has solutions') not in res
        print("v=4: the antipodal law |R| = 1 is forced by the rung-8 and rung-16 laws alone")
print("all assertions passed")
