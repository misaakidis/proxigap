"""ROUND 174/175 -- purity of the inversion crystals, and the n=32/64 scaling check.

R174 counted T's; the LIST is the number of distinct codewords.  They agree iff no codeword has
agreement >= k+2, i.e. iff the rung-2 T-count is 0.  This verifies that for the antipodal crystal
AND for the inversion crystals, so each family's C(n/2-1,(d-1)/2) sets T give that many DISTINCT
codewords -- the inversion crystals are genuine, not T-count artefacts.  Also forward-checks the
family at n = 32, 64 (every iota-symmetric T satisfies the rung-1 criterion).
"""
import random
import sys
import os
from itertools import combinations
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prize_round174_involution_crystals_20260817 import (is_prime, rootn, polymul,
                                                         poly_from_roots, nullspace)


def build_W(n, k, p, L, mode, rng):
    """syndrome annihilating the crystal band of the given involution."""
    d, m, y0 = n - k - 1, (n - k - 1) // 2, L[0]
    if mode == "antipodal":
        blocks = [[0] * (2 * i) + [1] for i in range(m + 1)]
        pair = lambda i: (i + n // 2) % n
    else:
        c = L[mode % n]
        blocks = []
        for i in range(m + 1):
            b = [1]
            for _ in range(i):
                b = polymul(b, [c % p, 0, 1], p)
            blocks.append([0] * (m - i) + b)
        pair = lambda i, ce=mode: (ce - i) % n
    fam = [polymul([(-y0) % p, 1], b, p) for b in blocks]
    rows = [[(P[j] if j < len(P) else 0) for j in range(d + 1)] for P in fam]
    ns = nullspace(rows, d + 1, p)
    W = [0] * (d + 1)
    for b in ns:
        t = rng.randrange(1, p)
        W = [(x + t * y) % p for x, y in zip(W, b)]
    return [0] + W, pair, len(ns)


if __name__ == "__main__":
    rng = random.Random(11)
    n, k = 16, 8
    d = n - k - 1
    p = next(q for q in range(10 ** 5, 10 ** 5 + 50000) if q % n == 1 and is_prime(q))
    L = [pow(rootn(p, n), i, p) for i in range(n)]
    print(f"n={n} p={p}: PURITY -- rung-2 must be 0 for the {comb(n//2-1,(d-1)//2)} T "
          f"to be that many CODEWORDS")
    for mode in ["antipodal", 1, 3, 5, 7]:
        W, pair, _ = build_W(n, k, p, L, mode, rng)
        r1 = sum(1 for T in combinations(range(n), d)
                 if sum(poly_from_roots([L[i] for i in T], p)[j] * W[j + 1]
                        for j in range(d + 1)) % p == 0)
        r2 = 0
        for T in combinations(range(n), d - 1):
            cT = poly_from_roots([L[i] for i in T], p)
            if all(sum(cT[j] * W[j + 1 + l] for j in range(d)) % p == 0 for l in range(2)):
                r2 += 1
        tag = "antipodal" if mode == "antipodal" else f"inversion c=a^{mode}"
        print(f"  {tag:>18}: rung-1 {r1:>3}   rung-2 {r2:>3}   "
              f"=> distinct codewords {r1 if r2 == 0 else '???'}")

    print("\nscaling: every iota-symmetric T satisfies the rung-1 criterion")
    for (n, k) in ((32, 16), (64, 32)):
        d, m = n - k - 1, (n - k - 1) // 2
        p = next(q for q in range(10 ** 6, 2 * 10 ** 6) if q % n == 1 and is_prime(q))
        L = [pow(rootn(p, n), i, p) for i in range(n)]
        for mode in ["antipodal", 1, 3]:
            W, pair, dim = build_W(n, k, p, L, mode, rng)
            reps = sorted({min(i, pair(i)) for i in range(n) if i != 0 and pair(i) != 0})
            fails = 0
            for _ in range(1500):
                I = rng.sample(reps, m)
                T = [0] + [i for r in I for i in (r, pair(r))]
                cT = poly_from_roots([L[i] for i in T], p)
                if sum(cT[j] * W[j + 1] for j in range(d + 1)) % p:
                    fails += 1
            tag = "antipodal" if mode == "antipodal" else f"inversion c=a^{mode}"
            print(f"  n={n} {tag:>18}: family C({n//2-1},{m})={comb(n//2-1,m)}, "
                  f"W-dim {dim}, 1500 checked, FAILURES {fails}")
