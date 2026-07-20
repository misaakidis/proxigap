"""Lift probe: fiber-codim at n=32 rate-half atom (s_census_pricing §21).

Toy was n=16,m=8,agr2=3,s0=4, unknowns=5, excess=2, cells=4, N1=96.
Lift: n=32,m=16,agr2=7,s0=4, unknowns=9, excess=2, cells=8 (fiber x^4).
N_cfg = C(16,7)*C(9,4)*16 ≈ 2.3e7 — sample configs.

PREDICTIONS (before run, 2026-07-18):
  P1: Design rank = unknowns (=9) on almost all sampled configs.
  P2: Fiber-codim ∈ {1,2} still (excess 2); some positive N1 fraction.
  P3: N1 fraction is p-independent (same hist at two primes).
  P4: Estimated N1 ≪ N_cfg; record est E[T] ~ est_N1*(p-1)/p^2 scale.

Claim: [FACT-C] for sampled hist; full N1 count OPEN.
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from math import comb

import numpy as np

sys.path.insert(0, "notes")
from verify_live_pair import tonelli, vanish_poly  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402

N, M = 32, 16
AGR2, S0 = 7, 4
NUNK = (M + 1) // 2 + 1  # m0 + 1 = 8 + 1 = 9
T_POW = 4


def coeff_matrix(E, Sigma, signs, p, nunk=NUNK):
    m0 = nunk - 1
    piE = vanish_poly(E, p)
    rows = []
    for e in E:
        rows.append([pow(e, j, p) for j in range(m0)] + [0])
    for sig, eps in zip(Sigma, signs):
        s = tonelli(sig, p)
        if s is None:
            return None
        pi = 0
        for cf in reversed(piE):
            pi = (pi * sig + cf) % p
        rows.append([pow(sig, j, p) for j in range(m0)] + [(-eps * s * pi) % p])
    return rows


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


def cell_of(y, p):
    return (y * y) % p


def run(p, n_sample=2000, seed=0):
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    assert len(Dh) == N // 2
    cells = sorted({cell_of(y, p) for y in Dh})
    n_cells = len(cells)
    idx = {y: i for i, y in enumerate(Dh)}
    basis = [[1 if cell_of(y, p) == c else 0 for y in Dh] for c in cells]
    n_cfg = comb(len(Dh), AGR2) * comb(len(Dh) - AGR2, S0) * (2 ** S0)
    print(
        f"lift p={p}: |Dh|={len(Dh)} cells={n_cells} nunk={NUNK} "
        f"rows={AGR2 + S0} N_cfg={n_cfg} sample={n_sample}",
        flush=True,
    )
    rng = np.random.default_rng(seed)
    ranks = Counter()
    codims = Counter()
    t0 = time.time()
    for i in range(n_sample):
        E = tuple(sorted(rng.choice(Dh, size=AGR2, replace=False).tolist()))
        rest = [y for y in Dh if y not in E]
        Sigma = tuple(sorted(rng.choice(rest, size=S0, replace=False).tolist()))
        signs = tuple(int(x) for x in rng.choice([-1, 1], size=S0))
        rows = coeff_matrix(E, Sigma, signs, p)
        if rows is None:
            continue
        rA = matrix_rank(rows, p, ncols=NUNK)
        ranks[rA] += 1
        pts = list(E) + list(Sigma)
        B = [[basis[j][idx[pt]] for j in range(n_cells)] for pt in pts]
        aug = [rows[r][:] + B[r][:] for r in range(len(rows))]
        cd = matrix_rank(aug, p, ncols=NUNK + n_cells) - rA
        codims[cd] += 1
        if (i + 1) % 1000 == 0:
            print(f"  {i + 1}/{n_sample} [{time.time() - t0:.0f}s]", flush=True)
    n = sum(codims.values())
    n1 = codims.get(1, 0)
    frac1 = n1 / n if n else 0
    est_N1 = frac1 * n_cfg
    est_ET = est_N1 * (p - 1) / (p * p)
    print(
        f"RESULT lift p={p}: rank_hist={dict(sorted(ranks.items()))} "
        f"codim_hist={dict(sorted(codims.items()))} "
        f"frac_cd1={frac1:.6g} est_N1={est_N1:.3e} "
        f"est_E[T]~={est_ET:.4f} [{time.time() - t0:.0f}s]"
    )
    return ranks, codims, est_N1, est_ET


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 193]
    for p in primes:
        run(p, n_sample=2000)
