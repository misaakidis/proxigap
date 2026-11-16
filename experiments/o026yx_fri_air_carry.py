#!/usr/bin/env python3
"""O026 §240: simultaneous FRI/AIR folding with carries and error modules.

[P] Radix-r folding obeys Fold(f)Fold(g)-Fold(fg)=(alpha^r-y)Carry.
[P] In radix 2 the signed binary AIR becomes A=U^2+yV^2-1, B=2UV;
its folded residual is (U+alpha V)^2-1-(alpha^2-y)V^2=A+alpha B.
[P] Multiplication by an error locator is a matrix over F_p[y]. At a split
fiber its corank equals the number of errors in that fiber, preserving total
error count. Its determinant is (-1)^((r-1)t) product(y-e^r).
[P] The folded Euler connection is r*y*d/dy+diag(0,...,r-1); the radix-2
AIR Jacobian has determinant squared 16 on its zero set (odd characteristic).
[T] Symbolic identities at radices 2,3,4 (single-root norms also at 8), and
all 12,816 support/radix cases on mu4/F5, mu8/F17 and mu12/F13.
Place: split, unramified fibers; no archimedean/ramified estimates. This is
an exact algebraic reformulation, not improved FRI soundness or a new
proximity bound. No novelty or Lean-formalization claim. Runtime about
3 seconds; requires SymPy. The prize is not proved.
"""
import sympy as S
from itertools import product
from collections import Counter
from math import prod
from time import perf_counter

z,y,alpha=S.symbols('z y alpha')
for r in (2,3,4):
    u=S.symbols(f'u0:{r}');v=S.symbols(f'v0:{r}')
    F=sum(u[i]*z**i for i in range(r));G=sum(v[i]*z**i for i in range(r))
    carry,rem=S.div(F*G,z**r-y,z)
    assert S.expand(F.subs(z,alpha)*G.subs(z,alpha)-rem.subs(z,alpha)-(alpha**r-y)*carry.subs(z,alpha))==0
    if r==2:
        assert S.expand(carry-u[1]*v[1])==0
    print('symbolic multiplication carry identity, radix',r)

U,V,E0,E1,A,B,Q0,Q1=S.symbols('U V E0 E1 A B Q0 Q1')
A0=U**2+y*V**2-1;B0=2*U*V
assert S.expand((U+alpha*V)**2-1-(alpha**2-y)*V**2-(A0+alpha*B0))==0
ME=S.Matrix([[E0,y*E1],[E1,E0]])
assert S.expand(ME.det()-(E0**2-y*E1**2))==0
assert ME*S.Matrix([A,B])==S.Matrix([E0*A+y*E1*B,E1*A+E0*B])
# The Euler connection must include the index weight on odd components.
Uf=S.Function('U')(y);Vf=S.Function('V')(y);x=S.symbols('x')
f=Uf.subs(y,x*x)+x*Vf.subs(y,x*x)
expected=(2*y*S.diff(Uf,y)).subs(y,x*x)+x*(Vf+2*y*S.diff(Vf,y)).subs(y,x*x)
assert S.simplify(x*S.diff(f,x)-expected)==0

for r in (2,3,4,8):
    e=S.symbols('e');MX=S.zeros(r)
    for j in range(r):MX[(j+1)%r,j]=y if j==r-1 else 1
    assert S.expand((MX-e*S.eye(r)).det()-(-1)**(r-1)*(y-e**r))==0
J=S.Matrix([A0,B0]).jacobian([U,V])
assert S.expand(J.det()-4*(U**2-y*V**2))==0
assert S.expand(J.det()**2-16-16*(A0**2+2*A0-y*B0**2))==0
for r in (2,3,4):
    fs=[S.Function(f'f{i}')(y) for i in range(r)]
    folded=sum(alpha**i*fs[i] for i in range(r))
    transported=sum(alpha**i*(r*y*S.diff(fs[i],y)+i*fs[i]) for i in range(r))
    assert S.simplify(transported-r*y*S.diff(folded,y)-alpha*S.diff(folded,alpha))==0
print('symbolic AIR, locator matrix, Euler connection, norm, and Jacobian identities passed')

def rank(a,p):
    a=[row[:] for row in a];k=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(k,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[k],a[pivot]=a[pivot],a[k];iv=pow(a[k][j],-1,p)
        a[k]=[v*iv%p for v in a[k]]
        for i in range(k+1,len(a)):
            c=a[i][j]
            if c:a[i]=[(u-c*v)%p for u,v in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k

def evalp(a,x,p):return sum(v*pow(x,j,p) for j,v in enumerate(a))%p

def test_supports(n,p,w,r):
    xs=[pow(w,i,p) for i in range(n)];ys=sorted({pow(x,r,p) for x in xs})
    for mask in range(1<<n):
        errors=[x for i,x in enumerate(xs) if mask>>i&1];E=[1]
        for e in errors:
            out=[0]*(len(E)+1)
            for j,v in enumerate(E):out[j]=(out[j]-e*v)%p;out[j+1]=(out[j+1]+v)%p
            E=out
        parts=[E[i::r] for i in range(r)]
        total=0
        for yy in ys:
            ev=[evalp(c,yy,p) for c in parts];M=[[0]*r for _ in range(r)]
            for i in range(r):
                for j in range(r):M[(i+j)%r][j]=(M[(i+j)%r][j]+ev[i]*(yy if i+j>=r else 1))%p
            k=r-rank(M,p)
            assert k==sum(pow(e,r,p)==yy for e in errors)
            total+=k
        assert total==len(errors)
    print('all error supports preserve module length:',(n,p,r),'supports',1<<n)

start=perf_counter()
for args in [(4,5,2,2),(8,17,2,2),(8,17,2,4),(12,13,2,2),(12,13,2,3),(12,13,2,4)]:test_supports(*args)
print('all joint-fold checks passed; finite-field seconds',perf_counter()-start)
