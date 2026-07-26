#!/usr/bin/env python3
"""Measure the tower increments F_v - F_{v-1} at a fixed prime.

`c1_inspiration_menu.md:145-158` (item 6, "Tower martingale") proposes:
    F_v(p) = log(1 + Exc(2^v; p)),  measure increments at fixed p-column.
    "IF increments are uniformly bounded ('new relations are sparse'), Azuma along
     the tower concentrates for individual primes -- a proof shape that dodges the
     banked obstruction."
The hypothesis has never been measured.  `partial_c1_dispersion_route.md:41-44`
separately measures the fold filtration to be "carry-coupled, not a product" and to
"factor the WRONG index", so a negative here is expected but not established.

At fixed p the tower runs v = 2 .. v_2(p-1).  The in-window rung is n ~ sqrt(p);
smaller v sits ABOVE the window (p >> n^2, few collisions), larger v BELOW it
(p << n^2, melted).  The increments across that crossing are the object.

Usage: python3 experiments/tower_increments.py [vmax]
"""
import math, sys
from collections import defaultdict
from itertools import combinations_with_replacement

def v2(m):
    k = 0
    while m % 2 == 0: m //= 2; k += 1
    return k

def mu(n, p):
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if pow(g, n//2, p) != 1 and pow(g, n, p) == 1:
            return [pow(g, i, p) for i in range(n)]

def exc(n, p):
    U = mu(n, p)
    d = defaultdict(int)
    for A in combinations_with_replacement(U, 3):
        a, b, c = A
        o = 6
        if a == b == c: o = 1
        elif a == b or b == c or a == c: o = 3
        d[((a+b+c) % p, (a*a+b*b+c*c) % p)] += o
    return sum(v*v for v in d.values()) - (6*n**3 - 9*n**2 + 4*n)

if __name__ == "__main__":
    vmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    PRIMES = [257, 769, 3329, 7681, 12289, 40961, 65537]
    print(f"{'p':>7} {'v2(p-1)':>8} {'in-win v':>9}   " +
          "  ".join(f"v={v}" for v in range(2, vmax+1)))
    for p in PRIMES:
        k = min(v2(p-1), vmax)
        win = round(math.log2(math.sqrt(p)))
        E, F = {}, {}
        for v in range(2, k+1):
            E[v] = exc(2**v, p)
            F[v] = math.log(1 + E[v])
        print(f"{p:>7} {v2(p-1):>8} {win:>9}   " +
              "  ".join(f"{E.get(v,'-'):>10}" for v in range(2, vmax+1)))
        inc = [f"{F[v]-F[v-1]:6.2f}" for v in range(3, k+1)]
        print(f"{'':>7} {'':>8} {'increments':>9}   " + "        ".join(inc))
