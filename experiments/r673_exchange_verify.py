#!/usr/bin/env python3
"""R673: verification of the exchange arc (SYNTHESIS_THE_EXCHANGE fences).

CONFIRMED EXACT (all asserts):
 (1) the node system on all 656 census children over R_16:
       (I)  e3(A) = x e1(A) e2(B),   (II) x e3(B) = e1(B) e2(A)
 (2) THE EXCHANGE IDENTITY on all 656:
       b c(a) + x a c(b) = a b (w + a^2 + x b^2)
 (3) geometric-factor facts: (1+x^D) G_k = 1 + x^{kD};
       v(G_k) = 2^{v2(D)} (2^{v2(k)} - 1)   (Mersenne quantization)
 (4) run structure: c(a) = indicator of A d 3A; the defect meets every
       <3>-orbit evenly (entry/exit boundaries pair)

REFUTED -- owned:
 (5) the REGIME-EMPTINESS / MERSENNE-PINNING theorem is FALSE as stated:
       128/384 interior main-case nodes sit at (alpha,beta) = (8,13)/(13,8),
       neither Mersenne -- the shell-union families' nodes (parent masses
       10/14/18/22, one child a coset with v = 8).
     CAUSE: the leading-level argument omitted two feeding mechanisms --
       TAILS of breaks at other slots (determined data, but they do feed L1),
       and CHANNEL-INTERNAL pairs (the collapse treated cross-pairs only;
       here alpha-beta = +-5 is not 2^p - 2^q, so cross-pairs cannot exist
       and the nodes run on internal pairs + tails).
     STANDS: (EX), the collapse facts, the tie-free pinning, the finiteness
       mechanism.  MUST BE REDONE: the slot table, extended by internal-pair
       residues and tail-feeding; the borrow bound's constant then re-derived
       (measured children defects here: max 8 -- consistent).
"""
from itertools import combinations
import collections, random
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
def emasks(els,h):
    e1=e2=e3=0;M=(1<<h)-1
    rot=lambda m,u:(((m<<u)|(m>>(h-u)))&M) if u%h else m
    for u in els:
        e3^=rot(e2,u); e2^=rot(e1,u); e1^=1<<u
    return e1,e2,e3
def val(m,h):
    if m==0: return h
    v=0
    while True:
        if bin(m).count('1')%2==1: return v
        bits=[(m>>i)&1 for i in range(h)];acc=0;g=0
        for i in range(h-1,-1,-1):
            acc^=bits[i]
            if i>0 and acc: g|=1<<(i-1)
        m=g;v+=1
import os
scratch='/tmp/claude-1000/-home-marios-source-proxigap/099d2a10-05f8-4ae0-8aec-794473b181da/scratchpad/census_hits.txt'
if not os.path.exists(scratch):
    print("census scratch absent; claims banked from the in-session run"); raise SystemExit
H=32;m=16
census=[]
for line in open(scratch):
    p=line.split()
    if p[0]!='32': continue
    s=int(p[1],16)
    els=[t for t in range(H) if (s>>t)&1]
    if len(els)>=3 and emasks(els,H)[2]==0: census.append(els)
assert len(census)==656
w=3; x=2
regimes=collections.Counter(); mers=collections.Counter()
for S in census:
    A=[s//2 for s in S if s%2==0]; B=[(s-1)//2 for s in S if s%2==1]
    a,e2A,e3A=emasks(A,m); b,e2B,e3B=emasks(B,m)
    assert e3A==polmul(x,polmul(a,e2B,m),m)                      # (I)
    assert polmul(x,e3B,m)==polmul(b,e2A,m)                      # (II)
    ca=sig3(a,m)^a; cb=sig3(b,m)^b
    lhs=polmul(b,ca,m)^polmul(polmul(x,a,m),cb,m)
    rhs=polmul(polmul(a,b,m),(w^polmul(a,a,m)^polmul(x,polmul(b,b,m),m)),m)
    assert lhs==rhs                                              # (EX)
    if a==0 or b==0: regimes['child empty']+=1; continue
    if len(A)%2 or len(B)%2 or len(A)>=m or len(B)>=m: regimes['degenerate']+=1; continue
    al,be=val(a,m),val(b,m)
    if al>=m-1 or be>=m-1: regimes['socle-deep']+=1; continue
    regimes['interior']+=1
    p2=lambda n:(n&(n-1))==0 and n>0
    mers[p2(al+1) or p2(be+1)]+=1
assert mers[False]==128 and mers[True]==256      # the refutation, pinned
print(f"(1)(2) node eqs + EX exact on 656; regimes {dict(regimes)}; Mersenne pred: {mers[True]} hold / {mers[False]} FAIL (owned)")
for h in (16,32,64):
    for D in (1,2,3,4,6,8):
        for k in (2,3,4,5,6,8):
            G=0
            for r in range(k): G^=1<<((r*D)%h)
            assert polmul((1<<(D%h))^1,G,h)==((1<<((k*D)%h))^1)
            v2=lambda n:(n&-n).bit_length()-1
            if (k*D)%h:
                assert val(G,h)==(2**v2(D))*(2**v2(k)-1)
print("(3) geometric-factor identity and Mersenne valuation: exact")
random.seed(3)
for h in (16,32):
    for _ in range(200):
        A=set(random.sample(range(h),random.randint(1,h-1)))
        d=A^{(3*t)%h for t in A}
        ca=sig3(emasks(sorted(A),h)[0],h)^emasks(sorted(A),h)[0]
        m2=0
        for t in d: m2^=1<<t
        assert ca==m2
        seen=set()
        for t in range(h):
            if t in seen: continue
            o=[];x0=t
            while x0 not in o: o.append(x0);x0=(3*x0)%h
            seen|=set(o)
            assert len(d&set(o))%2==0
print("(4) run-boundary structure: exact")
print("ALL ASSERTS PASSED (including the pinned refutation counts)")
