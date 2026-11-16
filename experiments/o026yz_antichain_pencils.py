#!/usr/bin/env python3
"""O026 §242: ultrametric antichains do not survive the syndrome projection.

[P] For Vandermonde syndrome spaces W_E, W_F, dim intersection is
|E|+|F|-min(D,|E union F|) when each support has size at most D.
[T] Disjoint 3-supports in D=4 have intersection dimension 2, at five split primes.
[T] For N=8,k=4, the pencil syndrome (0,1,alpha,0) meets all 56 support
hyperplanes. In Z[zeta8][alpha] their product is exactly
-(alpha^8-1)^5*(6561*alpha^16+11966*alpha^8+6561).
[P] Its reduced degree-24 factor defines the bad-challenge set at every
split prime. q2 norms are 1 or 9, so no support contains this pencil.
[P] The exact bad count is 24 except at p=17, where two components merge
and it is 16; the uniform degree bound is 24.
[T] A second explicit pencil over F65537 meets all 56 hyperplanes at
DISTINCT challenges, with no common error support. Antichain structure
alone therefore cannot give a uniformly smaller bound at this horizon.
Place: distinguish ramified dyadic tree from the unramified split prime.
No archimedean estimates. No general prize claim. Runtime about 1 second,
requires SymPy. The prize is not proved.
"""
from itertools import combinations
from collections import Counter

def root(p,n):
    return next(w for w in range(2,p) if pow(w,n,p)==1 and len({pow(w,i,p) for i in range(n)})==n)

def rank(rows,p):
    a=[r[:] for r in rows];k=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(k,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[k],a[pivot]=a[pivot],a[k];iv=pow(a[k][j],-1,p);a[k]=[v*iv%p for v in a[k]]
        for i in range(k+1,len(a)):
            c=a[i][j]
            if c:a[i]=[(u-c*v)%p for u,v in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k

for p in (17,41,73,97,257):
    n=8;w=root(p,n);xs=[pow(w,i,p) for i in range(n)];hits=Counter();parallel=0;contained=0
    for inds in combinations(range(n),3):
        a,b,c=[xs[i] for i in inds]
        q1=(a*b+a*c+b*c)%p;q2=(-a-b-c)%p
        cols=[[pow(x,j,p) for x in (a,b,c)] for j in range(4)]
        assert rank(cols,p)==3
        if q2:
            alpha=-q1*pow(q2,-1,p)%p
            assert rank([row+[s] for row,s in zip(cols,[0,1,alpha,0])],p)==3
            hits[alpha]+=1
        elif q1:parallel+=1
        else:contained+=1
    assert contained==0
    assert len(hits)==(16 if p==17 else 24)
    assert dict(Counter(hits.values()))==({2:8,5:8} if p==17 else {1:16,5:8})
    # Pairwise support-space intersection has more than the intersection of supports.
    E=xs[:3];F=xs[4:7]
    assert not set(E)&set(F)
    union=[[pow(x,j,p) for x in E+F] for j in range(4)]
    intersection_dim=6-rank(union,p)
    assert intersection_dim==2
    # Even disjoint dyadic balls can acquire a shared syndrome after truncation.
    # h(a)-h(-a) = 2a*(0,1,0) in three syndrome coordinates.
    for a in xs:
        diff=[(pow(a,j,p)-pow(-a,j,p))*pow(2*a,-1,p)%p for j in range(3)]
        assert diff==[0,1,0]
    # All distinct roots remain distinct modulo p, hence their p-adic differences are units.
    assert all((a-b)%p for a,b in combinations(xs,2))
    print('p,root',p,w,'bad challenges',len(hits),'support multiplicities',dict(sorted(Counter(hits.values()).items())),
          'parallel supports',parallel,'contained supports',contained,'disjoint-support intersection dimension',intersection_dim)
    print('bad alpha',sorted(hits))

from itertools import combinations
from math import comb
import sympy as S

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(a,b):
    c=[0]*4
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            k=i+j;c[k%4]+=x*y*(-1 if k>=4 else 1)
    return tuple(c)
def neg(a):return tuple(-x for x in a)
def power(a,k):
    v=(1,0,0,0)
    for _ in range(k):v=mul(v,a)
    return v
one=(1,0,0,0);zero=(0,0,0,0);z=(0,1,0,0)
xs=[power(z,i) for i in range(8)]
F=[one];norms=set()
for E in combinations(xs,3):
    a,b,c=E;u=neg(add(add(a,b),c));v=add(add(mul(a,b),mul(a,c)),mul(b,c))
    M=S.Matrix.hstack(*[S.Matrix(mul(u,power(z,i))) for i in range(4)])
    norms.add(int(M.det()))
    out=[zero]*(len(F)+1)
    for j,co in enumerate(F):out[j]=add(out[j],mul(v,co));out[j+1]=add(out[j+1],mul(u,co))
    F=out
assert all(co[1:]==(0,0,0) for co in F)
a=S.symbols('a')
actual=sum(co[0]*a**j for j,co in enumerate(F))
expected=(a**8-1)**5*(6561*a**16+11966*a**8+6561)
assert S.expand(actual+expected)==0
assert norms=={1,9}
print('Exact identity in Z[zeta_8][a]:')
print(S.factor(actual))
print('Norms of all q2:',norms)
print('Squarefree characteristic-zero eliminant:',S.factor(S.Poly(actual,a).sqf_part().as_expr()))
print('Quadratic-in-a^8 discriminant factors:',S.factorint(abs(11966**2-4*6561**2)))
assert S.Poly(expected,a,modulus=17)==S.Poly(-(a**8-1)**5*(a**8+1)**2,a,modulus=17)
print('Reduction at 17 merges two components; exactly 16 nonzero roots.')

# Fixed actual RS pencil witnessing sharpness of the 56-support union bound.
p=65537;n=8;xs=[pow(16,i,p) for i in range(n)]
s0=(50494,55125,5306,33936);s1=(63691,53075,39755,62468)
roots=[]
for a,b,c in combinations(xs,3):
    q=(-a*b*c%p,(a*b+a*c+b*c)%p,(-a-b-c)%p,1)
    intercept=sum(x*y for x,y in zip(q,s0))%p
    slope=sum(x*y for x,y in zip(q,s1))%p
    assert slope
    roots.append(-intercept*pow(slope,-1,p)%p)
assert len(roots)==len(set(roots))==56
# Explicit inverse DFT realizes each generator as a word of the ordinary RS code.
for synd in (s0,s1):
    vals=[sum(synd[j]*pow(x,n-1-j,p) for j in range(4))*pow(n,-1,p)%p for x in xs]
    assert tuple(sum(v*pow(x,j+1,p) for x,v in zip(xs,vals))%p for j in range(4))==synd
print("Fixed F65537 pencil: all 56 supports give distinct bad challenges.")
print("All syndrome, cyclotomic eliminant, and antichain-counterexample checks passed.")
