"""
Reconcile my R[zeta] <= annealed (n<=64) with b9cc5c6's #classes ~ n^0.6 (n>=256).

Independent codepath: R_3 = sum over the 2D histogram of ORDERED triples
(sum a, sum a^2) of counts^2 -- O(n^3), no bucketing, numpy.
excess = R_3 - D_3;  b9cc5c6's reformulation is excess ~ 72n * #classes.
Target E needs excess = O(n^3) (R_3 <= C*D_3); their conservative read is O(n^2).
"""
import numpy as np, math

def proot(p):
    fac={};m=p-1;d=2
    while d*d<=m:
        while m%d==0: fac[d]=1;m//=d
        d+=1
    if m>1: fac[m]=1
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

def D3(n): return math.comb(n,3)*36 + n*(n-1)*9 + n

def R3(p,n):
    g=proot(p); z=pow(g,(p-1)//n,p)
    G=np.array([pow(z,k,p) for k in range(n)],dtype=np.int64)
    G2=(G*G)%p
    P1=((G[:,None]+G[None,:])%p).ravel(); P2=((G2[:,None]+G2[None,:])%p).ravel()
    T1=((P1[:,None]+G[None,:])%p).ravel(); T2=((P2[:,None]+G2[None,:])%p).ravel()
    key=T1*p+T2
    _,c=np.unique(key,return_counts=True)
    return int((c.astype(np.int64)**2).sum())

print(f"{'n':>5}{'p':>8}{'R_3':>14}{'D_3':>12}{'excess':>10}{'R_3/D_3':>9}"
      f"{'exc/n^3':>9}{'exc/72n':>9}")
for p,n in [(4289,64),(4481,64),(16001,128),(15233,128),(64513,256),(67073,256)]:
    r=R3(p,n); d=D3(n); e=r-d
    print(f"{n:>5}{p:>8}{r:>14}{d:>12}{e:>10}{r/d:>9.5f}{e/n**3:>9.5f}{e/(72*n):>9.2f}")
