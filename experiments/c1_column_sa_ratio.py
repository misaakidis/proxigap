#!/usr/bin/env python3
r"""Column self-averaging ratios — C1-native measurement.

For each even n∈[12,32], dens-eligible m, primes p≡1 (mod n) with dens≥6
and ops≤ops_max: compute N̄/λ and N̄/pois on mid F∈[0.15,0.9). Flag Exc.

Soft should appear as an in-column defect on n=24, not a new mechanism.
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import analyze, candidate_cells


SOFT = (24, 7, 73)


def main() -> None:
    ops_max = float(sys.argv[1]) if len(sys.argv) > 1 else 2e8
    cells = candidate_cells(None, ops_max, 6.0)
    by_n: dict[int, list[dict]] = defaultdict(list)
    rows: list[dict] = []
    for n, m, p in cells:
        r = analyze(p, n, m)
        if r["dens"] < 6 or not (0.15 <= r["F"] < 0.9):
            continue
        rows.append(r)
        by_n[n].append(r)

    print(f"=== Column SA mid dens≥6 F∈[0.15,0.9) ops≤{ops_max:.0e} ===")
    print(f"mid cells: {len(rows)}")

    exc = [r for r in rows if r["Nbar_pois"] > 1]
    print(f"Exc N̄>pois: {len(exc)}")
    for r in sorted(exc, key=lambda z: -z["Nbar_pois"]):
        tag = "SOFT" if (r["n"], r["m"], r["p"]) == SOFT else ""
        print(
            f"  ({r['n']},{r['m']},{r['p']}) dens={r['dens']:.1f} F={r['F']:.3f} "
            f"N̄/pois={r['Nbar_pois']:.4f} N̄/λ={r['Nbar']/r['lam']:.3f} {tag}"
        )

    print("\n=== Per-column (n) summary ===")
    print(f"{'n':>4} {'#':>4} {'max N̄/pois':>11} {'#Exc':>5} {'max cell':20}")
    for n in sorted(by_n):
        rs = by_n[n]
        worst = max(rs, key=lambda z: z["Nbar_pois"])
        nexc = sum(1 for z in rs if z["Nbar_pois"] > 1)
        print(
            f"{n:4d} {len(rs):4d} {worst['Nbar_pois']:11.4f} {nexc:5d} "
            f"({worst['n']},{worst['m']},{worst['p']})"
        )

    print("\n=== Soft column n=24 (all mid m,p) ===")
    col24 = sorted(by_n.get(24, []), key=lambda z: (z["p"], z["m"]))
    for r in col24:
        tag = "SOFT" if (r["n"], r["m"], r["p"]) == SOFT else ""
        mark = ">" if r["Nbar_pois"] > 1 else " "
        print(
            f"  ({r['n']},{r['m']},{r['p']}) idx={(r['p']-1)//r['n']} "
            f"dens={r['dens']:5.1f} F={r['F']:.3f} "
            f"N̄/λ={r['Nbar']/r['lam']:6.3f} N̄/pois={r['Nbar_pois']:.4f}{mark} {tag}"
        )

    soft_only = (
        len(exc) == 1
        and (exc[0]["n"], exc[0]["m"], exc[0]["p"]) == SOFT
    )
    print(f"\nPASS Soft unique Exc mid-band: {soft_only}")
    if not soft_only and exc:
        print("NOTE: Exc list not Soft-singleton — inspect above.")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
