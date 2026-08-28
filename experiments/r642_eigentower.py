# R642 -- THE EIGENSET TOWER: the lambda-frame, the complete defect-eigenset classification
#         at m <= 32, pure-lift rigidity, and safety kills at conductor 128.
#
#  THE FRAME [P]: work in the truncated unit group Lambda_3 = (1 + T A[T])/T^4 with
#  F_S(T) = prod (1 + x^s T).  Multiplicative; complement = division by F_full; the parity
#  split is ONE law F_X(T) = sF_P(T) * sF_Q(x T) (s = coefficient Frobenius) whose T-coefficients
#  are R639/R640's systems; canonical filtration coordinates (e1, e2, e3 + e1 e2) turn Girard
#  into: the T^3-coordinate IS the defect D(f) = sig3(f) + f^3.  [verified 500/500]
#
#  THE LOCUS: defect-eigensets  D(f) = x^c f  with  e2(Y) = 0, i.e.
#      F_Y = (1 + fT) * V3([x^c](1 + fT))   -- elementary times twisted 3-Verschiebung.
#  These are the recursion base of the delta-odd pair-sibling family (R641).
#
#  THE CLASSIFICATION [exhaustive m <= 32]:
#    m = 8: none.  m = 16: 16 = 2 classes x 8 translations, size 12, complements
#    {0,8} u {+-2} and {0,8} u {+-6}.  m = 32: 32 = 2 x 16, size 12, v(f) = 8, and EVERY
#    solution is a pure parity lift 2Z or 2Z+1 of a conductor-16 solution (twist halving
#    c -> c/2 resp. c -> (c-2)/2).  CONSTANT SIZE 12: the sporadic family never grows.
#
#  THE SPLIT THEOREM [P, verified on all solutions]: e2(Y) = 0 splits into
#      e2(P) = y e2(Q)   and   p q = 0,
#  under which the eigen-property descends EXACTLY: D(p) = y^{c/2} p, D(q) = y^{c/2 - 1} q
#  (the e2-terms cancel against the tied carry).  Pure lifts are eigensets [P]; the converse
#  (no mixed eigensets, m >= 32) is measured, open in general.
#
#  SAFETY: the 32 lifts give 32 sporadic both-proper collisions at h = 128; ALL KILLED mod 4.
#
#  Run: rustc -O r642_ysweep.rs -o r642_ysweep && ./r642_ysweep > y_hits.txt
#       python3 r642_eigentower.py [y_hits.txt]
from itertools import combinations
import random, sys, os

def rot(a,k,H):
    k%=H
    return ((a<<k)|(a>>(H-k)))&((1<<H)-1) if k else a
def mul(a,b,H):
    o=0
    for i in range(H):
        if (a>>i)&1: o^=rot(b,i,H)
    return o
def e2m(S,H):
    e=0
    for x,y in combinations(S,2): e^=1<<((x+y)%H)
    return e
def e3m(S,H):
    e=0
    for T in combinations(S,3): e^=1<<(sum(T)%H)
    return e
def indm(S,H):
    f=0
    for s in S: f^=1<<s
    return f
def sup(f,H): return [s for s in range(H) if (f>>s)&1]
def D(f,H):
    o=0
    for i in range(H):
        if (f>>i)&1: o^=1<<((3*i)%H)
    return o^mul(mul(f,f,H),f,H)

# (a) canonical coordinate = defect
random.seed(4)
for _ in range(500):
    S=random.sample(range(32),random.randint(1,10))
    assert (e3m(S,32)^mul(indm(S,32),e2m(S,32),32))==D(indm(S,32),32)
print("(a) canonical T^3-coordinate e3+e1e2 = D(f): 500/500")

# (b) full twist sweeps at m = 8, 16
def eigensets(m):
    out=[]
    for f in range(1,(1<<m)-1):
        S=sup(f,m)
        if e2m(S,m)==0:
            df=D(f,m)
            for c in range(m):
                if df==rot(f,c,m): out.append((c,f))
    return out
e8=eigensets(8); e16=eigensets(16)
print(f"(b) eigensets: m=8: {len(e8)};  m=16: {len(e16)} (sizes {sorted(set(bin(f).count('1') for _,f in e16))})")
comps=set()
for c,f in e16:
    comp=frozenset(range(16))-frozenset(sup(f,16))
    b=min(comp)
    comps.add(tuple(sorted((x-b)%16 for x in comp)))
print(f"    base complements (translated to 0): {sorted(comps)}")

# (c) m = 32: pure-lift rigidity
path=sys.argv[1] if len(sys.argv)>1 else 'y_hits.txt'
if not os.path.exists(path):
    print(f"[skip m=32/h=128: no {path}]"); sys.exit(0)
hits=[]
for line in open(path):
    c,f=line.split(); hits.append((int(c),int(f,16)))
assert len(hits)==32
e16set={}
for c,f in e16: e16set.setdefault(f,set()).add(c)
npure=0
for c,f in hits:
    S=sup(f,32)
    assert len(S)==12
    if all(s%2==0 for s in S):
        z=indm([s//2 for s in S],16); assert (c//2)%16 in e16set[z]; npure+=1
    elif all(s%2==1 for s in S):
        z=indm([(s-1)//2 for s in S],16); assert ((c-2)//2)%16 in e16set[z]; npure+=1
print(f"(c) m=32: all {npure}/32 are pure parity lifts of conductor-16 eigensets (twist halving OK)")

# (d) split theorem on all m=32 solutions
for c,f in hits:
    S=sup(f,32); m=32; g=16
    P=[s//2 for s in S if s%2==0]; Q=[(s-1)//2 for s in S if s%2==1]
    p,q=indm(P,g),indm(Q,g)
    assert (e2m(P,g)^rot(e2m(Q,g),1,g))==0 and mul(p,q,g)==0
    if p: assert D(p,g)==rot(p,(c//2)%g,g)
    if q: assert D(q,g)==rot(q,(c//2-1)%g,g)
print("(d) split theorem (e2P = y e2Q, pq = 0, eigen-descent): OK on all 32")

# (e) h = 128 kill
def E_mod4(S,H):
    cc=[0]*H
    for T in combinations(S,3):
        e=sum(T)%(2*H)
        if e<H: cc[e]=(cc[e]+1)%4
        else: cc[e-H]=(cc[e-H]-1)%4
    return cc
def kill(S,H):
    f=indm(S,H); e2=e2m(S,H); cc=E_mod4(S,H)
    assert all(x%2==0 for x in cc)
    tgt=0
    for r,x in enumerate(cc):
        if (x//2)%2: tgt^=1<<r
    basis=[]
    for s in S:
        r=rot(e2,s,H)^rot(f,2*s,H)^(1<<((3*s)%H))
        for b in basis: r=min(r,r^b)
        if r: basis.append(r); basis.sort(reverse=True)
    t=tgt
    for b in basis: t=min(t,t^b)
    return t!=0
H=128; nk=0
for c,f in hits:
    delta=(2*c+1)%64
    A=[(2*s+1)%64 for s in sup(f,32)]
    S=sorted([2*s for s in A]+[1,(2*delta+1)%128])
    assert e3m(S,H)==0
    nk+=kill(S,H)
print(f"(e) h=128 sporadic collisions from the tower: 32, KILLED mod 4: {nk}/32")
