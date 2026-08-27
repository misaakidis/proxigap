from itertools import combinations
from math import comb
import random

def in_B(S, h):
    cnt = [0]*h
    for T in combinations(S, 3):
        cnt[sum(T) % h] ^= 1
    return not any(cnt)

# (1) complement class member of B at h=32, 64?  and random hunt for OTHER branching members
for h in (32, 64):
    S = [c for c in range(h) if c not in (0, h//2)]
    print(f"h={h}: complement member in B: {in_B(S, h)}")
random.seed(7)
h = 32; other = 0
for _ in range(300000):
    m = random.choice([6,10,14,18,22,26,30])
    S = random.sample(range(h), m)
    if in_B(S, h):
        ev = [c for c in S if c%2==0]; od=[c for c in S if c%2]
        fam = False
        for P,Q in ((ev,od),(od,ev)):
            if len(P)==h//2 and len(Q)==2 and (Q[0]-Q[1])%4==0: fam=True
        comp = (len(S)==h-2) and sorted(set(range(h))-set(S))[1]-sorted(set(range(h))-set(S))[0]==h//2
        single = not ev or not od
        if not (fam or comp or single): other += 1; print("   OTHER at h=32:", sorted(S))
print(f"h=32 random hunt (300k): OTHER members found: {other}")

# (2) death layers on the complement class: F mod 4 (ladder top line) and [LIN]
def ladder_top(S, h):
    m=len(S); N=comb(m,3)
    K = sum(sum(T)//h for T in combinations(S,3))
    return (K % 2) == ((N//2) % 2)   # True = passes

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

for h in (16, 32, 64):
    res=[]
    for c in range(h//2):
        S=[x for x in range(h) if x not in (c, c+h//2)]
        res.append((ladder_top(S,h), lin_solvable(S,h)))
    from collections import Counter
    print(f"h={h}: complement class (ladder-top passes, [LIN] solvable) -> {dict(Counter(res))}")
