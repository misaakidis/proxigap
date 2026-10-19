"""Bond dimension of the accident indicator across a cut of the polygon (the necessary condition for any transfer-matrix /
matrix-product representation of polynomial size).  Conductor-16 model: H = mu_16 in F_p (p = 1 mod 16), hole sets of size 6,
minor D = e_3 e_2 - e_4 e_1 (same window as the c32 model).  Cut H = A | B (8 | 8 points).  Matrix M[T_A, T_B] = [D(T_A u T_B) = 0 mod p]
over subsets with |T_A| + |T_B| = 6, indexed by all subsets of A (256) x subsets of B (256).  Rank over Q = exact MPS bond dimension
at that cut.  Compared with the rank of the same-density random matrix and with the value matrix D itself (rank over F_p)."""
import sys, random
import numpy as np
from flint import fmpz_mat, nmod_mat
def primitive_root(p):
    fac=[]; m=p-1; q=2
    while q*q<=m:
        if m%q==0:
            fac.append(q)
            while m%q==0: m//=q
        q+=1
    if m>1: fac.append(m)
    return next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in fac))
def esym(T, p):
    e=[1,0,0,0,0]
    for y in T:
        for j in range(4,0,-1): e[j]=(e[j]+e[j-1]*y)%p
    return e
random.seed(1)
for p in [q for q in range(17, 1200) if q % 16 == 1 and all(q % s for s in range(2, int(q**0.5)+1))][:7]:
    g=primitive_root(p); w=pow(g,(p-1)//16,p); H=[pow(w,j,p) for j in range(16)]
    A=H[:8]; B=H[8:]            # a cut into two 8-point blocks (consecutive arcs); also try even/odd below
    subs=lambda S:[[S[i] for i in range(8) if m>>i&1] for m in range(256)]
    SA, SB = subs(A), subs(B)
    M=[[0]*256 for _ in range(256)]; Dm=[[0]*256 for _ in range(256)]; nz=0; tot=0
    for a,TA in enumerate(SA):
        for b,TB in enumerate(SB):
            if len(TA)+len(TB)!=6: continue
            e=esym(TA+TB,p); d=(e[3]*e[2]-e[4]*e[1])%p; tot+=1
            Dm[a][b]=d
            if d==0: M[a][b]=1; nz+=1
    rk=fmpz_mat(M).rank()
    # random 0/1 matrix with the same support pattern density on the same (a,b) slots
    R=[[0]*256 for _ in range(256)]
    for a,TA in enumerate(SA):
        for b,TB in enumerate(SB):
            if len(TA)+len(TB)==6 and random.random()<nz/tot: R[a][b]=1
    rkR=fmpz_mat(R).rank()
    rkD=nmod_mat(Dm,p).rank()
    # even/odd cut: A = even positions, B = odd positions
    A2=[H[j] for j in range(0,16,2)]; B2=[H[j] for j in range(1,16,2)]; SA2,SB2=subs(A2),subs(B2)
    M2=[[0]*256 for _ in range(256)]
    for a,TA in enumerate(SA2):
        for b,TB in enumerate(SB2):
            if len(TA)+len(TB)==6 and (lambda e:(e[3]*e[2]-e[4]*e[1])%p)(esym(TA+TB,p))==0: M2[a][b]=1
    rk2=fmpz_mat(M2).rank()
    print("p %4d: accident indicator rank (arc cut) %3d, (even/odd cut) %3d; random same density %3d; minor value matrix rank over F_p %3d; zeros %d of %d pairs" % (p, rk, rk2, rkR, rkD, nz, tot), flush=True)
