#!/usr/bin/env python3
r"""EV residual vs poisMax — Soft uniqueness for max outliers.

Note: current poisMax := λ + √(2 λ log N_z) IS the classical EV/Gumbel
scale used in the dens≥6 certificate. This script reports:

  (1) Soft unique for N̄ > poisMax (= EV) under mid dens≥6 F∈[0.15,0.9)?
  (2) Margins: closest cool cells under EV
  (3) Raw N̄/λ (annealed mean only — no log-factor) for context
  (4) Optional looser EV: λ + √(2 λ log log N_z) if loglog > 1

If many cells violate a tighter EV but pass pois, Exc policy stays pois-based.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import analyze, candidate_cells


SOFT = (24, 7, 73)


def ev_bound(lam: float, Nz: int, kind: str = "pois") -> float:
    if kind == "pois":
        return lam + math.sqrt(2 * lam * math.log(Nz))
    if kind == "loglog":
        ll = math.log(math.log(Nz)) if Nz > math.e**math.e else 1.0
        return lam + math.sqrt(2 * lam * max(ll, 1.0))
    if kind == "mean_only":
        return lam
    raise ValueError(kind)


def main() -> None:
    ops_max = float(sys.argv[1]) if len(sys.argv) > 1 else 2e8
    cells = candidate_cells(None, ops_max, 6.0)
    rows = []
    for n, m, p in cells:
        r = analyze(p, n, m)
        if r["dens"] < 6 or not (0.15 <= r["F"] < 0.9):
            continue
        Nz = p * p - 1
        lam = r["lam"]
        Nbar = r["Nbar"]
        pois = r["pois"]
        assert abs(pois - ev_bound(lam, Nz, "pois")) < 1e-9
        rows.append(
            dict(
                n=n, m=m, p=p, dens=r["dens"], F=r["F"], lam=lam, Nbar=Nbar,
                pois=pois,
                R_pois=Nbar / pois,
                R_lam=Nbar / lam,
                R_loglog=Nbar / ev_bound(lam, Nz, "loglog"),
                margin_pois=pois - Nbar,
            )
        )

    print(f"=== EV residual mid dens≥6 F∈[0.15,0.9) ops≤{ops_max:.0e} ===")
    print(f"mid cells: {len(rows)}")
    print("NOTE: poisMax = λ + √(2λ log N_z)  (same as classical EV bound)")

    viol_pois = [r for r in rows if r["R_pois"] > 1]
    viol_ll = [r for r in rows if r["R_loglog"] > 1]
    print(f"\nN̄ > poisMax (=EV): {len(viol_pois)}")
    for r in sorted(viol_pois, key=lambda z: -z["R_pois"]):
        tag = "SOFT" if (r["n"], r["m"], r["p"]) == SOFT else ""
        print(
            f"  ({r['n']},{r['m']},{r['p']}) N̄/pois={r['R_pois']:.4f} "
            f"N̄/λ={r['R_lam']:.3f} margin={r['margin_pois']:.2f} {tag}"
        )

    print(f"\nN̄ > λ+√(2λ loglog N_z): {len(viol_ll)}  (looser — more violators expected)")
    for r in sorted(viol_ll, key=lambda z: -z["R_loglog"])[:8]:
        tag = "SOFT" if (r["n"], r["m"], r["p"]) == SOFT else ""
        print(
            f"  ({r['n']},{r['m']},{r['p']}) N̄/ll={r['R_loglog']:.4f} "
            f"N̄/pois={r['R_pois']:.4f} {tag}"
        )

    cool = [r for r in rows if r["R_pois"] <= 1]
    print("\n=== Closest cool margins under poisMax (tightest) ===")
    for r in sorted(cool, key=lambda z: z["margin_pois"])[:8]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) margin={r['margin_pois']:.3f} "
            f"N̄/pois={r['R_pois']:.4f} dens={r['dens']:.1f} F={r['F']:.3f}"
        )

    print("\n=== Soft vs cool N̄/λ (raw annealed) ===")
    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == SOFT)
    print(f"  Soft N̄/λ={soft['R_lam']:.3f} N̄/pois={soft['R_pois']:.4f}")
    print(f"  cool max N̄/λ={max(r['R_lam'] for r in cool):.3f}")
    print(f"  cool max N̄/pois={max(r['R_pois'] for r in cool):.4f}")

    soft_only = (
        len(viol_pois) == 1
        and (viol_pois[0]["n"], viol_pois[0]["m"], viol_pois[0]["p"]) == SOFT
    )
    print(f"\nPASS Soft unique N̄>poisMax(=EV): {soft_only}")
    print(
        "READ: Exc policy = poisMax/EV. Soft Wick/HC₂ optional unless "
        "proving bulk max≤EV via fourth moments."
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
