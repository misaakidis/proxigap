#!/usr/bin/env python3
r"""Variance–spike identity: Exc ⇒ var_frac large enough.

Exact:
  SS := Σ_{s≠0}(G(s)−λ)² = N_z · Var(G) = N_z · F · λ
  var_frac := |O_max| (N̄−λ)² / SS

Necessary for N̄ > pois = λ + √(2λ log N_z):
  var_frac > |O_max| · 2 log N_z / (N_z · F)   =: vf_need(F)

(If the max orbit were the only excess, equality nearly holds.)

Rethink P0: under F<0.9, prove var_frac ≤ vf_need(F), except (24,7,73).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import analyze, candidate_cells


def vf_need(p: int, max_size: int, F: float) -> float:
    Nz = p * p - 1
    if F <= 0:
        return float("inf")
    return max_size * (2 * math.log(Nz)) / (Nz * F)


def main() -> None:
    cells = candidate_cells(None, 5e8, 6.0)
    print(f"candidates: {len(cells)}")
    rows = []
    for n, m, p in cells:
        r = analyze(p, n, m)
        if r["dens"] < 6:
            continue
        r["vf_need"] = vf_need(p, r["max_size"], r["F"])
        r["vf_ratio"] = r["var_frac"] / r["vf_need"] if r["vf_need"] > 0 else float("nan")
        # necessary condition check
        r["nec_Exc"] = r["var_frac"] > r["vf_need"] + 1e-12
        rows.append(r)

    exc = [r for r in rows if r["Nbar_pois"] > 1]
    ok = [r for r in rows if r["Nbar_pois"] <= 1]
    print(f"cells={len(rows)} Exc={len(exc)}")

    # Does Exc ⇒ vf > vf_need?
    bad_nec = [r for r in exc if not r["nec_Exc"]]
    print(f"Exc with vf ≤ vf_need (should be 0): {len(bad_nec)}")
    for r in bad_nec[:5]:
        print(
            f"  FAIL nec ({r['n']},{r['m']},{r['p']}) "
            f"vf={r['var_frac']:.4f} need={r['vf_need']:.4f} F={r['F']:.2f}"
        )

    # OK with vf > vf_need? (sufficient fails)
    false_pos = [r for r in ok if r["nec_Exc"]]
    print(f"OK with vf > vf_need (necessary≠sufficient): {len(false_pos)}")

    # F<0.9: compare vf vs need
    fano = [r for r in rows if r["F"] < 0.9]
    fano_exc = [r for r in fano if r["Nbar_pois"] > 1]
    fano_ok = [r for r in fano if r["Nbar_pois"] <= 1]
    print(f"\nF<0.9: {len(fano)} cells, Exc={len(fano_exc)}")
    print("F<0.9 Exc:")
    for r in sorted(fano_exc, key=lambda z: -z["vf_ratio"]):
        print(
            f"  ({r['n']},{r['m']},{r['p']}) F={r['F']:.3f} "
            f"vf={r['var_frac']:.4f} need={r['vf_need']:.4f} "
            f"ratio={r['vf_ratio']:.3f} N̄/pois={r['Nbar_pois']:.3f}"
        )

    # Headroom: among F<0.9 OK, max vf/vf_need
    ratios_ok = [r["vf_ratio"] for r in fano_ok]
    ratios_exc = [r["vf_ratio"] for r in fano_exc]
    print(
        f"\nF<0.9 OK  vf/need: max={max(ratios_ok):.3f} med={float(np.median(ratios_ok)):.3f}"
    )
    print(
        f"F<0.9 Exc vf/need: min={min(ratios_exc):.3f} "
        f"{[round(x,3) for x in ratios_exc]}"
    )

    # Margin: max vf among F<0.9 OK vs need at those cells
    worst = max(fano_ok, key=lambda r: r["vf_ratio"])
    print(
        f"worst F<0.9 OK by vf/need: ({worst['n']},{worst['m']},{worst['p']}) "
        f"vf={worst['var_frac']:.4f} need={worst['vf_need']:.4f} "
        f"ratio={worst['vf_ratio']:.3f} N̄/pois={worst['Nbar_pois']:.3f}"
    )

    # Separating: among F<0.9, is vf > vf_need only at 2473?
    cross = [r for r in fano if r["nec_Exc"]]
    print(f"\nF<0.9 ∧ vf>vf_need: {len(cross)} cells")
    for r in sorted(cross, key=lambda z: -z["vf_ratio"]):
        tag = "EXC" if r["Nbar_pois"] > 1 else "ok "
        print(
            f"  {tag} ({r['n']},{r['m']},{r['p']}) F={r['F']:.3f} "
            f"ratio={r['vf_ratio']:.3f} N̄/pois={r['Nbar_pois']:.3f}"
        )

    # Propose lemma: F<0.9 ⇒ vf ≤ c * vf_need with c<1 except 2473
    for c in (0.5, 0.8, 0.95, 0.99, 1.0):
        viol = [
            r
            for r in fano
            if (r["n"], r["m"], r["p"]) != (24, 7, 73) and r["vf_ratio"] > c
        ]
        print(f"  F<0.9 \\ {{2473}} with vf/need > {c}: {len(viol)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
