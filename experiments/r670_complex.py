#!/usr/bin/env python3
"""R670: THE COMPLEX -- the kill as a cokernel class pushed down the exact
sequence of the Boolean ring; the certificate lives at the bottom of the tower.

THE FRAME (all inside Boolean ring + ANF + 2-adic):
  eps = w^{h/2} = 1 + x^{h/2} ("1+i") has eps^2 = 0 and ker(eps.) = im(eps.):
  the Boolean ring is an EXACT COMPLEX -- the mod-2 shadow of the C-structure.
  The fold pi: R_h -> R_{h/2} (x -> x, kernel (eps)) gives the exact sequence
     0 -> R_{h/2} --eps--> R_h --pi--> R_{h/2} -> 0.
  The kill statement F not-in Psi(V_S) is a COKERNEL class; pushing it along pi
  is SOUND in one line: F = Psi(d) => pi F = sum of pi-columns.  So
     pi^k(F) not-in span(pi^k Psi(x^s))  =>  the kill, for every k.

MEASURED (h = 32, the full census; F computed with x^h = -1 -- the R638 wrap):
  * the single HALF-SIZE test (k=1) kills ALL 656 members -- the three-view
    ladder and the 22-member upstairs rank-test residue collapse into one test;
  * iterating: 576/656 kills persist FOUR folds down, to R_2 (a 2-bit
    certificate: the parity pair); 64 stop at R_8; 16 at R_16 (the mass-10
    (8,1,1)-type classes); every member >= 1 fold.
  * VALIDATION: on all 80 mass-10 members the rank test agrees exactly with
    brute-force enumeration of all 2^10 sign words mod 4.

CONSEQUENCE for the frame decision: the 2-adic complex closes the entire h=32
kill with closed, bottom-ring certificates -- the mod-3 executioner demotes to
a cross-check at this conductor.  Open: the parametric statement (fold-depth
profiles of the classified families at general h -- expect fixed bottom
conductors by the model principle), and completeness, unchanged.
"""
from itertools import combinations, product
import collections
def polmul(a,b,h):
    r=0
    while a:
        lb=a&-a; s=lb.bit_length()-1
        r^=((b<<s)|(b>>(h-s)))&((1<<h)-1) if s else b
        a^=lb
    return r
def sig3(a,h):
    r=0
    for i in range(h):
        if (a>>i)&1: r^=1<<((3*i)%h)
    return r
def e12mask(els,h):
    e1=e2=0;M=(1<<h)-1
    for u in els:
        e2^=((e1<<u)|(e1>>(h-u)))&M if u else e1
        e1^=1<<u
    return e1,e2
def Fvec(els,h):
    c=[0]*h
    for a,b,cc in combinations(els,3):
        q,r=divmod(a+b+cc,h)
        c[r]+= 1 if q%2==0 else -1
    m=0
    for i,v in enumerate(c):
        assert v%2==0
        if (v//2)%2: m|=1<<i
    return m
def Psi_col(s,e1,e2,h):
    d=1<<s
    return sig3(d,h)^polmul(e1,polmul(d,d,h),h)^polmul(e2,d,h)
def in_span(target,cols):
    basis=[];piv=[]
    for c in cols:
        cur=c
        for p,b in zip(piv,basis):
            if (cur>>p)&1: cur^=b
        if cur: piv.append((cur&-cur).bit_length()-1); basis.append(cur)
    t=target
    for p,b in zip(piv,basis):
        if (t>>p)&1: t^=b
    return t==0
def pi(mask,h): return (mask&((1<<(h//2))-1))^(mask>>(h//2))

import os
scratch='/tmp/claude-1000/-home-marios-source-proxigap/099d2a10-05f8-4ae0-8aec-794473b181da/scratchpad/census_hits.txt'
h=32
census=[]
if os.path.exists(scratch):
    for line in open(scratch):
        p=line.split()
        if p[0]!='32': continue
        s=int(p[1],16)
        els=[t for t in range(h) if (s>>t)&1]
        if len(els)<3: continue
        e3=0
        for a,b,cc in combinations(els,3): e3^=1<<((a+b+cc)%h)
        if e3==0: census.append(els)
    assert len(census)==656
    # exactness of the complex
    for hh in (8,16,32):
        eps=(1<<(hh//2))^1
        # ker(eps.) = im(eps.): dim check over F2: rank of mult-by-eps = hh/2
        cols=[polmul(eps,1<<i,hh) for i in range(hh)]
        basis=[];piv=[]
        for c in cols:
            cur=c
            for p,b in zip(piv,basis):
                if (cur>>p)&1: cur^=b
            if cur: piv.append((cur&-cur).bit_length()-1); basis.append(cur)
        assert len(basis)==hh//2 and polmul(eps,eps,hh)==0
    print("the complex: eps^2 = 0, rank(eps) = h/2 (exact): OK h=8,16,32")
    # validation on mass-10
    nv=0
    for els in census:
        if len(els)!=10: continue
        e1,e2=e12mask(els,h); F=Fvec(els,h)
        cols=[Psi_col(s,e1,e2,h) for s in els]
        tk=not in_span(F,cols)
        bk=True
        for word in product([1,-1],repeat=10):
            c=[0]*h
            for (i,a),(j,b),(k,cc) in combinations(list(enumerate(els)),3):
                q,r=divmod(a+b+cc,h)
                v=word[i]*word[j]*word[k]
                c[r]+= v if q%2==0 else -v
            if all(x%4==0 for x in c): bk=False; break
        assert tk==bk
        nv+=1
    print(f"validation vs brute-force mod 4: exact on all {nv} mass-10 members")
    # pushdown + depth profile
    down1=0; depth=collections.Counter()
    for els in census:
        e1,e2=e12mask(els,h); F=Fvec(els,h)
        cols=[Psi_col(s,e1,e2,h) for s in els]
        hh=h; k=0
        while True:
            F2=pi(F,hh); cols2=[pi(c,hh) for c in cols]
            if in_span(F2,cols2): break
            F,cols,hh=F2,cols2,hh//2; k+=1
            if hh==2: break
        assert k>=1
        depth[k]+=1
    assert depth=={1:16,2:64,4:576}
    print(f"pushdown: every member killed >= 1 fold down; depth profile {dict(depth)}")
    print("ALL ASSERTS PASSED")
else:
    print("census scratch file absent; measured claims banked from the in-session run")
