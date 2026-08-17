#!/usr/bin/env python3
"""R253 follow-up: identify the maximizing node and its coincident e'-family.
For each prime: find argmax_w m1_balanced(w); report: 2-part of order of w,
the family's support histogram, and its structure (shell decomposition)."""
import itertools
from collections import Counter

def primitive_root(p):
    m = p - 1; fac = []; d = 2
    while d*d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0: m //= d
        d += 1
    if m > 1: fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in fac): return g

def order2part(x, p):
    # largest 2-power k with x^( (p-1)/2^j ) structure: return exact multiplicative order's 2-part and full order
    o = 1; m = p - 1
    # full order
    ordr = m
    d = 2
    mm = m; facs = []
    while d*d <= mm:
        if mm % d == 0:
            facs.append(d)
            while mm % d == 0: mm //= d
        d += 1
    if mm > 1: facs.append(mm)
    for q in set(facs):
        while ordr % q == 0 and pow(x, ordr//q, p) == 1: ordr //= q
    t = ordr
    tw = 1
    while t % 2 == 0: t//=2; tw *= 2
    return ordr, tw

def analyze(p, n=16):
    g = primitive_root(p); z = pow(g, (p-1)//n, p)
    mu = [pow(z,k,p) for k in range(n)]; reps = mu[:n//2]; h = n//2
    fam = {}   # w -> list of e'
    for e in itertools.product((-1,0,1), repeat=h):
        s = sum(1 for x in e if x)
        if s == 0 or sum(e) != 0: continue
        N=[1]; D=[1]
        def mul(P,c):
            Q=[0]*(len(P)+1)
            for i,a in enumerate(P):
                Q[i]=(Q[i]+c*a)%p; Q[i+1]=(Q[i+1]+a)%p
            return Q
        for b,x in enumerate(e):
            if x==0: continue
            yb=reps[b]
            N=mul(N,(-yb)%p if x==1 else yb%p)
            D=mul(D,yb%p if x==1 else (-yb)%p)
        L=max(len(N),len(D))
        P=[((N[i] if i<len(N) else 0)-(D[i] if i<len(D) else 0))%p for i in range(L)]
        if all(c==0 for c in P): continue
        for w in range(1,p):
            v=0
            for c in reversed(P): v=(v*w+c)%p
            if v==0:
                dv=0
                for c in reversed(D): dv=(dv*w+c)%p
                if dv!=0: fam.setdefault(w,[]).append(e)
    if not fam: print(f"p={p}: no coincidences"); return
    w_star, F = max(fam.items(), key=lambda kv: len(kv[1]))
    ordr, tw = order2part(w_star, p)
    supp = Counter(sum(1 for x in e if x) for e in F)
    # shell structure: group family by support; check closure under negation and under class-rotation
    neg_closed = all(tuple(-x for x in e) in set(F) for e in F)
    # rotation r: class b -> b+1 (rep y_b -> y_{b+1} = z*y_b); acting on e by cyclic shift
    Fset = set(F)
    rot_closed = all(tuple(e[-1:]+e[:-1]) in Fset for e in F)
    print(f"p={p:5d}: max m1 = {len(F):3d} at w*={w_star}"
          f" | ord(w*)={ordr} (2-part {tw}, i.e. w* in mu_{tw})"
          f" | supports: {dict(sorted(supp.items()))}"
          f" | neg-closed: {neg_closed} | rot-closed: {rot_closed}")
    # count how many distinct nodes achieve the max
    mx = len(F)
    tied = [w for w,l in fam.items() if len(l)==mx]
    tp = Counter(order2part(w,p)[1] for w in tied)
    print(f"          nodes achieving max: {len(tied)}; their mu_2k membership: {dict(tp)}")

if __name__ == "__main__":
    for p in [97, 113, 193, 241, 337, 401, 449, 577, 641, 769, 929, 977, 1153]:
        analyze(p)
