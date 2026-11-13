#!/usr/bin/env python3
"""Sections 30-31: symmetric locator relations and exterior Fourier basis.
Checks all s=1,2,3 locators at (p,N)=(17,8),(97,16); full Schur evaluation
rank at N=8,s=3; Gaussian binomial coefficients on every proper initial arc.
Exact stdlib; seconds. No uniform pencil-counting conclusion.
"""
from itertools import combinations
from math import comb
from binary_carry_fold_step_audit import order_element,poly_from_roots,mul,det
from binary_carry_resolvent_audit import rank


def homogeneous(roots,N,p):
    h=[1]+[0]*N
    for x in roots:
        for k in range(1,N+1):h[k]=(h[k]+x*h[k-1])%p
    return h


def schur_matrix(N,s,p):
    z=order_element(p,N)
    sets=list(combinations(range(N),s))
    rows=[]
    for E in sets:
        xs=[pow(z,i,p) for i in E]
        den=det([[pow(x,j,p) for j in range(s)] for x in xs],p)
        assert den
        rows.append([det([[pow(x,b,p) for b in B] for x in xs],p)*pow(den,-1,p)%p for B in sets])
    return sets,rows


def main():
    checks=arcs=0
    for p,N in ((17,8),(97,16)):
        z=order_element(p,N);D=[pow(z,i,p) for i in range(N)]
        for s in (1,2,3):
            for E in combinations(range(N),s):
                xs=[D[i] for i in E]
                Q=poly_from_roots(xs,p)
                H=poly_from_roots([D[i] for i in range(N) if i not in E],p)
                assert mul(Q,H,p)==[p-1]+[0]*(N-1)+[1]
                h=homogeneous(xs,N,p)
                assert all(h[k]==0 for k in range(N-s+1,N)) and h[N]==1
                # Reversed complementary locator is h_0,...,h_(N-s).
                assert H[::-1]==h[:N-s+1]
                checks+=1
        for n in range(1,N):
            e=poly_from_roots([(-D[i])%p for i in range(n)],p)[::-1]
            for j in range(n+1):
                value=pow(z,j*(j-1)//2,p)
                for r in range(1,j+1):
                    value=value*(1-pow(z,n-j+r,p))*pow((1-pow(z,r,p))%p,-1,p)%p
                assert value==e[j] and value
                arcs+=1
    sets,S=schur_matrix(8,3,17)
    assert rank(S,17)==comb(8,3)==56
    print(f'{checks} symmetric locators; {arcs} Gaussian coefficients; Schur rank 56: passed')


if __name__=='__main__':main()
