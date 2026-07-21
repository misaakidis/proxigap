#!/usr/bin/env python3
"""
Part (e): can rank-reduction-style collectivisation run on top of the heights machinery?

Yuan-Zhu's rank reduction is COLLECTIVE: a witness matrix over many list elements shares
column space, and the shared low-rank structure is what converts K explanations into
'K points on ONE line'. The programme question wants a collective factor log n over
per-pair heights.

Its fuel is a SMALL shared column space (low-weight witnesses -> low rank). Test whether
block-free fibre members provide that fuel, or whether their shared span is generically full.

For a fibre F = {M_1,...,M_L} with E_w(M_i)=z:
  - difference vectors f_i = 1_{M_i} - 1_{M_1} all lie in C_w (dim n-w).
  - rank r of span{f_2,...,f_L}. Rank reduction buys a factor only if r << L-1 (real sharing)
    AND the shared structure is low-weight (a codeword c_t of weight >= d to pigeonhole).

We measure, on the SMALLEST fibres that actually have L>=3 (small p gas):
  (1) rank of the block-free difference span vs L-1 (collapse?),
  (2) rank when full-block (condensate) members are INCLUDED (should collapse ~B),
  (3) the toy 3-member norm test: for a triple, |N(f_12)|,|N(f_13)|,|N(f_23)| where
      N = prod over primitive char-0 roots; f_23 = f_13 - f_12 lives in rank-2 span.
      Are the 3 norms independent (product ~ each ~(2k)^{n/4}) or constrained below that?
"""
import itertools
import numpy as np
import sympy
from sympy import Poly, symbols, cyclotomic_poly, resultant, ZZ

def band(n,count):
    ps=[];x=n+1
    while len(ps)<count:
        if x%n==1 and sympy.isprime(x): ps.append(x)
        x+=1
    return ps

def mu_n(n,p):
    g=pow(sympy.primitive_root(p),(p-1)//n,p)
    return [pow(g,i,p) for i in range(n)]

def rank_Fp(vecs,p):
    if not vecs: return 0
    A=[[int(x)%p for x in v] for v in vecs]; rows=len(A); ncol=len(A[0]); r=0
    for c in range(ncol):
        piv=None
        for i in range(r,rows):
            if A[i][c]%p!=0: piv=i;break
        if piv is None: continue
        A[r],A[piv]=A[piv],A[r]
        inv=pow(A[r][c],p-2,p); A[r]=[(x*inv)%p for x in A[r]]
        for i in range(rows):
            if i!=r and A[i][c]%p!=0:
                f=A[i][c]; A[i]=[(A[i][k]-f*A[r][k])%p for k in range(ncol)]
        r+=1
        if r==rows: break
    return r

def has_full_block(supp_set, n, d0):
    """does subset (as index set in exponent order) contain a full mu_d0-coset?"""
    B=n//d0
    for a in range(B):
        coset={a+B*t for t in range(d0)}
        if coset<=supp_set: return True
    return False

def find_fibres(n,w,p,m,d0,zzero=True):
    """enumerate m-subsets, group by E_w value; return fibres with >=3 members, split block/blockfree."""
    al=mu_n(n,p)
    from collections import defaultdict
    fib=defaultdict(list)
    for supp in itertools.combinations(range(n),m):
        z=tuple(sum(pow(al[i],j,p) for i in supp)%p for j in range(1,w+1))
        fib[z].append(supp)
    out=[]
    for z,members in fib.items():
        if len(members)>=3:
            out.append((z,members))
    return al,out

def norm_diff(supp1,supp2,n):
    """char-0 norm |Res(f_D, Phi_n)| for f_D=1_{S1}-1_{S2} on the primitive n-th roots.
       Use resultant with cyclotomic_poly(n)."""
    X=symbols('X')
    coeffs=[0]*n
    for i in supp1: coeffs[i]+=1
    for i in supp2: coeffs[i]-=1
    # build poly sum coeffs[i] X^i
    fD=Poly(list(reversed(coeffs)),X,domain=ZZ)
    Phi=Poly(cyclotomic_poly(n,X),X,domain=ZZ)
    try:
        R=resultant(fD.as_expr(),Phi.as_expr(),X)
        return abs(int(R))
    except Exception as e:
        return None

print("="*80)
print("COLLECTIVE-RANK TOY (part e): shared span of fibre-member differences")
print("="*80)
for (n,w,m) in [(16,3,6),(16,3,8),(16,4,8)]:
    d0=1
    while d0<=w: d0*=2
    b=band(n,4); p=b[0]
    print(f"\n### n={n}, w={w}, m={m}, d0={d0}, B={n//d0}; p_min={p} (band {b})")
    al,fibres=find_fibres(n,w,p,m,d0)
    # classify members block-free vs block
    nbf=0; nblk=0
    big=[]
    for z,members in fibres:
        bf=[s for s in members if not has_full_block(set(s),n,d0)]
        blk=[s for s in members if has_full_block(set(s),n,d0)]
        nbf+=len(bf); nblk+=len(blk)
        if len(members)>=3: big.append((z,members,bf,blk))
    print(f"  #fibres(>=3 members)={len(fibres)}; total block-free members={nbf}, block members={nblk}")
    # examine largest fibres: rank of difference span, split
    big.sort(key=lambda t:-len(t[1]))
    for z,members,bf,blk in big[:4]:
        L=len(members)
        # full difference span rank
        m0=members[0]
        def vec(s):
            v=[0]*n
            for i in s: v[i]=1
            return v
        diffs_all=[[a-b for a,b in zip(vec(s),vec(m0))] for s in members[1:]]
        r_all=rank_Fp(diffs_all,p)
        # block-free-only rank
        r_bf=None
        if len(bf)>=2:
            b0=bf[0]
            dbf=[[a-b for a,b in zip(vec(s),vec(b0))] for s in bf[1:]]
            r_bf=rank_Fp(dbf,p)
        print(f"  fibre z={z}: L={L} (bf={len(bf)},blk={len(blk)}); "
              f"full diff-span rank={r_all} (vs L-1={L-1}); "
              f"block-free diff-span rank={r_bf} (vs {len(bf)-1 if bf else 0})")
    # 3-member norm toy on a block-free triple if any
    for z,members,bf,blk in big:
        if len(bf)>=3:
            t=bf[:3]
            N12=norm_diff(t[0],t[1],n); N13=norm_diff(t[0],t[2],n); N23=norm_diff(t[1],t[2],n)
            k=2*m
            import math
            bound=(2*k)**(n/4)
            print(f"  3-member block-free norm toy (z={z}): "
                  f"|N12|={N12}, |N13|={N13}, |N23|={N23}; per-pair arch bound (2k)^(n/4)={bound:.3g}")
            print(f"      log ratios to bound: {math.log(N12+1)/math.log(bound):.2f}, "
                  f"{math.log(N13+1)/math.log(bound):.2f}, {math.log(N23+1)/math.log(bound):.2f}"
                  f"  (independent per-pair budgets would each be usable near 1)")
            break
