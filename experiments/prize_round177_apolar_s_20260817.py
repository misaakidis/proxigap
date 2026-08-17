"""ROUND 177 section 4 -- the apolar invariant s of the crystal syndromes.

list = # monic split-in-mu_n elements of F^perp of degree <= d, where F^perp = (g_1,g_2) is the
apolar ideal of the moment functional, s = deg g_1, deg g_2 = d+2-s (Macaulay: binary apolar
ideals are complete intersections).  Measures s for every crystal, to test whether the Prony/
apolar rank can detect them.  RESULT: it cannot -- s = (d+1)/2 for every crystal, identical to a
random syndrome, with g_1 having ZERO roots in mu_n.
"""
import numpy as np
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prize_round174_involution_crystals_20260817 import (is_prime, rootn, polymul, nullspace)


def apolar_s(W, d, p):
    """least s with a nonzero g of degree s such that Lambda(g X^j) = 0 for all j <= d-s."""
    for s in range(1, d + 2):
        rows = [[W[i + j + 1] % p for i in range(s + 1)] for j in range(0, d - s + 1)]
        if not rows:
            return s, None
        ns = nullspace(rows, s + 1, p)
        if ns:
            return s, ns[0]
    return None, None


def crystal_W(n, k, p, L, mode, rng):
    d, m, y0 = n - k - 1, (n - k - 1) // 2, L[0]
    if mode == "antipodal":
        blocks = [[0] * (2 * i) + [1] for i in range(m + 1)]
    else:
        c = L[mode]
        blocks = []
        for i in range(m + 1):
            b = [1]
            for _ in range(i):
                b = polymul(b, [c % p, 0, 1], p)
            blocks.append([0] * (m - i) + b)
    fam = [polymul([(-y0) % p, 1], b, p) for b in blocks]
    rows = [[(P[j] if j < len(P) else 0) for j in range(d + 1)] for P in fam]
    ns = nullspace(rows, d + 1, p)
    W = [0] * (d + 1)
    for b in ns:
        t = int(rng.integers(1, p))
        W = [(x + t * y) % p for x, y in zip(W, b)]
    return [0] + W


if __name__ == "__main__":
    for (n, k) in ((16, 8), (32, 16), (64, 32)):
        p = next(q for q in range(10 ** 5, 10 ** 5 + 80000) if q % n == 1 and is_prime(q))
        L = [pow(rootn(p, n), i, p) for i in range(n)]
        d = n - k - 1
        rng = np.random.default_rng(5)
        print(f"\nn={n} k={k} d={d} p={p}   generic s = ceil((d+2)/2) = {-(-(d + 2) // 2)}")
        for mode in ["antipodal", 1, 3]:
            W = crystal_W(n, k, p, L, mode, rng)
            s, g = apolar_s(W, d, p)
            roots = [x for x in L
                     if sum(g[i] * pow(x, i, p) for i in range(len(g))) % p == 0] if g else []
            tag = "antipodal" if mode == "antipodal" else f"inversion c=a^{mode}"
            print(f"  {tag:>18}: s = {s}   deg g_2 = {d + 2 - s}   "
                  f"g_1 roots in mu_n: {len(roots)} of {s}  -> "
                  f"{'SPLITS (impure)' if len(roots) == s else 'does NOT split (pure)'}")
        Wr = [0] + [int(rng.integers(0, p)) for _ in range(d + 1)]
        print(f"  {'random W':>18}: s = {apolar_s(Wr, d, p)[0]}")
