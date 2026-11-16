"""Exact audit for the quadratic valuation law and middle conjugacy.
Runtime: seconds, stdlib only. Algebraic proofs are in scratchpad/MIDDLE_CONJUGACY_AUDIT_20261116.md.
The law holds for arbitrary U,V, not merely locators. Central coefficient
checks cover every pair-free set at N<=16 and seeded samples at N=32,64,128.
The fixed N=64 example disproves odd-product first-digit nonvanishing.
No general BCH+1 or prize conclusion is claimed.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'experiments'))
from binary_carry_proof_audit import records,shift,valuation,energy
from itertools import product
from random import Random
from math import inf
import json

def conjugate(a):
    return [a[0]]+[-x for x in reversed(a[1:])]

def combine(U,V):
    return [c for pair in zip(U,V) for c in pair]

def predicted(U,V):
    u,v=valuation(U),valuation(V)
    return 2*min(u,v)+(u==v and u!=inf)

def central(T,N):
    n=len(T);assert n>0 and n%2==0
    a=records(T,N)[n//2];U,V=a[::2],a[1::2]
    S=sum(T);s=S//2
    if S%2:
        assert U==shift(conjugate(V),s)
        assert V==shift(conjugate(U),s)
        assert energy(U)==energy(V)
        assert bool(any(U))==bool(any(V))
        if any(U):assert valuation(a)==2*valuation(U)+1
        j=n//2
        if j&(j-1)==0:assert valuation(a)==1
    else:
        assert U==shift(conjugate(U),s)
        assert V==shift(conjugate(V),s-1)
        if any(U) and any(V):
            assert valuation(U)%2!=valuation(V)%2
    assert valuation(a)==predicted(U,V)
    if any(a):assert valuation(a)%2==S%2
    return a,U,V

def main():
    rng=Random(20261114);arbitrary=0
    for N in (4,8,16,32,64,128):
        d=N//4
        for _ in range(300):
            U=[rng.randrange(-8,9) for _ in range(d)]
            V=[rng.randrange(-8,9) for _ in range(d)]
            assert valuation(combine(U,V))==predicted(U,V)
            arbitrary+=1
        # Include equal depths well beyond the first mod-2 digit.
        for v in range(12):
            U=[1]+[0]*(d-1)
            for _ in range(v):U=[x-y for x,y in zip(U,shift(U,1))]
            V=shift(U,3)
            assert valuation(combine(U,V))==2*v+1
            arbitrary+=1
    exhaustive=0;odd=0
    for N in (4,8,16):
        d=N//2
        for choices in product((0,1,2),repeat=d):
            T=[i+(d if c==2 else 0) for i,c in enumerate(choices) if c]
            if not T or len(T)%2:continue
            central(T,N);exhaustive+=1;odd+=sum(T)%2
    sampled=0
    for N in (32,64,128):
        d=N//2
        for _ in range(400):
            n=2*rng.randrange(1,d//2+1)
            T=[a+rng.randrange(2)*d for a in rng.sample(range(d),n)]
            central(T,N);sampled+=1
    # The j-power-of-two depth-one statement also holds for multisets.
    multiset=0
    for N in (8,16,32):
        for j in (1,2,4,8):
            for _ in range(20):
                T=[rng.randrange(N) for _ in range(2*j)]
                if sum(T)%2==0:T[0]=(T[0]+1)%N
                central(T,N);multiset+=1
    T=[0,1,2,3,4,6,7,8,10,13,14,15,18,20,22,23,24,25,26,28,29,31]
    a,U,V=central(T,64)
    assert sum(T)==329 and len(T)==22
    assert all(c%2==0 for c in a)
    assert (valuation(U),valuation(V),valuation(a))==(16,16,33)
    assert energy(a)==90565272
    assert a==[-2144,-2246,-2318,-2352,-2388,-2388,-2352,-2318,
               -2246,-2144,-2044,-1910,-1756,-1596,-1412,-1210,
               -1010,-796,-574,-348,-122,122,348,574,796,1010,
               1210,1412,1596,1756,1910,2044]
    assert (arbitrary,exhaustive,odd,sampled,multiset)==(1872,3324,1620,1200,240)
    print(json.dumps(dict(arbitrary_quadratic=arbitrary,exhaustive_middle=exhaustive,
                         exhaustive_odd_product=odd,sampled_middle=sampled,
                         multiset_power_two=multiset,all_passed=True)))
    print(json.dumps(dict(counterexample_N=64,n=22,j=11,exponent_sum=329,
                         child_depths=[16,16],parent_depth=33,energy=energy(a))))

if __name__=='__main__':main()
