"""Exact N1 live rate = (p-1)/p² (s_census_pricing §19).

For each N1 config the fiber consistency set is a linear hyperplane
H={f:<a,f>=0} ⊂ F_p^4, and on H the solved λ is a nontrivial linear
form ⟨ℓ,f⟩. Live atoms = H \\ {λ=0}, so |live|=p³-p² and
rate=(p-1)/p².

PREDICTIONS (before run, 2026-07-18):
  P1: Every N1 config has rank(C)=1 with C=UB, condition ⟨a,f⟩=0.
  P2: On H, λ=⟨ℓ,f⟩ (homogeneous linear) with ℓ linearly independent of a.
  P3: Hence per-config live rate = (p-1)/p² exactly; total
      E[#atom-hits]=96(p-1)/p² = 96/p - 96/p².
  P4: Same at p∈{97,193,641}.

No Weil/character-sum error at this toy: the condition is linear, not
a higher-degree hypersurface. Weil enters only when lifting N1 or the
atom beyond this linear solve.

Claim: [FACT-C] at tested primes; [DERIV] rate formula from P1–P2.
"""
from __future__ import annotations

import sys
from itertools import combinations

import numpy as np

sys.path.insert(0, "notes")
from verify_live_pair_delta import all_configs, N  # noqa: E402
from verify_live_pair_N1 import cell_of  # noqa: E402
from verify_live_pair_signs import cd_of, setup  # noqa: E402


def left_null(rows, p):
    A = [r[:] for r in rows]
    n, m = 7, 5
    Aug = [A[i][:] + [1 if i == k else 0 for k in range(n)] for i in range(n)]
    rank = 0
    for col in range(m):
        piv = next((r for r in range(rank, n) if Aug[r][col] % p), None)
        if piv is None:
            continue
        Aug[rank], Aug[piv] = Aug[piv], Aug[rank]
        inv = pow(Aug[rank][col], p - 2, p)
        Aug[rank] = [(v * inv) % p for v in Aug[rank]]
        for r in range(n):
            if r != rank and Aug[r][col] % p:
                f = Aug[r][col]
                Aug[r] = [
                    (Aug[r][j] - f * Aug[rank][j]) % p for j in range(m + n)
                ]
        rank += 1
    return [Aug[r][m:] for r in range(rank, n)], rank


def matrix_rank(rows, p, ncols):
    A = [r[:] for r in rows]
    rank = 0
    for col in range(ncols):
        piv = next((r for r in range(rank, len(A)) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(len(A)):
            if r != rank and A[r][col] % p:
                f = A[r][col]
                A[r] = [(A[r][j] - f * A[rank][j]) % p for j in range(ncols)]
        rank += 1
    return rank


def solve_lambda(rows, rhs, p):
    A = [rows[i][:] + [rhs[i]] for i in range(7)]
    rank = 0
    pivots = [-1] * 5
    for col in range(5):
        piv = next((r for r in range(rank, 7) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(7):
            if r != rank and A[r][col] % p:
                ff = A[r][col]
                A[r] = [(A[r][j] - ff * A[rank][j]) % p for j in range(6)]
        pivots[col] = rank
        rank += 1
    if any(A[r][5] % p for r in range(rank, 7)):
        return None
    if pivots[4] < 0:
        return None
    x = [0] * 5
    for col in range(4, -1, -1):
        pr = pivots[col]
        if pr < 0:
            continue
        x[col] = A[pr][5]
        for j in range(col + 1, 5):
            x[col] = (x[col] - A[pr][j] * x[j]) % p
    return x[4]


def fit_lambda_affine(rows, a, others, j, invj, cells, E, Sigma, p, rng):
    """Fit λ = c0 + c·vals on plane coords; return (c0,c1,c2,c3) or None."""
    pts = list(E) + list(Sigma)
    data = []
    for _ in range(24):
        vals = [int(rng.integers(0, p)) for _ in range(3)]
        f = [0] * 4
        for k, i in enumerate(others):
            f[i] = vals[k]
        f[j] = (-sum(a[i] * f[i] for i in range(4)) * invj) % p
        rhs = [f[cells.index(cell_of(y, p))] for y in pts]
        lam = solve_lambda(rows, rhs, p)
        if lam is None:
            return None
        data.append((vals, lam))
    for idxs in combinations(range(len(data)), 4):
        M = [[1] + list(data[i][0]) for i in idxs]
        b = [data[i][1] for i in idxs]
        A = [M[r][:] + [b[r]] for r in range(4)]
        rank = 0
        pivots = [-1] * 4
        good = True
        for col in range(4):
            piv = next((r for r in range(rank, 4) if A[r][col] % p), None)
            if piv is None:
                good = False
                break
            A[rank], A[piv] = A[piv], A[rank]
            inv = pow(A[rank][col], p - 2, p)
            A[rank] = [(v * inv) % p for v in A[rank]]
            for r in range(4):
                if r != rank and A[r][col] % p:
                    ff = A[r][col]
                    A[r] = [(A[r][j] - ff * A[rank][j]) % p for j in range(5)]
            pivots[col] = rank
            rank += 1
        if not good:
            continue
        c = [0] * 4
        for col in range(3, -1, -1):
            pr = pivots[col]
            c[col] = A[pr][4]
            for jj in range(col + 1, 4):
                c[col] = (c[col] - A[pr][jj] * c[jj]) % p
        bad = sum(
            1
            for vals, lam in data
            if (c[0] + c[1] * vals[0] + c[2] * vals[1] + c[3] * vals[2]) % p
            != lam % p
        )
        if bad == 0:
            return c
    return None


def run(p, seed=0):
    Dh, cells, idx, basis, dlog, logpt = setup(p)
    rng = np.random.default_rng(seed)
    n1 = ok = 0
    fail_reasons = []
    for E, Sigma, signs, rows in all_configs(Dh, p):
        if cd_of(E, Sigma, signs, rows, basis, idx, p) != 1:
            continue
        n1 += 1
        pts = list(E) + list(Sigma)
        B = [[1 if cell_of(pt, p) == c else 0 for c in cells] for pt in pts]
        U, rA = left_null(rows, p)
        C = [
            [sum(U[k][i] * B[i][j] for i in range(7)) % p for j in range(4)]
            for k in range(len(U))
        ]
        if matrix_rank(C, p, 4) != 1:
            fail_reasons.append("rankC")
            continue
        a = next(r for r in C if any(x % p for x in r))
        j = next(i for i in range(4) if a[i] % p)
        invj = pow(a[j], p - 2, p)
        others = [i for i in range(4) if i != j]
        c = fit_lambda_affine(
            rows, a, others, j, invj, cells, E, Sigma, p, rng
        )
        if c is None:
            fail_reasons.append("fit")
            continue
        # nontrivial on plane: (c1,c2,c3) not all zero (c0 should be 0)
        if c[0] % p != 0:
            fail_reasons.append("c0")
            continue
        if all(c[i] % p == 0 for i in range(1, 4)):
            fail_reasons.append("ell0")
            continue
        ok += 1
    theory = 96 * (p - 1) / (p * p)
    print(
        f"RESULT weil p={p}: N1={n1} linear_lambda_ok={ok} "
        f"fails={fail_reasons[:5]}{'...' if len(fail_reasons)>5 else ''} "
        f"E[#hits]_theory={theory:.6f} (=96/p-96/p^2)"
    )
    return n1 == 96 and ok == 96 and not fail_reasons


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 193, 641]
    all_ok = True
    for p in primes:
        all_ok &= run(p)
    print(f"ALL_OK={all_ok}")
