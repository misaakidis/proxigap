#!/usr/bin/env python3
"""Proof-attempt reduction: excess = R_3(F_p) - R_3(C) as a cubic-pencil
value-distribution count.

Reduction (exact, verified 7/7 below).  A size-3 multiset M in mu_s with
(e_1,e_2) = (u,v) is exactly a FULLY-SPLIT FIBER of the cubic pencil
    g_{u,v}(r) = r^3 - u r^2 + v r        (all three roots of g_{u,v}(r)=w lie in mu_s).
Let N(u,v) = sum over such multisets of their ordering-multiplicity.  Then
    R_3(F_p) = sum_{u,v} N(u,v)^2,   D_3 + [3|s](4s^2-12s) = R_3(C) = sum_M ord(M)^2 + cube,
so
    excess(p,s) = sum_{u,v} N(u,v)^2  -  sum_M ord(M)^2  -  [3|s](4s^2-12s).
Equivalently the excess is carried by (u,v) with M(u,v) >= 2 full fibers, i.e. by
cubics g_{u,v} that take TWO distinct values each 3 times on mu_s.

Over C (route1a) M(u,v) <= 1 for 3 not | s (the map multiset -> (e_1,e_2) is
INJECTIVE), so excess = 0.  The excess is exactly the mod-p acquisition of a
second fully-split fiber -- a value-distribution degeneration of the cubic pencil
mod p.  This script verifies the reduction is exact.
"""

import numpy as np
from collections import defaultdict, Counter
from itertools import combinations_with_replacement
from math import factorial


def primroot(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def mu(p, s):
    g = primroot(p)
    h = pow(g, (p - 1) // s, p)
    out, x = [], 1
    for _ in range(s):
        out.append(x)
        x = x * h % p
    return sorted(set(out))


def ordmult(tri):
    c = Counter(tri)
    d = 6
    for v in c.values():
        d //= factorial(v)
    return d


def check(p, s):
    M = mu(p, s)
    a = np.array(M, dtype=np.int64)
    A, B, C = a[:, None, None], a[None, :, None], a[None, None, :]
    keys = (((A + B + C) % p) * p + (A * A + B * B + C * C) % p).ravel()
    _, cnts = np.unique(keys, return_counts=True)
    R3 = int((cnts ** 2).sum())
    D3 = s * (s - 1) * (s - 2) * 6 + 9 * s * (s - 1) + s
    cube = (4 * s * s - 12 * s) if s % 3 == 0 else 0
    excess = R3 - D3 - cube
    # reduction
    Nuv = defaultdict(int)
    selfsq = 0
    for tri in combinations_with_replacement(M, 3):
        e1 = sum(tri) % p
        e2 = sum(x * x for x in tri) % p
        o = ordmult(tri)
        Nuv[(e1, e2)] += o
        selfsq += o * o
    R3b = sum(n * n for n in Nuv.values())
    excess_red = R3b - selfsq - cube
    n_bad_uv = sum(1 for uv, n in Nuv.items()
                   if n > max(ordmult(m) for m in [()]) and False)  # placeholder
    # count (u,v) with >=2 fibers: N(u,v) exceeds a single multiset's max ord (6)
    ge2 = sum(1 for n in Nuv.values() if n > 6)
    return excess, excess_red, (R3 == R3b), ge2


if __name__ == "__main__":
    print(f"{'p':>6}{'s':>4}{'excess':>9}{'reduction':>11}{'match':>7}"
          f"{'#(u,v):M>=2':>12}")
    ok_all = True
    for p, s in [(37, 6), (101, 10), (313, 24), (577, 24), (421, 28),
                 (881, 40), (5857, 96)]:
        e, er, ok, ge2 = check(p, s)
        ok_all = ok_all and (e == er) and ok
        print(f"{p:>6}{s:>4}{e:>9}{er:>11}{str(e == er):>7}{ge2:>12}")
    print(f"\nreduction exact on all cases: {ok_all}")
    print("excess = sum_{u,v} N(u,v)^2 - sum_M ord(M)^2 - [3|s](4s^2-12s)")
    print("carried by (u,v) with >=2 fully-split fibers of g_{u,v}(r)=r^3-ur^2+vr.")
