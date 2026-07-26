#!/usr/bin/env python3
"""Window statistics for Exc -- max is the WRONG statistic.

The window {p prime : p = 1 mod n, n^2 < p < 4n^2} has size ~ 3n/ln n (Dirichlet),
so it GROWS with n and max-over-window is biased upward.  `PROOF_PATH_conj_SA.md`
tests `Exc = Theta(n^3)` on the max.  This reports max, median and mean, and the
spread max/median -- whose growth in n distinguishes tail hypotheses:

    sub-Gaussian tail  e^{-c lambda^2}  ->  max - median ~ sqrt(log W) ~ sqrt(log n)
    exponential tail   e^{-c lambda}    ->  max - median ~ log W      ~ log n

Usage: python3 experiments/exc_window_statistics.py [nmax]
"""
import itertools, math, sys
from collections import defaultdict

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
        x = pow(a, (p-1)//n, p)
        if pow(x, n//2, p) != 1 and pow(x, n, p) == 1:
            return [pow(x, i, p) for i in range(n)]

def exc(n, p):
    U = mu(n, p)
    d = defaultdict(int)
    for t in itertools.product(U, repeat=3):
        d[(sum(t) % p, sum(x*x for x in t) % p)] += 1
    return sum(v*v for v in d.values()) - (6*n**3 - 9*n**2 + 4*n)

def median(v):
    s = sorted(v); k = len(s)
    return s[k//2] if k % 2 else (s[k//2-1] + s[k//2]) / 2

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    print(f"{'n':>5} {'|W|':>5} {'3n/lnn':>7} {'max/n^3':>9} {'med/n^3':>9} "
          f"{'mean/n^3':>9} {'max/med':>8}")
    rows = []
    n = 16
    while n <= nmax:
        W = [p for p in range(n*n+1, 4*n*n, n) if isprime(p)]
        E = [exc(n, p) for p in W]
        mx, md, mn = max(E), median(E), sum(E)/len(E)
        rows.append((n, mx, md))
        print(f"{n:>5} {len(W):>5} {3*n/math.log(n):>7.1f} {mx/n**3:>9.4f} "
              f"{md/n**3:>9.4f} {mn/n**3:>9.4f} {mx/md if md else float('nan'):>8.2f}")
        n *= 2
    print("\nlog-log growth exponents (max vs median):")
    for i in range(len(rows)-1):
        (n0,mx0,md0),(n1,mx1,md1) = rows[i], rows[i+1]
        a = math.log(mx1/mx0)/math.log(2)
        b = math.log(md1/md0)/math.log(2) if md0 else float('nan')
        print(f"  {n0:>4} -> {n1:<4}   max: n^{a:.2f}    median: n^{b:.2f}")
