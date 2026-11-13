#!/usr/bin/env python3
"""Section 28: Galois ideal criterion and nonsplit-prime counterexamples.
Exact stdlib arithmetic. Checks all normalized N=8 minors of sizes 2,3,4;
N=16 size-four routing census; runtime seconds. Finite evidence only.
"""
from itertools import combinations
from math import gcd
from functools import reduce
from binary_carry_chebotarev_audit import minor, norm, galois
from binary_carry_classical_audit import ring_mul
from binary_carry_routing_audit import live, class_sizes_ok


def quotient_numerator(a, u):
    N=2*len(a)
    adj=[1]+[0]*(len(a)-1)
    for v in range(3,N,2):
        adj=ring_mul(adj,galois(a,v))
    return ring_mul(galois(a,u),adj)


def main():
    a=minor((0,1,3),(0,1,3),8)
    assert a==[0,-2,2,2] and norm(a)==144
    assert quotient_numerator(a,7)==[48,96,0,96]
    b=minor((0,1,3),(0,1,7),16)
    assert norm(b)==784
    checks=0
    for n in (2,3,4):
        subs=[(0,)+s for s in combinations(range(1,8),n-1)]
        for T in subs:
            for B in subs:
                a=minor(T,B,8)
                if not any(a):continue
                h=norm(a)
                invariant=all(all(x%h==0 for x in quotient_numerator(a,u)) for u in (7,5))
                content=reduce(gcd,a)
                while content%2==0:content//=2
                assert (h & (h-1)==0)==(invariant and content==1)
                checks+=1
    scalar=[3,0,0,0]
    assert norm(scalar)==81
    assert all(quotient_numerator(scalar,u)==[81,0,0,0] for u in (7,5))
    counts=[0,0,0,0]
    subs=[(0,)+s for s in combinations(range(1,16),3)]
    for T in subs:
        for B in subs:
            r=live(T,B,16)
            ok=class_sizes_ok(T,B,16)
            assert bool(r)==ok
            if not r:
                assert not any(minor(T,B,16))
                counts[0]+=1
            elif not any(minor(T,B,16)):
                counts[1]+=1
            else:
                counts[2]+=1
            counts[3]+=1
    assert counts==[17825,1152,188048,207025]
    print(f'{checks} Galois criteria passed; routing counts {counts}')
    print('Nonsplit norm factors 3 at N=8 and 7 at N=16 verified')


if __name__=='__main__':
    main()
