"""n=32 N1 live rate + omit-mate geometry (s_census_pricing §22).

PREDICTIONS (before run, 2026-07-18):
  P1: Sampled fiber-codim-1 configs have live rate ≈ 1/p
      (consistency flat × λ≠0).
  P2: None are λ≡0-dead on the flat (unlike toy N2).
  P3: Every N1 omits exactly one antipode of an E-point (omit-mate=1).
  P4: E always meets some cell in ≥2 points (no 7-singleton E).

Claim: [FACT-C] at p∈{97,193,641}.
"""
from __future__ import annotations

import sys
import time
from collections import Counter

import numpy as np

sys.path.insert(0, "notes")
from verify_live_pair_lift32 import (  # noqa: E402
    AGR2,
    N,
    NUNK,
    S0,
    cell_of,
    coeff_matrix,
    matrix_rank,
)
from verify_rung32 import build_domain  # noqa: E402


def fiber_cd(rows, E, Sigma, Dh, cells, p):
    idx = {y: i for i, y in enumerate(Dh)}
    basis = [[1 if cell_of(y, p) == c else 0 for y in Dh] for c in cells]
    pts = list(E) + list(Sigma)
    B = [[basis[j][idx[pt]] for j in range(len(cells))] for pt in pts]
    rA = matrix_rank(rows, p, ncols=NUNK)
    aug = [rows[r][:] + B[r][:] for r in range(len(rows))]
    return matrix_rank(aug, p, ncols=NUNK + len(cells)) - rA, rA


def left_null(rows, p, nunk=NUNK):
    n = len(rows)
    Aug = [rows[i][:] + [1 if i == k else 0 for k in range(n)] for i in range(n)]
    rank = 0
    for col in range(nunk):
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
                    (Aug[r][j] - f * Aug[rank][j]) % p for j in range(nunk + n)
                ]
        rank += 1
    return [Aug[r][nunk:] for r in range(rank, n)], rank


def solve_x(rows, rhs, p, nunk=NUNK):
    A = [rows[i][:] + [rhs[i]] for i in range(len(rows))]
    rank = 0
    pivots = [-1] * nunk
    for col in range(nunk):
        piv = next((r for r in range(rank, len(A)) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(len(A)):
            if r != rank and A[r][col] % p:
                ff = A[r][col]
                A[r] = [(A[r][j] - ff * A[rank][j]) % p for j in range(nunk + 1)]
        pivots[col] = rank
        rank += 1
    if any(A[r][nunk] % p for r in range(rank, len(A))):
        return None
    if pivots[nunk - 1] < 0:
        return None
    x = [0] * nunk
    for col in range(nunk - 1, -1, -1):
        pr = pivots[col]
        if pr < 0:
            continue
        x[col] = A[pr][nunk]
        for j in range(col + 1, nunk):
            x[col] = (x[col] - A[pr][j] * x[j]) % p
    return x


def e_occ(E, p):
    return tuple(sorted(Counter(cell_of(y, p) for y in E).values(), reverse=True))


def run(p, n_target=25, n_ker=60, n_hunt=120000, seed=3):
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({cell_of(y, p) for y in Dh})
    nc = len(cells)
    rng = np.random.default_rng(seed)
    dead = live_cap = 0
    flat_rates = []
    omit_mates = Counter()
    occ = Counter()
    t0 = time.time()
    for trial in range(n_hunt):
        E = tuple(sorted(rng.choice(Dh, size=AGR2, replace=False).tolist()))
        rest = [y for y in Dh if y not in E]
        Sigma = tuple(sorted(rng.choice(rest, size=S0, replace=False).tolist()))
        signs = tuple(int(x) for x in rng.choice([-1, 1], size=S0))
        rows = coeff_matrix(E, Sigma, signs, p)
        if rows is None:
            continue
        cd, rA = fiber_cd(rows, E, Sigma, Dh, cells, p)
        if cd != 1 or rA != NUNK:
            continue
        omitted = [y for y in Dh if y not in E and y not in Sigma]
        n_mate = sum(1 for o in omitted if (p - o) % p in E)
        omit_mates[n_mate] += 1
        occ[e_occ(E, p)] += 1
        pts = list(E) + list(Sigma)
        B = [[1 if cell_of(pt, p) == c else 0 for c in cells] for pt in pts]
        U, _ = left_null(rows, p)
        C = [
            [sum(U[k][i] * B[i][j] for i in range(len(pts))) % p for j in range(nc)]
            for k in range(len(U))
        ]
        a = next(r for r in C if any(x % p for x in r))
        j = next(i for i in range(nc) if a[i] % p)
        invj = pow(a[j], p - 2, p)
        others = [i for i in range(nc) if i != j]
        nz = cons = 0
        for _ in range(n_ker):
            f = [0] * nc
            for i in others:
                f[i] = int(rng.integers(0, p))
            f[j] = (-sum(a[i] * f[i] for i in range(nc)) * invj) % p
            rhs = [f[cells.index(cell_of(y, p))] for y in pts]
            x = solve_x(rows, rhs, p)
            if x is None:
                continue
            cons += 1
            if x[-1] % p:
                nz += 1
        if cons == 0:
            continue
        if nz == 0:
            dead += 1
            flat_rates.append(0.0)
        else:
            live_cap += 1
            flat_rates.append(nz / cons)
        if dead + live_cap >= n_target:
            break
    n = dead + live_cap
    # ambient live rate ≈ flat_live_frac / p
    ambient = float(np.mean([r / p for r in flat_rates])) if flat_rates else 0.0
    print(
        f"RESULT lift32-rate p={p}: n={n} dead={dead} live_cap={live_cap} "
        f"flat_λ≠0={np.mean(flat_rates):.4f} ambient~={ambient:.6g} "
        f"(1/p={1/p:.6g}) omit_mates={dict(omit_mates)} "
        f"E_occ_top={occ.most_common(3)} [{time.time()-t0:.0f}s]"
    )
    ok = (
        dead == 0
        and live_cap == n
        and omit_mates.get(1, 0) == n
        and abs(np.log((ambient + 1e-15) * p)) < 1.0
    )
    return ok


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 193, 641]
    print(f"ALL_OK={all(run(p) for p in primes)}")
