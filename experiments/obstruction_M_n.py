#!/usr/bin/env python3
"""Build the obstruction integer M_n for small n = 2^v.

M_n = lcm of odd_part(G_△) over triangles of 3-subsets with G_△ > 1, where
G(A,B) = gcd(|N(Δ1)|, |N(Δ2)|) in Z[ζ_n].

Usage:
  python3 experiments/obstruction_M_n.py 16
"""
from __future__ import annotations

import math
import sys
import time
from collections import defaultdict
from itertools import combinations


def reduce_phi(f, n):
    m = n // 2
    g = list(f)
    while len(g) > m:
        lead_deg = len(g) - 1
        coef = g.pop()
        pos = lead_deg - m
        while len(g) <= pos:
            g.append(0)
        g[pos] -= coef
    while g and g[-1] == 0:
        g.pop()
    return g


def mul_poly(a, b):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def sub_poly(a, b):
    L = max(len(a), len(b))
    r = [0] * L
    for i in range(L):
        r[i] = (a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)
    return r


def add_zeta(exps, n):
    m = n // 2
    g = [0] * m
    for e in exps:
        e %= n
        if e < m:
            g[e] += 1
        else:
            g[e - m] -= 1
    return g


def int_det(M):
    A = [row[:] for row in M]
    n = len(A)
    sign = 1
    if n == 0:
        return 1
    for k in range(n - 1):
        piv = None
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = A[i][j] * A[k][k] - A[i][k] * A[k][j]
                if k > 0:
                    A[i][j] //= A[k - 1][k - 1]
            A[i][k] = 0
    return sign * A[n - 1][n - 1]


def norm_cyc(f, n):
    m = n // 2
    f = reduce_phi(f, n)
    Mat = [[0] * m for _ in range(m)]
    for j in range(m):
        prod = reduce_phi(mul_poly(f, [0] * j + [1]), n)
        for i, c in enumerate(prod):
            if i < m:
                Mat[i][j] = c
    return int_det(Mat)


def G_of(A, B, n):
    s1 = sub_poly(add_zeta(A, n), add_zeta(B, n))
    s2 = sub_poly(
        add_zeta([2 * e for e in A], n), add_zeta([2 * e for e in B], n)
    )
    n1, n2 = abs(norm_cyc(s1, n)), abs(norm_cyc(s2, n))
    if n2 == 0:
        return n1
    if n1 == 0:
        return n2
    return math.gcd(n1, n2)


def odd_part(m):
    m = abs(m)
    while m % 2 == 0:
        m //= 2
    return m if m else 1


def factor_primes(m):
    m = odd_part(m)
    fac = set()
    d = 3
    while d * d <= m:
        if m % d == 0:
            fac.add(d)
            while m % d == 0:
                m //= d
        d += 2
    if m > 1:
        fac.add(m)
    return fac


def compute_M(n: int) -> set[int]:
    t0 = time.time()
    triples = list(combinations(range(n), 3))
    N = len(triples)
    print(f"n={n}: #triples={N}", flush=True)
    edges = []
    for i in range(N):
        if i % 100 == 0 and i:
            print(
                f"  pairs i={i}/{N} edges={len(edges)} t={time.time()-t0:.1f}s",
                flush=True,
            )
        Ai = triples[i]
        for j in range(i + 1, N):
            g = G_of(Ai, triples[j], n)
            if odd_part(g) > 1:
                edges.append((i, j, g))
    print(f"  #odd edges={len(edges)}", flush=True)
    adj: dict[int, dict[int, int]] = defaultdict(dict)
    for i, j, g in edges:
        adj[i][j] = g
        adj[j][i] = g
    primes: set[int] = set()
    maxM = 1
    for i in adj:
        for j in adj[i]:
            if j <= i:
                continue
            for k in set(adj[i]) & set(adj[j]):
                if k <= j:
                    continue
                M = math.gcd(math.gcd(adj[i][j], adj[i][k]), adj[j][k])
                Mo = odd_part(M)
                if Mo > 1:
                    primes |= factor_primes(M)
                    maxM = max(maxM, Mo)
    print(f"  primes={sorted(primes)}")
    print(f"  max odd G_△={maxM}; n²={n*n}; all < n²? {all(q < n*n for q in primes)}")
    print(f"  done in {time.time()-t0:.1f}s", flush=True)
    return primes


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    compute_M(n)
