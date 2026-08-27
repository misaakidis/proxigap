# Kill-layer status per tower scale at h=32: ladder top line (K = N/2 mod 2) and [LIN].
from itertools import combinations
from math import comb

def ladder_pass(S, h):
    m=len(S); N=comb(m,3)
    K = sum(sum(T)//h for T in combinations(S,3))
    return (K % 2) == ((N//2) % 2)

def lin_solvable(S, h):
    S=sorted(S); m=len(S)
    Kr=[0]*h; deg=[[0]*m for _ in range(h)]; Nr=[0]*h
    for T in combinations(range(m),3):
        cs=S[T[0]]+S[T[1]]+S[T[2]]; r=cs%h
        Nr[r]+=1; Kr[r]+=(cs//h)&1
        for i in T: deg[r][i]+=1
    A=[[d&1 for d in deg[r]]+[((Nr[r]//2)+Kr[r])&1] for r in range(h) if Nr[r]]
    n=len(A); piv=0
    for c in range(m):
        p=next((i for i in range(piv,n) if A[i][c]),None)
        if p is None: continue
        A[piv],A[p]=A[p],A[piv]
        for i in range(n):
            if i!=piv and A[i][c]: A[i]=[x^y for x,y in zip(A[i],A[piv])]
        piv+=1
    return all(A[i][m]==0 for i in range(piv,n))

h = 32; k = 5
from collections import Counter
stats = Counter()
for a in range(1, k):
    size = h >> a
    for c in range(1 << a):
        B = [c + (i << a) for i in range(size)]
        Ms = []
        if size == 2: Ms = [tuple(B)]
        else:
            for hb in (0,1):
                H = [x for x in B if ((x >> a) & 1) == hb]
                for P in combinations(H, 2):
                    Ms.append(tuple(sorted(set(B)-set(P))))
        for M in set(Ms):
            S = sorted(set(range(h)) - set(M))
            stats[(a, ladder_pass(S,h), lin_solvable(S,h))] += 1
print("h=32: (scale, ladder passes, [LIN] solvable) -> count")
for kk in sorted(stats): print("  ", kk, stats[kk])
