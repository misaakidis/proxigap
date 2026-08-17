"""ROUND 176 -- the stability landscape in the RIGHT currency: distinct codewords, not T-count.

The rung-1 T-count is maximised by the RANK-1 (single-spike) syndrome at C(n-1,d-1) -- far above
the crystal -- but its LIST is 1: every valid T contains the spike, so they all give one codeword.
Purity (T-count = list) is therefore the functional inverse-LO stability must be stated in, and in
it the crystal is isolated.  This measures crystals, the rank-1 syndrome, and the exact-coordinate-
ascent local maxima of R176, all in list currency.
"""
import numpy as np
import random
import sys
import os
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prize_round176_stability_landscape_20260817 import (is_prime, rootn, build, ascend,
                                                         crystal_type, N, K, D)
from prize_round174_involution_crystals_20260817 import polymul, nullspace


def solve(M, b, p):
    n_, m_ = len(M), len(M[0])
    A = [r[:] + [b[i]] for i, r in enumerate(M)]
    piv, r = [], 0
    for c in range(m_):
        pr = next((i for i in range(r, n_) if A[i][c] % p), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = pow(A[r][c], p - 2, p)
        A[r] = [v * iv % p for v in A[r]]
        for i in range(n_):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(m_ + 1)]
        piv.append(c)
        r += 1
    for i in range(r, n_):
        if A[i][m_] % p:
            return None
    x = [0] * m_
    for i, c in enumerate(piv):
        x[c] = A[i][m_] % p
    return x


def listsize(L, Ts, C, W, p):
    """(T-count, LIST) -- LIST = # distinct low-weight coset elements."""
    idx = np.flatnonzero((C @ W) % p == 0)
    seen = set()
    for r in idx:
        T = Ts[r]
        M = [[pow(L[i], rr, p) for i in T] for rr in range(1, D + 2)]
        e = solve(M, [int(W[j]) for j in range(D + 1)], p)
        if e is None:
            continue
        vec = [0] * N
        for i, t in enumerate(T):
            vec[t] = e[i]
        seen.add(tuple(vec))
    return len(idx), len(seen)


def crystalW(L, p, mode, rng):
    m, y0 = D // 2, L[0]
    if mode == "antipodal":
        blocks = [[0] * (2 * i) + [1] for i in range(m + 1)]
    else:
        c = L[mode % N]
        blocks = []
        for i in range(m + 1):
            b = [1]
            for _ in range(i):
                b = polymul(b, [c % p, 0, 1], p)
            blocks.append([0] * (m - i) + b)
    fam = [polymul([(-y0) % p, 1], b, p) for b in blocks]
    rows = [[(P[j] if j < len(P) else 0) for j in range(D + 1)] for P in fam]
    ns = nullspace(rows, D + 1, p)
    W = [0] * (D + 1)
    for b in ns:
        t = int(rng.integers(1, p))
        W = [(x + t * y) % p for x, y in zip(W, b)]
    return np.array(W, dtype=np.int64)


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    p = next(q for q in range(10 ** 5, 10 ** 5 + 50000) if q % N == 1 and is_prime(q))
    L, Ts, C = build(p)
    print(f"n={N} k={K} p={p}   LIST = # distinct codewords at agreement >= k+1\n")
    print(f"{'configuration':>26} {'T-count':>9} {'LIST':>7}")
    for mode in ["antipodal", 1, 3]:
        t, l = listsize(L, Ts, C, crystalW(L, p, mode, rng), p)
        print(f"{('crystal ' + str(mode)):>26} {t:>9} {l:>7}")
    y = L[5]
    W = np.array([pow(y, r - 1, p) for r in range(1, D + 2)], dtype=np.int64)
    t, l = listsize(L, Ts, C, W, p)
    print(f"{'rank-1 (single spike)':>26} {t:>9} {l:>7}")
    best = []
    for _ in range(60):
        b, W = ascend(C, rng.integers(0, p, size=D + 1, dtype=np.int64), p)
        best.append((b, W))
    best.sort(key=lambda z: -z[0])
    print()
    for b, W in best[:6]:
        t, l = listsize(L, Ts, C, W, p)
        print(f"{('ascent max T=' + str(b)):>26} {t:>9} {l:>7}   "
              f"symmetry {crystal_type(L, Ts, C, W, p)}")
    tot = [listsize(L, Ts, C, W, p)[1] for _, W in best]
    print(f"\nascent local maxima, LIST: max {max(tot)}, median {sorted(tot)[len(tot)//2]}")
    print(f"crystal LIST = 35;  gap to best non-crystal = {35 - max(tot)}")
