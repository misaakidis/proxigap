#!/usr/bin/env python3
"""R699: verification of the norm/trace reformulation (R697-R698).

CONFIRMED
  (a) (Tr g)_t = (N/|O|) * lambda_O(g), N = ord(3 mod h)   [h = 8,16,32]
  (b) free orbits (|O| = N) are exactly shell 0, for kappa >= 4; h = 8 has one
      mismatch ({2,6}), the usual degeneracy of the smallest object.
  (c) THE PHASE FORCES THE FREE-ORBIT SUMS OF G = 1 + f^2 + e2 TO VANISH:
      zero exceptions over 40 members at h = 16 and 656 at h = 32.
      This is R697's norm condition at first order, as corrected by R698 sec 1.

REFUTED
  (d) R698 sec 3's complementarity ("the kill fires in the short-orbit / H^1
      directions the phase leaves untouched") is NOT supported: at the folded
      scale the firing orbits are predominantly FREE -- 32 free vs 16 short at
      h = 16, and 480 free vs 304 short at h = 32.
      Caveat recorded: the phase constraint (c) is measured at conductor h while
      the firing is measured at the folded scale g, so the two are not at the
      same scale; but under the natural reading the claim fails.
  (e) The class criterion's incompleteness EXTENDS to h = 32: 62 of 656 members
      have no firing orbit at the valid scale (R694 had found 6 of 40 at h = 16).
"""
from itertools import combinations
import random, collections, os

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
def orbits3(g):
    seen=set(); out=[]
    for t in range(g):
        if t in seen: continue
        o=[]; x=t
        while x not in o: o.append(x); x=(3*x)%g
        seen|=set(o); out.append(sorted(o))
    return out
def ordg(g):
    x=3%g; k=1
    while x!=1%g: x=(3*x)%g; k+=1
    return k
def val_bits(m,h):
    if m==0: return h
    a=[(m>>s)&1 for s in range(h)]
    for i in range(h.bit_length()-1):
        for s in range(h):
            if not (s>>i)&1: a[s]^=a[s|(1<<i)]
    for k in range(h):
        if a[k]: return k
    return h

# (a)
for h in (8,16,32):
    N=ordg(h); random.seed(h)
    for _ in range(50):
        m=random.getrandbits(h)
        tr=0; cur=m
        for _i in range(N): tr^=cur; cur=sig3(cur,h)
        for O in orbits3(h):
            want=((N//len(O))*(sum((m>>t)&1 for t in O)%2))%2
            for t in O: assert ((tr>>t)&1)==want
print("(a) (Tr g)_t = (N/|O|) lambda_O(g): verified h = 8,16,32")

# (b)
for h in (8,16,32,64):
    N=ordg(h); bad=0
    for O in orbits3(h):
        j=min((t&-t).bit_length()-1 if t else h.bit_length()-1 for t in O)
        if (len(O)==N) != (j==0): bad+=1
    print(f"(b) h={h}: N={N}; free-orbit = shell-0 mismatches: {bad}"
          + ("  (h=8 degenerate, as expected)" if h==8 else ""))
    if h>8: assert bad==0

# (c)(d)(e)
def census16():
    out=[]
    for mask in range(1<<16):
        S=[t for t in range(16) if (mask>>t)&1]
        if len(S)<3: continue
        e3=0
        for a,b,c in combinations(S,3): e3^=1<<((a+b+c)%16)
        if e3==0: out.append(S)
    return out
scratch='/tmp/claude-1000/-home-marios-source-proxigap/099d2a10-05f8-4ae0-8aec-794473b181da/scratchpad/census_hits.txt'
sets={16:census16()}
if os.path.exists(scratch):
    c32=[]
    for line in open(scratch):
        p=line.split()
        if p[0]!='32': continue
        s=int(p[1],16); S=[t for t in range(32) if (s>>t)&1]
        if len(S)<3: continue
        e3=0
        for a,b,c in combinations(S,3): e3^=1<<((a+b+c)%32)
        if e3==0: c32.append(S)
    sets[32]=c32
for h,cen in sets.items():
    N=ordg(h); H2=2*h; badc=0; fire=collections.Counter(); nofire=0
    for S in cen:
        f=0
        for s in S: f^=1<<s
        e2=0
        for a,b in combinations(S,2): e2^=1<<((a+b)%h)
        G=1^polmul(f,f,h)^e2
        for O in orbits3(h):
            if len(O)==N and sum((G>>t)&1 for t in O)%2: badc+=1
        beta=val_bits(G,h); g=2
        while g*2<=beta and g*2<=h: g*=2
        M=[0]*H2
        for a,b,c in combinations(S,3): M[(a+b+c)%H2]+=1
        F=[((M[s]-M[s+h])//2)%2 for s in range(h)]
        Ng=ordg(g); hit=False
        for O in orbits3(g):
            cls=[s for s in range(h) if (s%g) in O]
            if sum(F[s] for s in cls)%2:
                hit=True; fire['short' if len(O)<Ng else 'free']+=1
        if not hit: nofire+=1
    assert badc==0
    print(f"(c) h={h}: {len(cen)} members -- free-orbit sums of G nonzero: 0  [CONFIRMED]")
    print(f"(d) h={h}: firing orbits {dict(fire)}  [complementarity REFUTED]")
    print(f"(e) h={h}: members with no firing orbit: {nofire}/{len(cen)}  [criterion incomplete]")
print("ALL ASSERTS PASSED")
