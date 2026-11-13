#!/usr/bin/env python3
"""Scratch search for section 18 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md
(not a fast harness; about 25 minutes per prime).

Hill-climbing over lines of RS[mu_16, 8], a = 3 checks, t = 5 errors: a line
is built through 5 prescribed incidences (T_i, z_i) with T_i free (trivial
dihedral stabiliser) by solving the linear system K_Ti (u + z_i v) = 0;
moves replace one prescribed incidence; the objective is the number of
distinct bad challenges coming from free error sets that are not in a
sunflower (three or more bad 5-subsets of one 6-set).

Usage: python3 experiments/dyadic_line_residual_search.py P RESTARTS
Reported runs: P = 97, 60 restarts (seed 2): residual maximum 10, final
values {7: 30, 8: 25, 9: 3, 10: 1}; P = 193, 40 restarts: maximum 7, final
values {6: 26, 7: 13}.  Requires numpy.
"""
import numpy as np, random, sys, itertools
from itertools import combinations
def gen(N,p):
    for a in range(2,p):
        g=pow(a,(p-1)//N,p)
        if pow(g,N//2,p)==p-1: return g
def setup(N,k,a,p):
    D=N-k; t=D-a; g=gen(N,p); xs=[pow(g,i,p) for i in range(N)]
    Ts=list(combinations(range(N),t)); K=np.zeros((len(Ts),a,D),dtype=np.int64)
    for n,T in enumerate(Ts):
        z=[1]
        for i in T:
            x=xs[i]; nxt=[0]*(len(z)+1)
            for d_,c in enumerate(z):
                nxt[d_]=(nxt[d_]-x*c)%p; nxt[d_+1]=(nxt[d_+1]+c)%p
            z=nxt
        for j in range(a):
            for l in range(1,D+1):
                dd=l-1-j
                if 0<=dd<len(z): K[n,j,l-1]=z[dd]
    # dihedral stabiliser on exponents: a -> s*a + c
    free=np.ones(len(Ts),dtype=bool)
    for n,T in enumerate(Ts):
        S=set(T)
        for s in (1,-1):
            for c in range(N):
                if (s,c)==(1,0): continue
                if {(s*x+c)%N for x in S}==S: free[n]=False; break
            if not free[n]: break
    return D,t,Ts,K,free
def bad(K,u,v,p):
    A=(K@u)%p; B=(K@v)%p
    a=A.shape[1]; ok=np.any(B!=0,axis=1)
    for i in range(a):
        for j in range(i+1,a):
            ok&=((A[:,i]*B[:,j]-A[:,j]*B[:,i])%p==0)
    idx=np.where(ok)[0]
    z=np.zeros(len(idx),dtype=np.int64)
    for m,n in enumerate(idx):
        r=np.nonzero(B[n])[0][0]
        z[m]=(-A[n,r]*pow(int(B[n,r]),p-2,p))%p
    return idx,z
def nullvec(M,p):
    M=M.copy()%p; rows,cols=M.shape; piv=[]; r=0
    for c in range(cols):
        pr=next((i for i in range(r,rows) if M[i,c]),None)
        if pr is None: continue
        M[[r,pr]]=M[[pr,r]]; M[r]=(M[r]*pow(int(M[r,c]),p-2,p))%p
        for i in range(rows):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%p
        piv.append(c); r+=1
        if r==rows: break
    freec=[c for c in range(cols) if c not in piv]
    if not freec: return None
    f=random.choice(freec); x=np.zeros(cols,dtype=np.int64); x[f]=1
    for i,c in enumerate(piv): x[c]=(-M[i,f])%p
    return x
def line_through(K,pairs,p,D):
    M=np.vstack([np.hstack([K[n],(zz*K[n])%p]) for n,zz in pairs])
    x=nullvec(M,p)
    if x is None: return None
    u,v=x[:D],x[D:]
    if not v.any(): return None
    return u,v
def score(K,free,u,v,p):
    idx,z=bad(K,u,v,p)
    zf=set(z[free[idx]].tolist()); zs=set(z[~free[idx]].tolist())
    return len(zf-zs), len(zs), len(set(z.tolist()))
def residual(K,free,Ts,u,v,p,t):
    idx,z=bad(K,u,v,p)
    sets=[frozenset(Ts[n]) for n in idx]
    # sunflower groups: (t+1)-sets S with >= 3 of their t-subsets bad on this line
    cnt={}
    for T in sets:
        pass
    badset=set(sets)
    sun=set()
    cand={}
    for T in sets:
        for x in range(N):
            if x in T: continue
            S=T|{x}; cand[S]=cand.get(S,0)+1
    for S,c in cand.items():
        if c>=3: sun|={T for T in sets if T<=S}
    res=set()
    for T,zz,n in zip(sets,z,idx):
        if free[n] and T not in sun: res.add(int(zz))
    struct=set(int(zz) for T,zz,n in zip(sets,z,idx) if (not free[n]) or T in sun)
    return len(res-struct), len(set(z.tolist()))


if __name__ == "__main__":
    import sys
    N, k, a = 16, 8, 3
    p, restarts = int(sys.argv[1]), int(sys.argv[2])
    random.seed(2); np.random.seed(2)
    D, t, Ts, K, free = setup(N, k, a, p)
    fidx = np.where(free)[0]; r = (2 * D - 1) // a
    best = 0; hist = {}
    for restart in range(restarts):
        pairs = [(int(random.choice(fidx)), random.randrange(p)) for _ in range(r)]
        L = line_through(K, pairs, p, D)
        if L is None:
            continue
        cur, _ = residual(K, free, Ts, *L, p, t)
        for it in range(150):
            q = list(pairs); q[random.randrange(r)] = (int(random.choice(fidx)), random.randrange(p))
            L2 = line_through(K, q, p, D)
            if L2 is None:
                continue
            s, _ = residual(K, free, Ts, *L2, p, t)
            if s >= cur:
                pairs, cur, L = q, s, L2
        hist[cur] = hist.get(cur, 0) + 1; best = max(best, cur)
    print(f"p={p}: residual maximum {best}, final values {dict(sorted(hist.items()))}")
