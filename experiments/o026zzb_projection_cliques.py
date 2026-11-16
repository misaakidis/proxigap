#!/usr/bin/env python3
"""Projection-fiber clique theorem for two-error RS pencils (round note §248).

[P] With four parity checks and any N>=4 distinct evaluation points, a
syndrome pencil either lies in a common two-support span or has at most
B_N=3*floor(N/3)+binom(N mod 3,2) close projective points. A quotient by
the pencil projects the rational normal cubic to P1 with degree <=3;
incidence edges form fiber cliques. Base-point pencils have at most
1+floor((N-1)/2) hits, so the same bound holds. For dyadic N, B_N=N-1.
[T]+[P] At N=8, all 280 disjoint-triple-pair obstructions have exact norms
whose only split-prime divisor is 17. Thus the exact maximum is 7 at 17
and 6 at every other split prime. No degenerate-line cases are omitted.
[P]+[T] The order-three Mobius map 1/(1-x) saturates N-1 on H=F_p* for
p congruent to 2 mod 3 (Fermat primes included); tested through p=65537.
[P]+[T] The naive clique extension already fails for three-error supports:
two projected collinear triples may share a point without being one block.
Runtime about 2 seconds, requires SymPy. Exact arithmetic; no numerical ranks.
This proves a four-check horizon theorem, not the prize. No novelty or Lean claim.
"""
from itertools import combinations
from collections import Counter
from math import comb

def root(p,n):
    return next(w for w in range(2,p) if pow(w,n,p)==1 and len({pow(w,i,p) for i in range(n)})==n)
def locator(xs,p):
    a=[1]
    for x in xs:
        b=[0]*(len(a)+1)
        for j,v in enumerate(a):b[j]=(b[j]-x*v)%p;b[j+1]=(b[j+1]+v)%p
        a=b
    return a
def ev(a,x,p):return sum(v*pow(x,j,p) for j,v in enumerate(a))%p

def nullspace(a,p):
    a=[r[:] for r in a]; piv=[];k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k];inv=pow(a[k][j],-1,p);a[k]=[v*inv%p for v in a[k]]
        for i in range(len(a)):
            if i!=k:
                c=a[i][j];a[i]=[(u-c*v)%p for u,v in zip(a[i],a[k])]
        piv.append(j);k+=1
        if k==len(a):break
    ans=[]
    for j in range(len(a[0])):
        if j in piv:continue
        v=[0]*len(a[0]);v[j]=1
        for i,col in enumerate(piv):v[col]=-a[i][j]%p
        ans.append(v)
    return ans

def verify(q0,q1,xs,p):
    fibers={}
    for i,x in enumerate(xs):
        a=ev(q0,x,p);b=ev(q1,x,p);assert a or b
        key=a*pow(b,-1,p)%p if b else p
        fibers.setdefault(key,[]).append(i)
    assert max(map(len,fibers.values()))<=3
    expected=sum(comb(len(v),2) for v in fibers.values())
    s0,s1=nullspace([q0,q1],p)
    hits=[]
    for i,j in combinations(range(len(xs)),2):
        q=locator([xs[i],xs[j]],p)
        eqs=[q+[0],[0]+q]
        c0=[sum(a*b for a,b in zip(row,s0))%p for row in eqs]
        c1=[sum(a*b for a,b in zip(row,s1))%p for row in eqs]
        assert any(c0) or any(c1) # line is not one of the error-support lines
        if not any(c1):hits.append(p)
        elif (c0[0]*c1[1]-c0[1]*c1[0])%p==0:
            k=next(k for k in range(2) if c1[k]);hits.append(-c0[k]*pow(c1[k],-1,p)%p)
    assert len(hits)==len(set(hits))==expected
    return expected,sorted(fibers.values()),s0,s1,sorted(hits)

for p in (17,41,73,97,257):
    xs=[pow(root(p,8),i,p) for i in range(8)];seen=set();hist=Counter();witness=None
    for E in combinations(range(8),3):
        for F in combinations([i for i in range(8) if i not in E],3):
            key=tuple(sorted((E,F)))
            if key in seen:continue
            seen.add(key)
            result=verify(locator([xs[i] for i in E],p),locator([xs[i] for i in F],p),xs,p)
            hist[result[0]]+=1
            if witness is None or result[0]>witness[0]:witness=result
    assert len(seen)==280
    assert dict(hist)==({6:256,7:24} if p==17 else {6:280})
    print('p',p,'all disjoint triple-pairs',dict(hist),'max witness',witness,flush=True)

from itertools import combinations
from collections import Counter
import sympy as S

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def mul(a,b):
    c=[0]*4
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[(i+j)%4]+=(-1 if i+j>=4 else 1)*x*y
    return tuple(c)
zero=(0,0,0,0);one=(1,0,0,0);z=(0,1,0,0)
xs=[one]
for _ in range(7):xs.append(mul(xs[-1],z))
def eval_locator(E,x):
    out=one
    for j in E:out=mul(out,add(x,neg(xs[j])))
    return out
seen=set();hist=Counter()
for E in combinations(range(8),3):
    for F in combinations([i for i in range(8) if i not in E],3):
        key=tuple(sorted((E,F)))
        if key in seen:continue
        seen.add(key)
        a,b=[xs[i] for i in range(8) if i not in E+F]
        delta=add(mul(eval_locator(E,a),eval_locator(F,b)),neg(mul(eval_locator(E,b),eval_locator(F,a))))
        M=S.Matrix.hstack(*[S.Matrix(mul(delta,xs[i])) for i in range(4)])
        norm=int(M.det());assert norm
        hist[norm]+=1
assert len(seen)==280
assert dict(hist)=={256:48,1024:80,4096:16,16384:32,18496:16,20736:16,65536:16,73984:32,246016:16,331776:8}
for norm,count in sorted(hist.items()):print('norm',norm,'factorization',S.factorint(abs(norm)),'multiplicity',count)
print('split-prime divisors:',sorted({p for n in hist for p in S.factorint(abs(n)) if p%8==1}))

import sympy as S
from collections import Counter
x=S.symbols('x');T=1/(1-x);phi=(x**3-3*x+1)/(x*(x-1))
T2=S.cancel(T.xreplace({x:T}))
assert S.cancel(T2.xreplace({x:T})-x)==0
assert S.cancel(phi.subs(x,T)-phi)==0
assert S.cancel(x+T-x*T-(x+1))==0
for p in (5,17,257,65537):
    assert p%3==2
    fibers=Counter()
    for xx in range(1,p):
        num=(xx**3-3*xx+1)%p;den=xx*(xx-1)%p
        key=num*pow(den,-1,p)%p if den else p
        fibers[key]+=1
    assert Counter(fibers.values())=={1:1,3:(p-2)//3}
    assert sum(k*(k-1)//2 for k in fibers.values())==p-2
    assert pow(p-3,(p-1)//2,p)==p-1
    for alpha in range(p):
        if alpha in (1,2):continue
        xx=(alpha-1)%p;yy=pow(2-alpha,-1,p)
        assert xx and yy and xx!=yy
        q0=xx*yy%p;q1=-(xx+yy)%p
        syndrome=[(3-alpha)%p,1,1,alpha]
        assert (q0*syndrome[0]+q1*syndrome[1]+syndrome[2])%p==0
        assert (q0*syndrome[1]+q1*syndrome[2]+syndrome[3])%p==0
    print('p,N',p,p-1,'fiber sizes',dict(Counter(fibers.values())),
          'distinct finite close challenges',p-2,'excluded',1,2)
print('All Mobius and explicit two-error support assertions passed.')

# The next error radius need not have disjoint incidence blocks.
def matrix_rank(columns,p):
    a=[list(row) for row in zip(*columns)];k=0
    for j in range(len(columns)):
        pivot=next((i for i in range(k,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[k],a[pivot]=a[pivot],a[k];iv=pow(a[k][j],-1,p);a[k]=[v*iv%p for v in a[k]]
        for i in range(k+1,len(a)):
            c=a[i][j]
            if c:a[i]=[(u-c*v)%p for u,v in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k
p=17;hs=[[pow(pow(2,i,p),j,p) for j in range(6)] for i in range(8)]
a=[sum(hs[i][j] for i in (0,1,2))%p for j in range(6)]
b=[sum(hs[i][j] for i in (0,3,4))%p for j in range(6)]
assert matrix_rank([a,b],p)==2
assert all(matrix_rank([a,b,h],p)==3 for h in hs)
assert matrix_rank([a,b]+[hs[i] for i in (0,1,2)],p)-2==2
assert matrix_rank([a,b]+[hs[i] for i in (0,3,4)],p)-2==2
assert matrix_rank([a,b]+[hs[i] for i in (0,1,2,3,4)],p)-2==3
print("Three-error counterexample: two distinct projected lines share one domain point.")
print("All projection-clique, integral-obstruction, and sharpness assertions passed.")

# All seven horizon hits can be put in the finite challenge chart.
p=17;xs=[pow(2,i,p) for i in range(8)]
a=[10,2,0,1];b=[16,6,1,0];finite_hits=[]
for xx,yy in combinations(xs,2):
    q=[xx*yy%p,-(xx+yy)%p,1]
    eqs=[q+[0],[0]+q]
    c0=[sum(u*v for u,v in zip(row,a))%p for row in eqs]
    c1=[sum(u*v for u,v in zip(row,b))%p for row in eqs]
    assert any(c1)
    if (c0[0]*c1[1]-c0[1]*c1[0])%p==0:
        j=next(j for j in range(2) if c1[j]);finite_hits.append(-c0[j]*pow(c1[j],-1,p)%p)
assert sorted(finite_hits)==[0,4,7,9,10,12,13]
for alpha in range(p):
    vals=[(15*pow(xx,4,p)+15*alpha*pow(xx,5,p)+(13+5*alpha)*pow(xx,6,p)+(14+2*alpha)*pow(xx,7,p))%p for xx in xs]
    assert [sum(v*pow(xx,j+1,p) for xx,v in zip(xs,vals))%p for j in range(4)]==[(u+alpha*v)%p for u,v in zip(a,b)]
print('Explicit horizon word pencil has exactly seven finite close challenges.')
