#!/usr/bin/env python3
"""Count characteristic-0 collisions -> read off d*, the max torsion-coset dimension.

torsion_coset_formulation.md Proposition C: the char-0 collisions of order dividing
n number sum_i n^{d_i} over maximal torsion cosets, with the coset count bounded
independently of n (Laurent + Martinez + Schefer). So

        #(non-diagonal char-0 collisions)  =  Theta(n^{d*}) ,

and d* is read off the scaling exponent. This is the finite computation that turns
Proposition C from measured into proved-modulo-the-exponent.

A collision is a pair of distinct 3-multisets A,B of n-th roots of unity with
  e1(A) = e1(B)  and  e2(A) = e2(B)   (equivalently equal first two POWER sums),
necessarily with e3(A) != e3(B) since 3 elements are fixed by 3 power sums.
Arithmetic is exact in Z[x]/(x^{n/2}+1).
"""
import sys, itertools
from collections import defaultdict

def red(vec_pairs, n):
    """reduce sum of zeta^e (with multiplicity) into Z[x]/(x^{n/2}+1)"""
    d = n//2; out = [0]*d
    for e, c in vec_pairs:
        e %= n; s = 1
        if e >= d: e -= d; s = -1
        out[e] += s*c
    return tuple(out)

def census(n):
    tri = list(itertools.combinations_with_replacement(range(n), 3))
    buckets = defaultdict(list)
    for A in tri:
        p1 = red([(a, 1) for a in A], n)              # sum zeta^a
        p2 = red([(2*a, 1) for a in A], n)            # sum zeta^{2a}
        buckets[(p1, p2)].append(A)
    pairs = 0; big = []
    for k, v in buckets.items():
        if len(v) > 1:
            pairs += len(v)*(len(v)-1)//2
            big.append(len(v))
    return len(tri), pairs, sorted(big, reverse=True)[:5]

if __name__ == "__main__":
    import math
    print("char-0 collisions: distinct 3-multisets of mu_n with equal first two power sums\n")
    print(f"{'n':>5} {'#3-multisets':>13} {'#colliding pairs':>17} {'/n^2':>9} {'/n^3':>9} "
          f"{'top bucket sizes':>20}")
    prev = None
    for k in range(3, int(sys.argv[1]) if len(sys.argv) > 1 else 8):
        n = 1 << k
        tot, pairs, big = census(n)
        r = f"{pairs/n**2:.4f}" if pairs else "0"
        r3 = f"{pairs/n**3:.5f}" if pairs else "0"
        ex = ""
        if prev and prev[1] > 0 and pairs > 0:
            ex = f"   exponent vs prev: {math.log2(pairs/prev[1]):.2f}"
        print(f"{n:>5} {tot:>13} {pairs:>17} {r:>9} {r3:>9} {str(big):>20}{ex}", flush=True)
        prev = (n, pairs)
    print("\nexponent 2.00 per doubling => d* = 2;  3.00 => d* = 3")
