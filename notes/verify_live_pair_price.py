"""Live-pair price: E[T]~96/p; N2 is lambda=0 (s_census_pricing §18).

PREDICTIONS (before run, 2026-07-18):
  P1: N1 live rate ≈ 1/p.
  P2: N2 live rate ≈ 1/p².
  P3: E[T] ≈ 96/p + 4384/p².

RESULTS: P1 HOLD; P2–P3 FAIL — N2 contributes 0 live pairs (lambda≡0
on V∩col(A)); corrected E[T]∼96/p. See s_census_pricing.md §18.
"""
from __future__ import annotations

import sys
import time
from itertools import product as iproduct

import numpy as np

sys.path.insert(0, "notes")
from verify_almost_all_f import sample_fiber  # noqa: E402
from verify_live_pair import re_from_r, solve_atom_config  # noqa: E402
from verify_live_pair_delta import all_configs, matrix_rank, N  # noqa: E402
from verify_live_pair_N1 import cell_of  # noqa: E402
from verify_live_pair_signs import cd_of, setup  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402

N1, N2 = 96, 4384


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


def n2_live_on_ker(E, Sigma, signs, rows, cells, Dh, p):
    """Exact: # of f in V∩col(A) with lambda≠0. Expect 0 for N2."""
    pts = list(E) + list(Sigma)
    B = [[1 if cell_of(pt, p) == c else 0 for c in cells] for pt in pts]
    U, rA = left_null(rows, p)
    assert rA == 5 and len(U) == 2
    M = [
        [sum(U[a][i] * B[i][c] % p for i in range(7)) % p for c in range(4)]
        for a in range(2)
    ]
    A = [r[:] for r in M]
    rank = 0
    pivots = [-1] * 4
    for col in range(4):
        piv = next((r for r in range(rank, 2) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(2):
            if r != rank and A[r][col] % p:
                f = A[r][col]
                A[r] = [(A[r][j] - f * A[rank][j]) % p for j in range(4)]
        pivots[col] = rank
        rank += 1
    free = [j for j in range(4) if pivots[j] < 0]
    assert len(free) == 2  # cd=2
    kb = []
    for j in free:
        v = [0] * 4
        v[j] = 1
        for col, pr in enumerate(pivots):
            if pr >= 0:
                v[col] = (-A[pr][j]) % p
        kb.append(v)
    atom = 0
    for t0, t1 in iproduct(range(p), repeat=2):
        f = [(t0 * kb[0][j] + t1 * kb[1][j]) % p for j in range(4)]
        re = {y: f[cells.index(y * y % p)] for y in Dh}
        if solve_atom_config(E, Sigma, signs, re, p) is not None:
            atom += 1
    return atom


def run_structural(p, n2_sample=12):
    Dh, cells, idx, basis, dlog, logpt = setup(p)
    live = tot = 0
    for E, Sigma, signs, rows in all_configs(Dh, p):
        if cd_of(E, Sigma, signs, rows, basis, idx, p) != 2:
            continue
        atom = n2_live_on_ker(E, Sigma, signs, rows, cells, Dh, p)
        tot += 1
        if atom:
            live += 1
            print(f"  UNEXPECTED live N2 E={E} atom={atom}")
        if tot >= n2_sample:
            break
    print(
        f"RESULT structural p={p}: N2_exact_enum={tot} with_live={live} "
        f"ok={live == 0}"
    )
    return live == 0


def run_empirical(p, n_f=80, seed=7):
    Dh, cells, idx, basis, dlog, logpt = setup(p)
    D = build_domain(p, N)
    rng = np.random.default_rng(seed)
    res = [re_from_r(sample_fiber(D, p, rng)[0], D, p) for _ in range(n_f)]
    cfgs = [
        (cd_of(E, Sigma, signs, rows, basis, idx, p), E, Sigma, signs, rows)
        for E, Sigma, signs, rows in all_configs(Dh, p)
    ]
    hits = {1: 0, 2: 0}
    t0 = time.time()
    for re in res:
        for cd, E, Sigma, signs, rows in cfgs:
            if solve_atom_config(E, Sigma, signs, re, p) is not None:
                hits[cd] += 1
    eT = (hits[1] + hits[2]) / n_f
    M_new = N1 / p
    M_old = N1 / p + N2 / (p * p)
    print(
        f"RESULT empiric p={p} n_f={n_f}: E[T]={eT:.4f} "
        f"96/p={M_new:.4f} old_M={M_old:.4f} "
        f"hitsN1={hits[1]} hitsN2={hits[2]} "
        f"rel_to_96/p={(eT - M_new) / M_new:.3f} [{time.time() - t0:.0f}s]"
    )
    return hits[2] == 0


if __name__ == "__main__":
    args = [int(x) for x in sys.argv[1:]] or [97, 193, 641]
    # first arg 0 => structural-only on remaining primes
    structural_only = bool(args) and args[0] == 0
    primes = args[1:] if structural_only else args
    if not primes:
        primes = [97]
    all_ok = True
    for p in primes:
        if structural_only or p == primes[0]:
            all_ok &= run_structural(p, n2_sample=8 if p > 200 else 12)
        if not structural_only:
            all_ok &= run_empirical(p, n_f=100 if p < 100 else 80)
    print(f"ALL_OK={all_ok} (N2 live empty; E[T]~96/p)")
