# R635 -- the 2-adic ultrametric coordinates: change basis from positions x^s to depths w^k.
#
#  LUCAS:  x^s = (1+w)^s = sum_{k subset s} w^k   (binary containment)
#  ==>  the w-coordinates of an indicator are its BINARY-CONTAINMENT counts mod 2, and
#       (V)   v(g) = min{ k : #{s in supp(g) : s superset k} is odd }.
#  Consequences derived in the note and checked here:
#   (a) socle:      Z (full circle) = w^{h-1}                      [#{s : s sup k} = 2^{kappa-|k|}]
#   (b) ball:       v(1_B) = h - 2^a                                [B = beta + 2^a Z]
#   (c) pair:       v(x^p + x^{p'}) = 2^t,  t = v2(p'-p)            [lowest differing bit]
#   (d) hence       v(f) = 2^t   on the co-ball habitat            -- R634 section 5, now PROVED
#   (e) coboundary depths  v((sigma_3+1) w^k) = k + lowbit(k)  are ALWAYS EVEN
#   (f) so the pivots of Phi(V_S) below depth 6 lie in {2,4}; DEPTH 5 IS NEVER A PIVOT
#   (g) the kill: reduce E/2 mod w^6 by the (<=2-dim) image; the residue is nonzero
#       at depth 0, 4 or 5 -- three digits decide the whole layer.
from itertools import combinations
from collections import Counter
import random

def mulR(a,b,h):
    o=[0]*h
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                if v: o[(i+j)%h]^=1
    return o
def sigR(a,c,h):
    o=[0]*h
    for i,u in enumerate(a):
        if u: o[(c*i)%h]^=1
    return o
def toW(a,h):
    """w-coordinates: repeated division by (x+1)."""
    c=a[:]; out=[]
    for _ in range(h):
        out.append(sum(c)%2)
        b=[0]*h
        for i in range(h-2,-1,-1): b[i]=c[i+1]^b[i+1]
        c=b
    return out
def valw(a,h):
    for i,t in enumerate(toW(a,h)):
        if t: return i
    return h
def coords(S,eps,h):
    c=[0]*h
    for T in combinations(range(len(S)),3):
        cs=S[T[0]]+S[T[1]]+S[T[2]]
        sgn=(eps[T[0]]^eps[T[1]]^eps[T[2]])^((cs//h)&1)
        c[cs%h]+= -1 if sgn else 1
    return c
def habitat(h):
    out=[]; k=h.bit_length()-1
    for a in range(1,k):
        size=h>>a
        if size<4: continue
        for beta in range(1<<a):
            B=[beta+(i<<a) for i in range(size)]
            for hb in (0,1):
                H=[x for x in B if ((x>>a)&1)==hb]
                for P in combinations(H,2):
                    out.append((a,beta,P,tuple(sorted(set(range(h))-(set(B)-set(P))))))
    return out
def echelon(vs,g):
    piv={}
    for v in vs:
        v=v[:]
        while True:
            l=next((i for i,t in enumerate(v) if t), None)
            if l is None: break
            if l in piv: v=[p^q for p,q in zip(v,piv[l])]
            else: piv[l]=v; break
    return piv

print("== (V) the containment reading of the valuation ==")
random.seed(1)
for h in (16,32,64):
    bad=0
    for _ in range(300):
        S=sorted(random.sample(range(h), random.randint(1,h)))
        g=[0]*h
        for s in S: g[s]^=1
        pred=next((k for k in range(h) if sum(1 for s in S if (s & k)==k)%2), h)
        if valw(g,h)!=pred: bad+=1
    print(f"  h={h:3d}: violations {bad}/300")

print("== (a)/(b)/(c)/(d) the three valuations, and v(f) = 2^t ==")
for h in (16,32,64):
    Z=[1]*h
    assert valw(Z,h)==h-1
    bad=0; n=0
    for a,beta,P,S in habitat(h):
        p,pp=P; t=((pp-p)&-(pp-p)).bit_length()-1; n+=1
        B=[beta+(i<<a) for i in range(h>>a)]
        b=[0]*h
        for x in B: b[x]^=1
        pr=[0]*h; pr[p]^=1; pr[pp]^=1
        f=[0]*h
        for s in S: f[s]^=1
        if not (valw(b,h)==h-(1<<a) and valw(pr,h)==(1<<t) and valw(f,h)==(1<<t)): bad+=1
    print(f"  h={h:3d}: v(Z)=h-1 OK;  violations of v(1_B)=h-2^a, v(x^p+x^p')=2^t, v(f)=2^t: {bad}/{n}")

print("== (e) coboundary depths k + lowbit(k) are even ==")
for h in (32,64,128):
    print(f"  h={h:3d}: odd values of k+lowbit(k) for 1<=k<h: "
          f"{sum(1 for k in range(1,h) if (k+(k&-k))%2)}"
          f";  values below 6: {sorted({k+(k&-k) for k in range(1,h) if k+(k&-k)<6})}")

print("== (f)/(g) pivots of Phi(V_S) mod w^6, and where E/2 escapes ==")
for h in (16,32,64):
    piv_t=Counter(); esc=Counter(); killed=0; n=0
    for a,beta,P,S in habitat(h):
        S=list(S); m=len(S); n+=1
        f=[0]*h; e2=[0]*h
        for s in S: f[s]^=1
        for u,v in combinations(S,2): e2[(u+v)%h]^=1
        Phi=lambda Q:[u^v^z for u,v,z in zip(sigR(Q,3,h), mulR(e2,Q,h), mulR(f,mulR(Q,Q,h),h))]
        piv=echelon([toW(Phi([1 if q==s else 0 for q in range(h)]),h)[:6] for s in S], 6)
        piv_t[tuple(sorted(piv))]+=1
        r=toW([(t//2)%2 for t in coords(S,[0]*m,h)],h)[:6]
        while True:
            l=next((i for i,t in enumerate(r) if t), None)
            if l is None or l not in piv: break
            r=[p^q for p,q in zip(r,piv[l])]
        lead=next((i for i,t in enumerate(r) if t), None)
        killed += lead is not None
        esc[lead]+=1
    print(f"  h={h:3d}: pivot sets {dict(piv_t)};  killed {killed}/{n};  escape depth -> count {dict(sorted(esc.items()))}")
