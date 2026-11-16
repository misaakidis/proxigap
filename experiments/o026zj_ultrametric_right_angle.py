#!/usr/bin/env python3
"""o026zj -- the ultrametric right angle between the code and an error: integral interpolation.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 13.  Runtime about 20 seconds,
standard library only.  At the prime above 2, v(zeta^a - zeta^b) = 2^(v_2(a - b)) for a != b.
For a k-set Y of exponents, L_y(x) = prod_{y' != y} (x - y')/(y - y') is the Lagrange basis.

Claims encoded by the asserts ([T], exhaustive over all k-sets).
1. Every L_y is 2-adically integral at every point of mu_N exactly when Y is a transversal of
   the residue classes modulo k (one point in each coset of the subgroup of order N/k):
   (N, k) = (16, 2), (16, 4), (16, 8), (32, 4); the numbers of such Y are 64, 256, 256, 4096.
2. [M] N = 32, k = 8: the share of random agreement sets that meet every class modulo k is
   below 35% at size 12 and above 95% at size 24 (seeded).

The prize is not proved.
"""
import itertools
import random


def d(a, b, N):
    x = (a - b) % N
    return x & -x


def integral(Y, N):
    for y in Y:
        den = sum(d(y, yy, N) for yy in Y if yy != y)
        for x in range(N):
            if x in Y:
                continue
            if sum(d(x, yy, N) for yy in Y if yy != y) < den:
                return False
    return True


if __name__ == "__main__":
    for N, k, want in ((16, 2, 64), (16, 4, 256), (16, 8, 256), (32, 4, 4096)):
        good = 0
        for Y in itertools.combinations(range(N), k):
            tr = len({y % k for y in Y}) == k
            it = integral(Y, N)
            assert tr == it, (N, k, Y)
            good += it
        assert good == want, (N, k, good)
        print(f"1  N={N} k={k}: integral <=> transversal for every k-set; {good} transversals")
    rnd = random.Random(2)
    N, k = 32, 8
    share = {}
    for a in (12, 24):
        share[a] = sum(len({s % k for s in rnd.sample(range(N), a)}) == k for _ in range(2000)) / 2000
    assert share[12] < 0.35 and share[24] > 0.95, share
    print(f"2  N=32 k=8: agreement sets meeting every class: {share}")
    print("PASS")
