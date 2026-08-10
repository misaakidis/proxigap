#!/usr/bin/env python3
"""
Extend the LP2 = C(n,k)/C(n-d,k) verification to larger n WITHOUT the simplex.

Complementary slackness against the certified dual F(w) = C(n-w,k)/C(n-d,k) forces the primal
support into  S = {d} union {n-k+1, ..., n}   (the grid points where F(w) = 1_{w<=d}).
That is exactly k+1 nodes against the k+1 equalities (i)+(ii), so the vertex is the unique
solution of a square system.  Solve it in exact rationals and check
   b >= 0,  |sum_w b_w K_j(w)| <= A_j^perp for j > k,  and  N*sum_{w<=d} b_w = C(n,k)/C(n-d,k).
If all hold the LP value IS the packing bound at that (n,k,q,d).
Agent's work.  Not vouched by the orchestrator.
"""
import sys
from fractions import Fraction
from math import comb
sys.path.insert(0, "/home/user/proxigap/experiments")
from two_sided_lp import lg


def krawtchouk_col(n, q, w, jmax):
    return [sum((-1) ** i * (q - 1) ** (j - i) * comb(w, i) * comb(n - w, j - i)
                for i in range(0, j + 1) if i <= w and j - i <= n - w)
            for j in range(jmax + 1)]


def mds_A(n, k, q, j):
    if j == 0:
        return 1
    if j <= k:
        return 0
    return comb(n, j) * (q - 1) * sum((-1) ** i * comb(j - 1, i) * q ** (j - k - 1 - i)
                                      for i in range(0, j - k))


def solve_exact(M, rhs):
    m = len(M)
    A = [row[:] + [rhs[i]] for i, row in enumerate(M)]
    for c in range(m):
        p = next((r for r in range(c, m) if A[r][c] != 0), None)
        if p is None:
            return None
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(m):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [A[r][j] - f * A[c][j] for j in range(m + 1)]
    return [A[i][m] for i in range(m)]


def check(n, k, q, d):
    S = [d] + list(range(n - k + 1, n + 1))
    assert len(S) == k + 1 and len(set(S)) == k + 1, (len(S), len(set(S)))
    cols = {w: krawtchouk_col(n, q, w, k) for w in S}
    M = [[Fraction(cols[w][j]) for w in S] for j in range(k + 1)]
    rhs = [Fraction(1)] + [Fraction(0)] * k
    b = solve_exact(M, rhs)
    if b is None:
        return dict(status="singular")
    nonneg = all(x >= 0 for x in b)
    pack = Fraction(comb(n, k), comb(n - d, k))
    N = q ** k
    obj_ok = (b[0] * N == pack)          # w = d is the only support point <= d
    # (iii)
    bad = []
    for j in range(k + 1, n + 1):
        Aj = mds_A(n, k, q, j)
        s = sum(b[i] * krawtchouk_col(n, q, S[i], j)[j] for i in range(len(S)))
        if abs(s) > Aj:
            bad.append((j, float(abs(s) / Aj) if Aj else None))
    return dict(status="ok", nonneg=nonneg, obj_eq_packing=obj_ok, iii_violations=bad,
                log2_packing=lg(pack), min_b=min(b), n=n, k=k, q=q, d=d)


if __name__ == "__main__":
    cases = eval(sys.argv[1]) if len(sys.argv) > 1 else [
        (64, 32, 193, 28), (64, 32, 193, 30), (64, 32, 193, 31),
        (128, 64, 257, 56), (128, 64, 257, 60), (128, 64, 257, 62),
        (256, 128, 257, 120), (256, 128, 257, 124), (256, 128, 257, 126)]
    for c in cases:
        r = check(*c)
        print(f"n={c[0]} k={c[1]} q={c[2]} d={c[3]}: {r}", flush=True)
