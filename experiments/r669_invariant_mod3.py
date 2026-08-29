#!/usr/bin/env python3
"""R669: invariant-stratum data at p=3 (executioner-agnostic bookkeeping).

(1) [P] THE CUBING-CARRY IDENTITY, exact over Z[x]/(x^h+1):
      2 e3 = W + p3 - p1 p2,   W = (p1^3 - p3)/3  (the carry of cubing) --
    the p=3 sibling of f^2 = f(x^2) + 2 e2 at p=2; so e3 mod 3 is the second
    Witt digit at 3 and the mod-3 phase is a carry-matching statement.
(2) [P] THE p2-COLLAPSE: for any <3>-orbit union,
      p2(S) = (z-g) + (aJ-bJ)(x^{h/4}+x^{3h/4})  exactly over Z
    (every orbit closed under +h/2 cancels through the wrap x^h = -1);
    the anchor law (z=g; aJ=bJ for anchors s/m) forces p2 = 0.
    Corollary for anchors s/m:  2 e3 = W + p3 exactly, and
      e3 = 0 mod 3  <=>  p1^3 = -2 p3 (mod 9)  -- a Witt-2 unit equation.
(3) [M] h=16, exhaustive: every orbit-union support x every sign word
    (325,104 pairs): ZERO mod-3 collisions on the invariant stratum.
    (h=32 masses <= 22: killed, R649's banked sweep; cap-26 sweep in flight.)
"""
import random
from itertools import product
def zmul(a,b,h):
    r=[0]*h
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj:
                    q,rr=divmod(i+j,h)
                    r[rr]+= ai*bj if q%2==0 else -ai*bj
    return r
zadd=lambda a,b:[x+y for x,y in zip(a,b)]
def orb(base,h):
    o=[];x=base%h
    while x not in o: o.append(x);x=(3*x)%h
    return sorted(o)
def orbits_canon(h):
    k=h.bit_length()-1
    out=[("z",(0,)),("g",(h//2,)),("s",tuple(sorted((h//4,3*h//4))))]
    for j in range(k-3,-1,-1):
        out.append((f"A{j}",tuple(orb(2**j,h)))); out.append((f"B{j}",tuple(orb(5*2**j,h))))
    return out
def efuncs(sup,word,h):
    e1=[0]*h; e2=[0]*h; e3=[0]*h
    for t,dd in zip(sup,word):
        mono=[0]*h; mono[t]=dd
        e3=zadd(e3,zmul(e2,mono,h)); e2=zadd(e2,zmul(e1,mono,h)); e1=zadd(e1,mono)
    return e1,e2,e3
def psums(sup,word,h):
    ps=[]
    for mult in (1,2,3):
        v=[0]*h
        for t,dd in zip(sup,word):
            q,rr=divmod(mult*t,h); v[rr]+= dd**mult if q%2==0 else -(dd**mult)
        ps.append(v)
    return ps
for h in (8,16,32):
    random.seed(h)
    for _ in range(40):
        sup=random.sample(range(h),random.randint(3,h))
        word=[random.choice([1,-1]) for _ in sup]
        p1,p2,p3=psums(sup,word,h); _,_,e3=efuncs(sup,word,h)
        cube=zmul(zmul(p1,p1,h),p1,h)
        W=[(c-s)//3 for c,s in zip(cube,p3)]
        assert all((c-s)%3==0 for c,s in zip(cube,p3))
        assert [2*v for v in e3]==zadd(zadd(W,p3),[-v for v in zmul(p1,p2,h)])
print("(1) cubing-carry identity exact over Z: h=8,16,32")
for h in (16,32,64):
    k=h.bit_length()-1; orbs=orbits_canon(h)
    for r in range(1<<len(orbs)):
        sel={orbs[i][0] for i in range(len(orbs)) if (r>>i)&1}
        S=sorted(sum((list(o[1]) for o in orbs if o[0] in sel),[]))
        p2=[0]*h
        for t in S:
            q,rr=divmod(2*t,h); p2[rr]+= 1 if q%2==0 else -1
        pred=[0]*h
        pred[0]=(1 if 'z' in sel else 0)-(1 if 'g' in sel else 0)
        dj=(1 if f"A{k-3}" in sel else 0)-(1 if f"B{k-3}" in sel else 0)
        pred[h//4]+=dj; pred[3*h//4]+=dj
        assert p2==pred
print("(2) p2 collapse exact over Z: h=16,32,64")
h=16; orbs=orbits_canon(h); tot=0; hits=0
for r in range(1<<len(orbs)):
    S=sorted(sum((list(orbs[i][1]) for i in range(len(orbs)) if (r>>i)&1),[]))
    if len(S)<3: continue
    for word in product([1,-1],repeat=len(S)):
        tot+=1
        _,_,e3=efuncs(S,word,h)
        if all(v%3==0 for v in e3): hits+=1
assert hits==0
print(f"(3) h=16 invariant stratum exhaustive: {tot} pairs, mod-3 collisions: 0")
print("ALL ASSERTS PASSED")
