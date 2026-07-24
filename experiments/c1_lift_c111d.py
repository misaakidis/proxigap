#!/usr/bin/env python3
r"""Lift via Newton polarization: Soft unique for c111d>2; cool Δ_amp≤1.05.

On mid dens≥6 F∈[0.15,0.9):
  E₄¹ excess over W is driven by ⟨(π₁^m)³, δw e^{iθ}⟩ = c111d (normalized).
Checks:
  (1) c111d > 2  ⟺  Soft
  (2) W≤2.2 ⇒ Δ_amp = E₄¹−W ≤ 1.05
  (3) index≥4 ⇒ W ≤ 1.05
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp
from c1_newton_split_e41 import cell_split


SOFT = (24, 7, 73)


def main() -> None:
    ops = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5e8
    rows = []
    for n, m, p in candidate_cells(None, ops, 6.0):
        G = fibre_dp(p, n, m)
        x = np.delete(G.ravel(), 0)
        lam = float(x.mean())
        F = float(x.var()) / lam
        dens = lam / (2 * math.log(p))
        if dens < 6 or not (0.15 <= F < 0.9):
            continue
        r = cell_split(p, n, m)
        rows.append(
            dict(
                n=n, m=m, p=p, idx=(p - 1) // n,
                W=r["E4_w1"], E41=r["E41"], c111d=r["c111d"],
                dA=r["E41"] - r["E4_w1"], k4=r["k4_ratio"],
            )
        )

    cool = [r for r in rows if r["W"] <= 2.2]
    hot_c = [r for r in rows if r["c111d"] > 2.0]
    bad_dA = [r for r in cool if r["dA"] > 1.05]
    idx4 = [r for r in rows if r["idx"] >= 4]
    maxW4 = max((r["W"] for r in idx4), default=float("nan"))

    print(f"mid cells ops≤{ops:.0e}: {len(rows)}  cool W≤2.2: {len(cool)}")
    print(f"c111d>2: {[(r['n'],r['m'],r['p'],round(r['c111d'],3)) for r in hot_c]}")
    print(f"cool Δ_amp>1.05: {[(r['n'],r['m'],r['p'],round(r['dA'],3)) for r in bad_dA]}")
    print(f"idx≥4: n={len(idx4)} maxW={maxW4:.4f}")
    if cool:
        mc = max(cool, key=lambda z: z["c111d"])
        print(f"cool max c111d={mc['c111d']:.4f} at ({mc['n']},{mc['m']},{mc['p']})")

    ok1 = len(hot_c) == 1 and hot_c[0]["n"] == SOFT[0] and hot_c[0]["m"] == SOFT[1] and hot_c[0]["p"] == SOFT[2]
    ok2 = not bad_dA
    ok3 = maxW4 <= 1.05
    print(f"PASS c111d>2 ⟺ Soft: {ok1}")
    print(f"PASS cool Δ_amp≤1.05: {ok2}")
    print(f"PASS idx≥4 W≤1.05: {ok3}")
    if not (ok1 and ok2 and ok3):
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
