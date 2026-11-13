#!/usr/bin/env python3
"""Section 29: alignment selectors and minimal-polynomial resolvents over F_p.
Exhaustive locators within 60 seeded small pencils, plus the degree-N example
and characteristic-p trace counterexample. Exact stdlib; seconds. This tests
identities, not a useful uniform degree bound for the prize pencil family.
"""
import random
from itertools import combinations
from binary_carry_fold_step_audit import order_element, poly_from_roots, mul


def evaluate(f,x,p):
    y=0
    for c in reversed(f): y=(y*x+c)%p
    return y


def rank(rows,p):
    if not rows:return 0
    A=[r[:] for r in rows]; k=0
    for j in range(len(A[0])):
        pivot=next((i for i in range(k,len(A)) if A[i][j]%p),None)
        if pivot is None:continue
        A[k],A[pivot]=A[pivot],A[k]
        inv=pow(A[k][j]%p,-1,p)
        A[k]=[x*inv%p for x in A[k]]
        for i in range(k+1,len(A)):
            c=A[i][j]%p
            A[i]=[(x-c*y)%p for x,y in zip(A[i],A[k])]
        k+=1
        if k==len(A):break
    return k


def selector(a,b,p):
    es=[]; cs=[]
    for h in range(len(b)):
        e=pow(b[h],p-1,p)
        for l in range(h):e=e*(1-pow(b[l],p-1,p))%p
        for i in range(len(b)):
            e=e*(1-pow((a[i]*b[h]-a[h]*b[i])%p,p-1,p))%p
        es.append(e)
        cs.append(-a[h]*pow(b[h],p-2,p)%p)
    e=sum(es)%p
    assert all(x in (0,1) for x in es) and sum(es)<=1
    return e,sum(x*y for x,y in zip(es,cs))%p


def main():
    rng=random.Random(20261114)
    configurations=0; pencils=0
    for p,N in ((17,8),(41,8),(97,16)):
        z=order_element(p,N);D=[pow(z,t,p) for t in range(N)]
        for _ in range(20):
            s=3
            u=[rng.randrange(p) for _ in range(4)]
            w=[rng.randrange(p) for _ in range(4)]
            start=rng.randrange(s+3)
            width=rng.randrange(1,min(3,s+4-start)+1)
            window=range(start,start+width)
            values=[]; brute=set(); partitions=[set() for _ in range(s+1)]
            for indices in combinations(range(N),s):
                Q=poly_from_roots([D[i] for i in indices],p)
                a=[mul(Q,u,p)[i] for i in window]
                b=[mul(Q,w,p)[i] for i in window]
                e,c=selector(a,b,p)
                possible=[t for t in range(p) if any(b) and all((x+t*y)%p==0 for x,y in zip(a,b))]
                assert len(possible)<=1
                assert e==bool(possible)
                if e:
                    assert possible==[c]
                    values.append(c);brute.add(c)
                    partitions[sum(i%2==0 for i in indices)].add(c)
                # The locator algebra's parity split retains both children.
                even=poly_from_roots([D[i] for i in indices if i%2==0],p)
                odd=poly_from_roots([D[i] for i in indices if i%2],p)
                assert mul(even,odd,p)==Q
                configurations+=1
            R=poly_from_roots(sorted(brute),p)
            assert all(evaluate(R,c,p)==0 for c in values)
            assert {c for c in range(p) if evaluate(R,c,p)==0}==brute
            assert set().union(*partitions)==brute
            k=len(brute)
            assert rank([[pow(c,i,p) for i in range(k+1)] for c in values],p)==k
            pencils+=1
        # One-root locator, u=X, w=1, window={1}: challenge is x.
        values=[]
        for x in D:
            Q=[-x%p,1]
            a=[mul(Q,[0,1],p)[1]];b=[Q[1]]
            assert selector(a,b,p)==(1,x)
            values.append(x)
        R=poly_from_roots(values,p)
        assert R==[p-1]+[0]*(N-1)+[1]
    # Multiplication by zero on F_17^17 has vanishing trace of every power,
    # including power zero, but minimal polynomial Z, not 1.
    assert all(sum(pow(0,k,17) for _ in range(17))%17==0 for k in range(20))
    assert evaluate([0,1],0,17)==0 and evaluate([1],0,17)!=0
    print(f'{pencils} pencils, {configurations} locator configurations: passed')
    print('Degree-N obstruction and trace-blindness counterexample: passed')


if __name__=='__main__':
    main()
