"""A-live2 residual census / collapse (s_census_pricing §25).

PREDICTIONS (before run, 2026-07-18):
  P1: A-live2 configs = 96·a(p); a(97)=34, a(193)=14, a(641)=4.
  P2: At p=257, 4 < a(p) < 14.
  P3: At p=673, a(p)=0.
  P4: A4 count stays 576.
  P5: Zero-mid A-live2 dies before one-mid as p grows.

Claim: [FACT-C] for exact counts; asymptotic N1→6528 remains [CONJ]
until A-live2 Boolean is closed or proven O(1)/empty for all large p.
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from itertools import combinations, product
from multiprocessing import Pool

sys.path.insert(0, "notes")
from verify_live_pair_lift32 import (  # noqa: E402
    AGR2,
    N,
    NUNK,
    S0,
    cell_of,
    coeff_matrix,
)
from verify_live_pair_lift32_cover import pattern  # noqa: E402
from verify_live_pair_lift32_signs import (  # noqa: E402
    fiber_cd,
    omit_pt,
    pred_A4,
)
from verify_rung32 import build_domain  # noqa: E402


def n_mid_edges(E, Sigma, om, p):
    om2 = (om * om) % p
    ys = list(Sigma)
    return sum(
        1 for i, j in combinations(range(4), 2) if (ys[i] * ys[j] - om2) % p == 0
    )


def _worker(args):
    p, E_list = args
    Dh = sorted({x * x % p for x in build_domain(p, N)})
    cells = sorted({cell_of(y, p) for y in Dh})
    hist = Counter()
    mid_hist = Counter()
    for E in E_list:
        E = tuple(E)
        rest = [y for y in Dh if y not in E]
        for Sigma in combinations(rest, S0):
            Sigma = tuple(Sigma)
            if pattern(E, Sigma, Dh, p) != "A":
                continue
            if pred_A4(E, Sigma, Dh, p):
                hist[4] += 1
                continue
            g = 0
            for signs in product((-1, 1), repeat=S0):
                rows = coeff_matrix(E, Sigma, signs, p)
                if not rows:
                    continue
                cd, rA = fiber_cd(rows, E, Sigma, Dh, cells, p)
                if rA == NUNK and cd == 1:
                    g += 1
            hist[g] += 1
            if g == 2:
                om = omit_pt(E, Sigma, Dh, p)
                mid_hist[n_mid_edges(E, Sigma, om, p)] += 1
    return dict(hist), dict(mid_hist)


def census_A(p: int, nproc: int = 8) -> dict:
    Dh = sorted({x * x % p for x in build_domain(p, N)})
    Es = list(combinations(Dh, AGR2))
    chunks = [Es[i::nproc] for i in range(nproc)]
    t0 = time.time()
    with Pool(nproc) as pool:
        parts = pool.map(_worker, [(p, ch) for ch in chunks])
    hist: Counter = Counter()
    mid: Counter = Counter()
    for h, m in parts:
        hist.update(h)
        mid.update(m)
    A2 = hist.get(2, 0)
    A4 = hist.get(4, 0)
    out = {
        "p": p,
        "hist": dict(hist),
        "A2_geos": A2,
        "A2_cfgs": 2 * A2,
        "A4": A4,
        "a": (2 * A2) // 96 if A2 else 0,
        "mid": dict(mid),
        "sec": time.time() - t0,
    }
    print(
        f"RESULT A-live2 p={p}: geos_by_g={out['hist']} "
        f"A2_cfgs={out['A2_cfgs']} a(p)={out['a']} A4={A4} "
        f"mid={out['mid']} [{out['sec']:.0f}s]",
        flush=True,
    )
    assert A4 == 576, A4
    assert (2 * A2) % 96 == 0
    return out


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 193, 257, 641, 673]
    rows = []
    for p in primes:
        assert (p - 1) % 32 == 0, p
        rows.append(census_A(p))
    print("SUMMARY a(p):", {r["p"]: r["a"] for r in rows})
    print("DONE")
