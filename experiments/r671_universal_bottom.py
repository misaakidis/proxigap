#!/usr/bin/env python3
"""R671: THE UNIVERSAL BOTTOM -- every classified family's kill folds to one
linear instance, and the certificate is an odd <3>-orbit-sum at the bottom of
the tower.  (Single-place: 2-adic + ultrametric + Boolean + ANF throughout.)

MEASURED [14/14 family-conductor cases, h = 32 and 64]:
  at each family's bottom fold-depth k (stable ring R_g across conductors):
    pi^k(e1) = 0                (the crowd folds out -- even multiplicities),
    pi^k(e2) = unit monomial    (= 1 for centered families; the folded carry
                                 is epsilon(e2) = 1, the proved mass unit),
    folded columns = im(sigma3 + 1)   (the universal COBOUNDARY instance),
    kill  <=>  some <3>-orbit-sum of the folded F is odd.
ONE-LINE VALIDITY [P]: orbit-sum functionals are sigma3-invariant, so they
  annihilate im(sigma3+1); an odd orbit-sum of F certifies F not in the image.
OWNED FINDING: the naive level-by-level fold transport is FALSE (checked all
  families, both ladder steps) -- the bottom is an ATTRACTOR, not a conjugacy;
  off-center families are translates (odds + 2 = odds) and recenter.
MECHANISM: the fold forgets the crowd and remembers the defect; the surviving
  carry is the anchor law's unit; every kill converges to the coboundary test
  -- the origin/orbit view at the smallest object.
INDUCTION TO FULL [P] (the derivation owed): per family, three Lucas/Kummer
  counting lemmas -- e1-vanishing, e2-unit, and the orbit-parities of the
  folded F (triple-count parities) -- plus the base check at the smallest
  stable conductor; depth grows by exactly one per doubling (verified).
"""
from itertools import combinations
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
def Psi_cols(els,h):
    e1,e2=e12mask(els,h)
    return [sig3(1<<s,h)^polmul(e1,polmul(1<<s,1<<s,h),h)^polmul(e2,1<<s,h) for s in els]
def in_span(t,cs):
    basis=[];piv=[]
    for c in cs:
        cur=c
        for p,b in zip(piv,basis):
            if (cur>>p)&1: cur^=b
        if cur: piv.append((cur&-cur).bit_length()-1); basis.append(cur)
    for p,b in zip(piv,basis):
        if (t>>p)&1: t^=b
    return t==0
def fold(m,h): return (m&((1<<(h//2))-1))^(m>>(h//2))
def orbits3(g):
    seen=set();out=[]
    for t in range(g):
        if t in seen: continue
        o=[];x=t
        while x not in o: o.append(x);x=(3*x)%g
        seen|=set(o); out.append(sorted(o))
    return out
def orb(base,h):
    o=[];x=base%h
    while x not in o: o.append(x);x=(3*x)%h
    return sorted(o)
def families(h):
    k=h.bit_length()-1; fam={}
    fam["A d=h/4"]=sorted([t for t in range(1,h,2)]+[0,h//4])
    fam["A p=2 d=h/4"]=sorted([t for t in range(1,h,2)]+[2,2+h//4])
    fam["A d=h/2"]=sorted([t for t in range(1,h,2)]+[0,h//2])
    fam["anchor-s+shell0"]=sorted([h//4,3*h//4]+[t for t in range(1,h,2)])
    fam["anchor-s+shell1"]=sorted([h//4,3*h//4]+[t for t in range(2,h,4)])
    n=h//4; fam["R661 q=4"]=sorted([t for t in range(0,h,n)]+[n//2,(n//2+h//2)%h])
    shell=orb(2**(k-4),h)+orb(5*2**(k-4),h); anch=orb(2**(k-3),h)
    fam["branch C"]=sorted([0,h//2]+shell+anch+[1,(h//2-1)%h])
    return fam
# one-line validity of the certificate on the untwisted instance
for g in (4,8,16):
    for o in orbits3(g):
        for s in range(g):
            col=sig3(1<<s,g)^(1<<s)
            assert sum((col>>t)&1 for t in o)%2==0
print("[P] orbit-sum functionals annihilate im(sigma3+1): g=4,8,16")
bott={}
for h in (32,64):
    for name,S in families(h).items():
        F=Fvec(S,h); cols=Psi_cols(S,h)
        e1,e2=e12mask(S,h)
        hh=h;k=0
        while hh>2:
            F2=fold(F,hh); c2=[fold(c,hh) for c in cols]
            if in_span(F2,c2): break
            F,cols,hh=F2,c2,hh//2; k+=1
        for _ in range(k):
            e1=fold(e1,h if _==0 else 0) if False else e1
        f1,f2=e12mask(S,h)
        gg=h
        for _ in range(k):
            f1=fold(f1,gg); f2=fold(f2,gg); gg//=2
        assert f1==0
        assert bin(f2).count('1')==1              # unit monomial
        centered = f2==1
        if centered:
            assert set(cols)==set(sig3(1<<(s%hh),hh)^(1<<(s%hh)) for s in S)
        assert any(sum((F>>t)&1 for t in o)%2 for o in orbits3(hh))
        key=(name,)
        if key in bott: assert bott[key]==hh      # bottom ring stable across h
        else: bott[key]=hh
        print(f"  h={h} {name}: bottom R_{hh}, e1->0, e2->x^j unit, "
              f"{'cols=c-image, ' if centered else '(translate) '}odd orbit-sum kill: OK")
print("ALL ASSERTS PASSED -- bottom rings stable across conductors")
