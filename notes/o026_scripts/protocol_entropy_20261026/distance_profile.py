"""Parametric distance-security curve and exact one-error attack audit.

Companion to section 25 of RSB_SIMPLE_GLASSES_STARK_20261026.md.
No fixed distance threshold is assumed. The curve applies to the ideal
interactive binary-fold verifier under the explicit section 25 hypotheses.
The horizon check exhausts all 625 words over F_5 at n=4,k=2 and compares
the upper curve with the exact one-fold adaptive optimum. It also checks
the explicit one-error attack, including its exact query requirement.
Runtime: seconds. No longer scratch computation is used.

With no arguments, run the checks. Example curve:
  python3 distance_profile.py --n 8 --k 4 --q 17 --queries 8
Field/domain validity beyond the explicit subgroup divisibility check is
a caller obligation; this script does not certify primality or construct
arbitrary finite fields.
"""

import argparse
from fractions import Fraction
from itertools import product
from math import log2

from anchor_packing import bound_curve, distance_bound


def one_error_attack(n, q, t):
    assert n >= 4 and q > 1 and t >= 1
    return Fraction(1,q)+Fraction(q-1,q)*Fraction(n-2,n)**t


def required_attack_queries(n, q, bits):
    """Least t>=1 for which this attack does not exceed 2^-bits.

    This is only a necessary query count for safety against this attack.
    Return None if no finite query count meets the target.
    """
    target = Fraction(1,1<<bits)
    if Fraction(1,q) >= target:
        return None
    high = 1
    while one_error_attack(n,q,high) > target:
        high *= 2
    low = 1
    while low < high:
        mid = (low+high)//2
        if one_error_attack(n,q,mid) <= target:
            high = mid
        else:
            low = mid+1
    return low


def check_horizon():
    q,n,k,root = 5,4,2,2
    xs = [pow(root,j,q) for j in range(n)]
    code = [tuple((a+b*x)%q for x in xs) for a,b in product(range(q),repeat=2)]
    inv2 = pow(2,-1,q)
    for t in (1,2,5,17):
        values,scale = bound_curve(n,k,q,t,precision=128)
        max_by_errors = [Fraction(0) for _ in range(n+1)]
        for f in product(range(q),repeat=n):
            errors = min(sum(x != y for x,y in zip(f,c)) for c in code)
            e = [(f[j]+f[j+2])*inv2%q for j in range(2)]
            o = [(f[j]-f[j+2])*inv2*pow(xs[j],-1,q)%q for j in range(2)]
            # A terminal commitment must be constant. The optimal constant
            # maximizes matching pair mass after seeing the fresh gamma.
            exact = Fraction(0)
            for gamma in range(q):
                folded = [(e[j]+gamma*o[j])%q for j in range(2)]
                score = max(sum(z==c for z in folded) for c in range(q))
                exact += Fraction(score,2)**t/q
            assert exact <= Fraction(values[n-errors],scale)
            max_by_errors[errors] = max(max_by_errors[errors],exact)
        # Uniform guarantees at every threshold, not only exact-distance words.
        for d in range(n+1):
            worst = max(max_by_errors[d:])
            assert worst <= Fraction(values[n-d],scale)
        assert Fraction(values[n],scale) == 1
        # A one-position error has exactly the stated acceptance probability.
        f = [0,0,0,1]
        e = [(f[j]+f[j+2])*inv2%q for j in range(2)]
        o = [(f[j]-f[j+2])*inv2*pow(xs[j],-1,q)%q for j in range(2)]
        actual = sum((Fraction(sum((e[j]+gamma*o[j])%q==0
                                  for j in range(2)),2)**t/q
                      for gamma in range(q)),Fraction(0))
        assert actual == one_error_attack(n,q,t)
        print(f'n=4,k=2,q=5,t={t}: all 625 words and every distance threshold pass.')
    assert distance_bound(4,2,5,5,Fraction(1,8),precision=128) == distance_bound(4,2,5,5,Fraction(1,4),precision=128)
    assert required_attack_queries(8,17,5) is None
    for n,q,bits in ((4,17,2),(8,257,4),(16,257,6)):
        needed = required_attack_queries(n,q,bits)
        assert needed is not None
        assert one_error_attack(n,q,needed) <= Fraction(1,1<<bits)
        if needed > 1:
            assert one_error_attack(n,q,needed-1) > Fraction(1,1<<bits)
    print('Exact one-error attack and necessary query thresholds pass.')


def check_bls_curve():
    n,k,t = 1024,512,190
    q = int('73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001',16)
    values,scale = bound_curve(n,k,q,t)
    assert values[n] == scale
    assert values[n-497]*(1<<128) <= scale
    assert values[n-496]*(1<<128) > scale
    attack = one_error_attack(n,q,t)
    assert attack <= Fraction(values[n-1],scale)
    assert required_attack_queries(n,q,128) == 45382
    for errors in (0,1,128,256,384,496,497,512):
        upper = Fraction(values[n-errors],scale)
        print(f'errors>={errors}, certified bits={-log2(upper):.6f}')
    print(f'One-error attack probability at t=190: {float(attack):.12f}; '
          '128-bit safety against this attack requires t>=45382.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n',type=int)
    parser.add_argument('--k',type=int)
    parser.add_argument('--q',type=int)
    parser.add_argument('--queries',type=int)
    parser.add_argument('--precision',type=int,default=256)
    parser.add_argument('--regression',action='store_true',
                        help='also check the 1024-point BLS distance curve')
    args = parser.parse_args()
    parameters = (args.n,args.k,args.q,args.queries)
    if all(x is None for x in parameters):
        check_horizon()
        if args.regression:
            check_bls_curve()
        return
    if any(x is None for x in parameters):
        parser.error('--n, --k, --q, --queries are required together')
    if (args.n < 4 or args.n & (args.n-1) or args.k < 2
            or args.k & (args.k-1) or args.k > args.n//2
            or args.queries < 1 or args.precision < 1):
        parser.error('need powers of two n,k, 2<=k<=n/2, queries>=1, precision>=1')
    if args.q <= 1 or args.q%2 == 0 or (args.q-1)%args.n:
        parser.error('need odd q with n dividing q-1; field validity remains a caller obligation')
    values,scale = bound_curve(args.n,args.k,args.q,args.queries,args.precision)
    print('errors,distance,acceptance_upper,certified_bits')
    # No word can be farther than (n-k)/n: interpolate any k positions.
    for errors in range(args.n-args.k+1):
        upper = Fraction(values[args.n-errors],scale)
        bits = -log2(upper) if upper else float('inf')
        print(f'{errors},{Fraction(errors,args.n)},{upper},{bits:.6f}')


if __name__ == '__main__':
    main()
