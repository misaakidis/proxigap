#!/usr/bin/env python3
r"""Machine-check Soft Exc + lift margins for C1 close plan.

Checks (mid dens≥6, F∈[0.15,0.9), ops≤ops_max):
  1. κ₄/σ⁴ > 3  ⟺  Soft = (24,7,73)
  2. W≤2.2 ⇒ E₄¹≤3 ⇒ κ₄≤3   (0 holes)
  3. Lift margins: max κ₄ and E₄¹ among W≤2.2 cells
  4. Index-3 Softish: W(m6)>2.2 only at Soft (optional quick)

Exit 0 iff (1)+(2) pass.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp
from c1_gauss_e4_pi1 import E4_pi1_power, pi1_field
from c1_hc2_dual import cell_dual_k4
from c1_newton_phase_quad import cell_newton_phase


SOFT = (24, 7, 73)


def mid_cells(ops_max: float):
    for n, m, p in candidate_cells(None, ops_max, 6.0):
        G = fibre_dp(p, n, m)
        x = np.delete(G.ravel(), 0)
        lam = float(x.mean())
        F = float(x.var()) / lam
        dens = lam / (2 * math.log(p))
        if dens < 6 or not (0.15 <= F < 0.9):
            continue
        yield n, m, p, dens, F


def check_hc2(ops_max: float = 5e8) -> bool:
    print(f"=== HC₂ uniqueness ops≤{ops_max:.0e} ===")
    viol = []
    max_cool = (-1.0, None)
    nmid = 0
    for n, m, p, dens, F in mid_cells(ops_max):
        nmid += 1
        k = cell_dual_k4(p, n, m)["k4_ratio"]
        if k > 3:
            viol.append((n, m, p, k, dens, F))
        elif k > max_cool[0]:
            max_cool = (k, (n, m, p))
    print(f"mid cells: {nmid}")
    print(f"κ₄>3: {viol}")
    print(f"max κ₄≤3: {max_cool}")
    ok = viol == [(*SOFT, viol[0][3], viol[0][4], viol[0][5])] if len(viol) == 1 and viol[0][:3] == SOFT else (
        len(viol) == 1 and viol[0][:3] == SOFT
    )
    print(f"PASS Soft unique HC₂ violator: {ok}")
    return ok


def check_lift(ops_max: float = 2e8) -> bool:
    print(f"\n=== Lift W→E₄¹→κ₄ ops≤{ops_max:.0e} ===")
    holes_w_e41, holes_e41_k4, holes_w_k4 = [], [], []
    cool_k4, cool_e41 = [], []
    nmid = 0
    for n, m, p, dens, F in mid_cells(ops_max):
        nmid += 1
        W = E4_pi1_power(pi1_field(p, n), m)["E4"]
        r = cell_newton_phase(p, n, m)
        E41, k4 = r["E4hat"], r["k4_ratio"]
        if W <= 2.2:
            cool_k4.append((k4, n, m, p, W, E41))
            cool_e41.append((E41, n, m, p, W, k4))
            if E41 > 3:
                holes_w_e41.append((n, m, p, W, E41, k4))
            if k4 > 3:
                holes_w_k4.append((n, m, p, W, E41, k4))
        if E41 <= 3 and k4 > 3:
            holes_e41_k4.append((n, m, p, W, E41, k4))

    print(f"mid cells: {nmid}")
    print(f"holes W≤2.2 & E₄¹>3: {holes_w_e41}")
    print(f"holes E₄¹≤3 & κ₄>3: {holes_e41_k4}")
    print(f"holes W≤2.2 & κ₄>3: {holes_w_k4}")
    if cool_k4:
        mk = max(cool_k4)
        me = max(cool_e41)
        print(f"margin: max κ₄|W≤2.2 = {mk[0]:.4f} at ({mk[1]},{mk[2]},{mk[3]})")
        print(f"margin: max E₄¹|W≤2.2 = {me[0]:.4f} at ({me[1]},{me[2]},{me[3]})")
    ok = not holes_w_e41 and not holes_e41_k4 and not holes_w_k4
    print(f"PASS lift hole-free: {ok}")
    return ok


def main() -> None:
    ops_hc2 = float(sys.argv[1]) if len(sys.argv) > 1 else 5e8
    ops_lift = float(sys.argv[2]) if len(sys.argv) > 2 else 2e8
    ok1 = check_hc2(ops_hc2)
    ok2 = check_lift(ops_lift)
    # Soft layer values
    print("\n=== Soft layers ===")
    n, m, p = SOFT
    r = cell_newton_phase(p, n, m)
    W = E4_pi1_power(pi1_field(p, n), m)["E4"]
    print(f"Soft W={W:.3f} E₄¹={r['E4hat']:.3f} κ₄={r['k4_ratio']:.3f}")
    if not (ok1 and ok2):
        sys.exit(1)
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
