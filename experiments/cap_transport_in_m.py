#!/usr/bin/env python3
"""Does the fibre cap mechanism transport in m?

At m = 3, w = 2 the cap theorem (notes/the_fibre_cap_theorem.md) says: fixing one structural
parameter (a 2-subset's ratio r, or its product c) pins the syndrome equations to a QUADRATIC, so
at most 2 multisets over a syndrome share that parameter.

The general setting (notes/HANDOFF_2026-07-21.md (R*)) is m-subsets of mu_n with prescribed
E_w = (p_1, ..., p_w).  The dimension count is m - w free directions, so fixing ONE parameter
leaves m - w - 1.  At (m,w) = (3,2) that is 0 -- which is exactly why the cap closes.  For m >= 4
at w = 2 it is positive, and the prediction is

        cap_m(r)  ~  n^{m-3}       (no cap at all for m >= 4).

TWO THINGS ARE MEASURED HERE.

(A) NEGATIVE TEST.  cap_m(r) := max over z of #{m-subsets S of mu_n : syn(S) = z, S contains a
    2-subset of ratio r}, for the two PINNED ratios r = -1 and r = i (the ones that give absolute
    caps 1 and 2 at m = 3) and for a generic r.  Compare against n^{m-3}.

(B) POSITIVE TEST -- what DOES transport.  Fixing the shape of all but one element,
    S = {x, r_2 x, ..., r_{m-1} x, y}, and writing R = 1 + r_2 + ... + r_{m-1},
    Q = 1 + r_2^2 + ... + r_{m-1}^2, elimination of y = e_1 - xR against p_2 gives

        x^2 (Q + R^2)  -  2 e_1 R x  +  (e_1^2 - p_2)  =  0 ,

    a QUADRATIC IN x whose degree is 2 for EVERY m.  So the degree is m-independent -- but the
    stratification is over n^{m-2} shapes, which is why it buys nothing.  Verified here.

Usage:  python3 cap_transport_in_m.py negative <n> <mmax>
        python3 cap_transport_in_m.py positive <n> <mmax>
"""
import sys
from collections import defaultdict
from itertools import combinations
from math import comb

from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu


def window(n):
    return [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]


def syn(S, p):
    return (sum(S) % p, sum(x * x for x in S) % p)


def cap_for_ratio(U, p, r, m):
    """max_z #{m-subsets over z containing a 2-subset of ratio r}."""
    n = len(U)
    Us = set(U)
    buckets = defaultdict(set)
    for x in U:
        y = x * r % p
        if y == x or y not in Us:
            continue
        rest = [u for u in U if u != x and u != y]
        for T in combinations(rest, m - 2):
            S = (x, y) + T
            buckets[syn(S, p)].add(frozenset(S))
    return max((len(v) for v in buckets.values()), default=0)


def negative(n, mmax):
    p = window(n)[0]
    U = [int(x) for x in mu(n, p)]
    i4 = next(x for x in U if x * x % p == p - 1)
    gen = next(x for x in U if x not in (1, p - 1, i4, p - i4))
    print(f"n = {n}, p = {p}   (w = 2 syndrome (p_1, p_2); free dimension after fixing r is m - 3)")
    print(f"{'m':>3} {'r = -1':>9} {'r = i':>9} {'r generic':>11} {'n^(m-3)':>10} "
          f"{'#m-subsets w/ that pair':>24}")
    for m in range(3, mmax + 1):
        a = cap_for_ratio(U, p, p - 1, m)
        b = cap_for_ratio(U, p, i4, m)
        c = cap_for_ratio(U, p, gen, m)
        print(f"{m:3d} {a:9d} {b:9d} {c:11d} {n**(m-3):10d} {n*comb(n-2, m-2):24d}")
        sys.stdout.flush()


def positive(n, mmax):
    """Verify the m-independent quadratic: fix r_2..r_{m-1}, count solutions x."""
    p = window(n)[0]
    U = [int(x) for x in mu(n, p)]
    Us = set(U)
    print(f"n = {n}, p = {p}   fixing the shape of m-1 elements: x^2(Q+R^2) - 2 e1 R x + (e1^2-p2) = 0")
    print(f"{'m':>3} {'shapes tested':>14} {'max #S per (shape,z)':>21} {'predicted':>10}")
    import random
    rng = random.Random(12345)
    for m in range(3, mmax + 1):
        worst = 0
        tested = 0
        for _ in range(400):
            rs = [rng.choice(U) for _ in range(m - 2)]
            R = (1 + sum(rs)) % p
            Q = (1 + sum(r * r for r in rs)) % p
            buckets = defaultdict(set)
            for x in U:
                elts = [x] + [x * r % p for r in rs]
                if len(set(elts)) != m - 1:
                    continue
                e1_partial = sum(elts) % p
                for y in U:
                    if y in set(elts):
                        continue
                    S = tuple(sorted(elts + [y]))
                    buckets[syn(S, p)].add(S)
            if buckets:
                tested += 1
                worst = max(worst, max(len(v) for v in buckets.values()))
        print(f"{m:3d} {tested:14d} {worst:21d} {2:10d}")
        sys.stdout.flush()


if __name__ == "__main__":
    mode, n, mmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    (negative if mode == "negative" else positive)(n, mmax)
