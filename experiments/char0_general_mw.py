import itertools, math
from collections import defaultdict
from math import comb

def reduce_vec(exps, n):
    """Sum_{e in exps} x^e reduced mod Phi_n(x)=x^{h}+1, h=n/2.  Exact integer vector."""
    h=n//2; v=[0]*h
    for e in exps:
        e%=n
        v[e%h] += 1 if e<h else -1
    return tuple(v)

def key(M, n, w):
    """Exact key: (p_1,...,p_w) as reduced elements of Z[x]/(x^{n/2}+1)."""
    return tuple(reduce_vec([(i*j)%n for i in M], n) for j in range(1,w+1))

def d0_of(w):
    """least power of 2 exceeding w"""
    d=1
    while d<=w: d*=2
    return d

def fibres(n,m,w):
    B=defaultdict(list)
    for M in itertools.combinations(range(n),m):
        B[key(M,n,w)].append(M)
    return B

def is_coset_exchange(M,Mp,n,d0):
    """M' obtained from M by swapping full mu_{d0}-cosets? cosets of index n/d0 in Z/n
       are the residue classes mod n/d0 (mult by mu_{d0} <-> shift by n/d0)."""
    step=n//d0
    sM,sMp=set(M),set(Mp)
    plus=sM-sMp; minus=sMp-sM
    for T in (plus,minus):
        for r in set(t%step for t in T):
            cls={r+step*a for a in range(d0)}
            if not cls<=T: return False
    return True

print("=== JOB 1: char-0 classification, n=16 ===")
n=16
print(f"{'m':>3} {'w':>3} {'d0':>3} | {'#fibres':>8} {'max fibre':>10} {'C(n/d0,m/d0)':>13} {'all collisions = coset exchange?':>32}")
for m in [2,3,4,5,6,8]:
    for w in [1,2,3,4,5]:
        if w>=m: continue
        d0=d0_of(w); B=fibres(n,m,w)
        mx=max(len(v) for v in B.values())
        pred = comb(n//d0, m//d0) if m%d0==0 else None
        ok=all(is_coset_exchange(v[0],Mp,n,d0) for v in B.values() if len(v)>1 for Mp in v[1:])
        print(f"{m:>3} {w:>3} {d0:>3} | {len(B):>8} {mx:>10} {str(pred):>13} {str(ok):>32}")
