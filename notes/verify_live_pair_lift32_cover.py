"""N1(32) geometric cover A∪B∪C (s_census_pricing §23).

Seed evolution:
  omit-mate=1: 267680 geos ×16 = 4.28M configs (precision ~0.3%).
  Refined ABC (cell-occupancy patterns): 70560 geos ×16 = 1.13M.

Patterns (sign-independent, p-independent counts):
  A: E_occ=(2,1^5), 1 doubleton; Σ = 4 singletons.  |geo|=26880
  B: E_occ=(2,2,1^3), 2 doubletons; Σ = 1 full + 2 sing. |geo|=40320
  C: E_occ=(2^3,1), 3 doubletons; Σ = 2 full cells.     |geo|=3360

PREDICTIONS (before run, 2026-07-18):
  P1: Geo counts identical at p∈{97,193}.
  P2: Every sampled N1 lies in A∪B∪C (recall 1).
  P3: Per-pattern precision ≪1 but > raw seed; est Σ prec·|pat| ~ 10^4.

Claim: [FACT-C]. Sign cut still OPEN (needed for sharp N1).
Upper bound: N1 ≤ 16·70560 = 1128960.
"""
from __future__ import annotations

import sys
from collections import Counter
from itertools import combinations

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


def mate_omits(E, Sigma, Dh, p):
    omitted = [y for y in Dh if y not in E and y not in Sigma]
    return [o for o in omitted if (p - o) % p in E]


def pattern(E, Sigma, Dh, p):
    if len(mate_omits(E, Sigma, Dh, p)) != 1:
        return None
    e_occ = tuple(sorted(Counter(cell_of(y, p) for y in E).values(), reverse=True))
    s_occ = Counter(cell_of(y, p) for y in Sigma)
    s_full = sum(1 for k in s_occ.values() if k == 2)
    s_sing = sum(1 for k in s_occ.values() if k == 1)
    n_dbl = sum(1 for k in Counter(cell_of(y, p) for y in E).values() if k == 2)
    if e_occ == (2, 1, 1, 1, 1, 1) and n_dbl == 1 and s_full == 0 and s_sing == 4:
        return "A"
    if e_occ == (2, 2, 1, 1, 1) and n_dbl == 2 and s_full == 1 and s_sing == 2:
        return "B"
    if e_occ == (2, 2, 2, 1) and n_dbl == 3 and s_full == 2 and s_sing == 0:
        return "C"
    return None


def geo_counts(p):
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    counts = Counter()
    for E in combinations(Dh, AGR2):
        rest = [y for y in Dh if y not in E]
        for Sigma in combinations(rest, S0):
            pat = pattern(tuple(E), tuple(Sigma), Dh, p)
            if pat:
                counts[pat] += 1
    return counts


def recall_and_prec(p, n_target=30, n_hunt=100000, seed=5):
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({cell_of(y, p) for y in Dh})
    rng = np.random.default_rng(seed)
    pats = Counter()
    n1 = 0
    for _ in range(n_hunt):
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
        n1 += 1
        pats[pattern(E, Sigma, Dh, p)] += 1
        if n1 >= n_target:
            break
    covered = sum(pats[k] for k in ("A", "B", "C"))
    print(
        f"RESULT cover p={p}: n1={n1} pats={dict(pats)} "
        f"recall={covered / max(n1, 1):.3f}"
    )
    return covered == n1 and n1 > 0


if __name__ == "__main__":
    g97 = geo_counts(97)
    g193 = geo_counts(193)
    print(f"RESULT geos: p97={dict(g97)} p193={dict(g193)} equal={g97 == g193}")
    print(f"  |ABC| geos={sum(g97.values())} configs≤{sum(g97.values()) * 16}")
    ok = g97 == g193 == Counter({"A": 26880, "B": 40320, "C": 3360})
    ok &= all(recall_and_prec(p) for p in (97, 193, 641))
    print(f"ALL_OK={ok}")
