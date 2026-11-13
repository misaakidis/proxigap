#!/usr/bin/env python3
"""Section 27: cubic-branch elimination and reconstruction, exact arithmetic.
Exhaustive correlation census at M=8,16; seeded samples at M=32,64.
These check identities and finite nonvanishing evidence, not the conjecture.
Stdlib only; runtime a few seconds.
"""
from itertools import combinations, product
import random
from binary_carry_proof_audit import records, shift
from binary_carry_classical_audit import ring_mul


def conj(x):
    return [x[0]] + [-x[-i] for i in range(1, len(x))]


def sub(x, y):
    return [a-b for a,b in zip(x,y)]


def defect(e, j):
    return sub(ring_mul(e[j], conj(e[j-1])),
               ring_mul(e[j-2], conj(e[j-3])))


def sets(M):
    for s in product((0,1,2), repeat=M//2):
        yield tuple(i+(v-1)*(M//2) for i,v in enumerate(s) if v)


def main():
    triples = identities = 0
    for M in (8,16):
        for C in combinations(range(M),3):
            if len({t % (M//2) for t in C}) != 3:
                continue
            S = sum(C)
            Q = tuple((M//2-1+t-S) % M for t in C)
            assert len({t % (M//2) for t in Q}) == 3
            assert sum(Q) % 2 == 1
            roots = [s for s in range(M)
                     if (2*s - (M//2-3-sum(Q))) % M == 0]
            assert len(roots) == 2
            rebuilt = [tuple(sorted((M//2+1+s+y) % M for y in Q)) for s in roots]
            assert tuple(C) in rebuilt
            assert tuple(sorted((t+M//2) % M for t in C)) in rebuilt
            triples += 1
        checked = 0
        for A in sets(M):
            e=records(A,M)
            for j in range(3,len(A)+1):
                D=defect(e,j)
                if len(A)==2*j-3:
                    assert not any(D)
                else:
                    assert any(D)
                    checked += 1
        assert checked == {8:32,16:18624}[M]
        print(f'M={M}: {checked} noncentral defects nonzero (exhaustive)')
    rng=random.Random(20261113)
    for M in (32,64):
        checked=0
        for _ in range(3000):
            A=[i+rng.randrange(2)*(M//2) for i in rng.sample(range(M//2),rng.randrange(4,M//2+1))]
            e=records(A,M); j=rng.randrange(3,len(A)+1)
            if len(A)==2*j-3:
                continue
            assert any(defect(e,j))
            checked+=1
        print(f'M={M}: {checked} sampled noncentral defects nonzero')
    rng=random.Random(27)
    for M in (8,16,32):
        for _ in range(200):
            A=[i+rng.randrange(2)*(M//2) for i in rng.sample(range(M//2),rng.randrange(3,M//2+1))]
            C=[i+rng.randrange(2)*(M//2) for i in rng.sample(range(M//2),3)]
            e,c=records(A,M),records(C,M)
            j=rng.randrange(3,len(A)+1)
            U=[x+y for x,y in zip(e[j],shift(ring_mul(c[2],e[j-2]),1))]
            V=[x+y for x,y in zip(ring_mul(c[1],e[j-1]),shift(ring_mul(c[3],e[j-3]),1))]
            rhs=sub(ring_mul(U,conj(e[j-1])),shift(ring_mul(c[3],ring_mul(e[j-2],conj(V))),1))
            assert defect(e,j)==rhs
            identities+=1
    e=records((3,4,5,14,7),16)
    assert [sum(x*x for x in row) for row in e]==[1,5,4,4,5,1]
    print(f'{triples} triple reconstructions; {identities} elimination identities: passed')


if __name__=='__main__':
    main()
