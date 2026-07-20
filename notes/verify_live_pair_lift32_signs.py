"""N1(32) live-geo predicates on A∪B∪C (s_census_pricing §24).

Closed n_good=4 dictionary (p-independent):
  C:  omit_c² = s0·s1 and (s0/s1)⁴ = 1; 480 geos → N1_C = 1920.
  A4: Σ partitions into two mid-pairs with point-products = om²; 576 → 2304.
  B4: full cell = −omit_c, singletons product = om²; 576 → 2304.
  Total N1_4 = 6528.

Residual n_good=2 on A/B is p-dependent (OPEN Boolean); contributes
  2·(#live2) to N1 and shrinks with p in census.

PREDICTIONS (before run, 2026-07-18):
  P1: pred_C exact; N1_C=1920 at p∈{97,193,641}.
  P2: pred_A4 / pred_B4 exact for ng=4; 576 geos each.
  P3: N1_4 = 6528 p-independent; live2 residual decreases in p.

Claim: P1–P3 [FACT-C] (P3 live2 trend checked at 97,193; 641 in census).
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from itertools import combinations, product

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
from verify_live_pair_lift32_cover import mate_omits, pattern  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402


def fiber_cd(rows, E, Sigma, Dh, cells, p):
    idx = {y: i for i, y in enumerate(Dh)}
    basis = [[1 if cell_of(y, p) == c else 0 for y in Dh] for c in cells]
    pts = list(E) + list(Sigma)
    B = [[basis[j][idx[pt]] for j in range(len(cells))] for pt in pts]
    rA = matrix_rank(rows, p, ncols=NUNK)
    aug = [rows[r][:] + B[r][:] for r in range(len(rows))]
    return matrix_rank(aug, p, ncols=NUNK + len(cells)) - rA, rA


def n_good(E, Sigma, Dh, cells, p):
    n = 0
    for signs in product((-1, 1), repeat=S0):
        rows = coeff_matrix(E, Sigma, signs, p)
        if not rows:
            continue
        cd, rA = fiber_cd(rows, E, Sigma, Dh, cells, p)
        if rA == NUNK and cd == 1:
            n += 1
    return n


def omit_pt(E, Sigma, Dh, p):
    om = mate_omits(E, Sigma, Dh, p)
    assert len(om) == 1
    return om[0]


def pred_C(E, Sigma, Dh, p) -> bool:
    """Live-C: omit cell² = s0·s1 and (s0/s1)⁴ = 1 (even μ₈ path)."""
    om = mate_omits(E, Sigma, Dh, p)
    if len(om) != 1:
        return False
    omit_c = cell_of(om[0], p)
    Sc = list({cell_of(y, p) for y in Sigma})
    if len(Sc) != 2:
        return False
    s0, s1 = Sc
    if (omit_c * omit_c - s0 * s1) % p != 0:
        return False
    ratio = (s0 * pow(s1, p - 2, p)) % p
    return pow(ratio, 4, p) == 1


def pred_A4(E, Sigma, Dh, p) -> bool:
    """A n_good=4: Σ splits into two mid-pairs with y_a·y_b = om² each."""
    om = omit_pt(E, Sigma, Dh, p)
    omit_c = cell_of(om, p)
    ys = list(Sigma)
    for i, j, k, l in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (ys[i] * ys[j] - om * om) % p != 0:
            continue
        if (ys[k] * ys[l] - om * om) % p != 0:
            continue
        cells = [cell_of(ys[t], p) for t in range(4)]
        if len(set(cells)) != 4:
            continue
        if (cells[i] * cells[j] - omit_c * omit_c) % p != 0:
            continue
        if (cells[k] * cells[l] - omit_c * omit_c) % p != 0:
            continue
        return True
    return False


def pred_B4(E, Sigma, Dh, p) -> bool:
    """B n_good=4: full cell = −omit_c; singleton product = om²."""
    om = omit_pt(E, Sigma, Dh, p)
    omit_c = cell_of(om, p)
    Sc = Counter(cell_of(y, p) for y in Sigma)
    full = [c for c, k in Sc.items() if k == 2]
    sing = [y for y in Sigma if Sc[cell_of(y, p)] == 1]
    if len(full) != 1 or len(sing) != 2:
        return False
    if full[0] != (-omit_c) % p:
        return False
    return (sing[0] * sing[1] - om * om) % p == 0


def verify_dictionary(p: int) -> dict:
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({cell_of(y, p) for y in Dh})
    t0 = time.time()
    ng = {"A": Counter(), "B": Counter(), "C": Counter()}
    n1 = Counter()
    tp = {"A4": 0, "B4": 0, "C": 0}
    for E in combinations(Dh, AGR2):
        E = tuple(E)
        rest = [y for y in Dh if y not in E]
        for Sigma in combinations(rest, S0):
            Sigma = tuple(Sigma)
            pat = pattern(E, Sigma, Dh, p)
            if pat is None:
                continue
            g = n_good(E, Sigma, Dh, cells, p)
            ng[pat][g] += 1
            n1[pat] += g
            if pat == "A":
                pr = pred_A4(E, Sigma, Dh, p)
                assert pr == (g == 4), (E, Sigma, g, pr)
                if pr:
                    tp["A4"] += 1
            elif pat == "B":
                pr = pred_B4(E, Sigma, Dh, p)
                assert pr == (g == 4), (E, Sigma, g, pr)
                if pr:
                    tp["B4"] += 1
            else:
                pr = pred_C(E, Sigma, Dh, p)
                assert pr == (g > 0), (E, Sigma, g, pr)
                if pr:
                    tp["C"] += 1
    out = {
        "p": p,
        "ng": {k: dict(v) for k, v in ng.items()},
        "n1": dict(n1),
        "N1": int(sum(n1.values())),
        "N1_4": 4 * (tp["A4"] + tp["B4"] + tp["C"]),
        "tp": tp,
        "sec": time.time() - t0,
    }
    print(
        f"RESULT dict p={p}: ng={out['ng']} N1={out['N1']} N1_4={out['N1_4']} "
        f"tp={tp} [{out['sec']:.0f}s]",
        flush=True,
    )
    assert tp["A4"] == 576 and tp["B4"] == 576 and tp["C"] == 480
    assert out["N1_4"] == 6528
    return out


if __name__ == "__main__":
    for p in (97, 193, 641):
        verify_dictionary(p)
    print("N1_4 dictionary CLOSED (A4∪B4∪C = 6528)", flush=True)
