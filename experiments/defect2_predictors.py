#!/usr/bin/env python3
"""Is the defect-2 stratum predictable from p?

STRUCTURE (exact).  A defect-2 collision has an antipodal pair in one triple:
A = {x, -x, z}.  Then
        e1(A) = z ,      e2(A) = -x^2 + xz - xz = -x^2 ,
so e1 depends ONLY on z and e2 ONLY on x^2 -- completely decoupled.  Scaling by
lambda in mu_n sends (e1,e2) -> (lambda e1, lambda^2 e2), so normalise z = 1 and put
w = (x/z)^2 in mu_{n/2}.  Hence

    defect-2 orbits  <->  { w in mu_{n/2} : the fibre over (e1,e2) = (1,-w)
                            contains a triple OTHER than {sqrt w, -sqrt w, 1} } .

That is only n/2 candidates per prime and costs O(n^2) to decide -- cheap enough for
FULL windows up to n = 512, versus the O(n^3) full collision census.

Usage: python3 experiments/defect2_predictors.py [n ...]
"""
import sys
from collections import defaultdict, Counter

def isprime(m):
    if m < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if m % q == 0: return m == q
    d, r = m-1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, m)
        if x in (1, m-1): continue
        for _ in range(r-1):
            x = x*x % m
            if x == m-1: break
        else: return False
    return True

def mu(n, p):
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if pow(g, n//2, p) != 1 and pow(g, n, p) == 1:
            return g, [pow(g, i, p) for i in range(n)]

def defect2_set(n, p):
    """Exponents j (base g) with w = g^{2j} admitting an extra triple."""
    g, U = mu(n, p)
    idx = {v: i for i, v in enumerate(U)}
    Uset = set(U)
    # bucket all 3-multisets with e1 = 1 by e2
    buckets = defaultdict(set)
    for a in range(n):
        ya = U[a]
        for b in range(a, n):
            yb = U[b]
            yc = (1 - ya - yb) % p
            if yc not in Uset: continue
            c = idx[yc]
            if c < b: continue                      # multiset, keep a<=b<=c
            e2 = (ya*yb + ya*yc + yb*yc) % p
            buckets[e2].add((a, b, c))
    out = []
    for j in range(n // 2):
        w = U[2 * j]
        if len(buckets.get((-w) % p, ())) >= 2:
            out.append(j)
    return out, n // 2

def legendre(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return 0 if r == 0 else (1 if r == 1 else -1)

if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [16, 32, 64, 128]
    for n in ns:
        W = [q for q in range(n*n+1, 4*n*n, n) if isprime(q)]
        print(f"\n=== n = {n}   ({len(W)} window primes, {n//2} candidate w per prime) ===")
        print(f"{'p':>8} {'|W2|':>5} {'p%3':>4} {'p%8':>4} {'p%16':>5} {'p%(2n)':>7} "
              f"{'(2|p)':>6} {'(3|p)':>6} {'cub2':>5}   w-exponents")
        tally = Counter()
        for p in W:
            js, tot = defect2_set(n, p)
            tally[len(js)] += 1
            cub = pow(2, (p-1)//3, p) if p % 3 == 1 else -1
            cub = 1 if cub == 1 else (0 if cub == -1 else 2)
            print(f"{p:>8} {len(js):>5} {p%3:>4} {p%8:>4} {p%16:>5} {p%(2*n):>7} "
                  f"{legendre(2,p):>6} {legendre(3,p):>6} {cub:>5}   "
                  f"{js if len(js) <= 12 else str(js[:12]) + '...'}")
        print(f"   |W2| distribution: {dict(sorted(tally.items()))}")
