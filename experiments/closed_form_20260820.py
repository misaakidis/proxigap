# CHECK the closed form   Ebar_j = sum_r C(m-r, j-r) h_r ,  h_r = e_r({phi_c}^{mu_c}),  phi_c = x^c - 1
# in F_2[x]/(x^d+1),  d = n/2.   Also check ord_u(phi_c) = lowbit(c).
import itertools, random
from math import comb
n=16; d=n//2; m=n-(n//2+2)
def mul(A,B):                      # F_2[x]/(x^d+1)
    C=[0]*d
    for i,a in enumerate(A):
        if not a: continue
        for k,b in enumerate(B):
            if not b: continue
            s=i+k
            C[s-d if s>=d else s]^=1
    return C
def add(A,B): return [p^q for p,q in zip(A,B)]
def mon(c):                        # x^c mod 2  (x^d = 1 in char 2)
    v=[0]*d; v[c%d]=1; return v
def ordu(A):                       # ord_u of A, u = 1+x : convert x-basis -> u-basis
    g=[0]*d
    for i,a in enumerate(A):
        if a:
            for k in range(i+1):
                if comb(i,k)%2: g[k]^=1
    for k,c in enumerate(g):
        if c: return k
    return 10**9
rng=random.Random(1); bad=0; tot=0
for _ in range(3000):
    T=tuple(sorted(rng.sample(range(n),m)))
    A=[c%d for c in T if ((c+d)%n) not in T]           # singles (cells)
    B=sorted({c%d for c in T if ((c+d)%n) in T})       # doubles (cells)
    phi={c:add(mon(c),mon(0)) for c in set(A)|set(B)}
    # h_r = e_r of multiset: singles once, doubles twice
    ms=[phi[c] for c in A]+[phi[c] for c in B]*2
    H=[[0]*d for _ in range(len(ms)+1)]; H[0][0]=1
    for f in ms:
        for k in range(len(ms),0,-1): H[k]=add(H[k],mul(H[k-1],f))
    # LHS: e_j(T) mod 2 via generating function on the actual points
    E=[[0]*d for _ in range(m+1)]; E[0][0]=1
    for t in T:
        for k in range(m,0,-1): E[k]=add(E[k],mul(E[k-1],mon(t)))
    for j in range(1,m):
        R=[0]*d
        for r in range(0,j+1):
            if r<len(H) and comb(m-r,j-r)%2: R=add(R,H[r])
        tot+=1
        if R!=E[j]: bad+=1
print(f"closed form: {tot} checks, MISMATCHES = {bad}")
print("ord_u(x^c - 1) vs lowbit(c):", all(ordu(add(mon(c),mon(0)))==(c&-c) for c in range(1,d)))
