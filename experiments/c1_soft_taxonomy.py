#!/usr/bin/env python3
r"""Classify Exc_max diseases: near-FALSE soft vs classical SOFT_B vs FALSE.

For dens≥6 / ops≤2e8 cells: F,Q,M, var_frac, axis?, N̄/pois, N̄/pois_orb.
Taxonomy:
  FALSE          F≥1
  SOFT_classical F<0.85 and N̄>pois   (expect only (24,7,73))
  SOFT_nearF     0.85≤F<1 and N̄>pois (large-C family)
  STAR_orb       F<1, N̄≤pois, N̄>pois_orb  (★-type under D6)
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import analyze, candidate_cells, fibre_dp, mu_n


def qm_split(hist: np.ndarray, C: int, p: int) -> tuple[float, float, float]:
    A = np.fft.fft2(hist)
    mag2 = np.abs(A) ** 2
    # A[0,0]=C; normalize excess mass as in softb diagnose
    Q = float(mag2[0, 1:].sum()) / (C * p * p)
    U = float(mag2[1:, 0].sum()) / (C * p * p)
    M = float(mag2[1:, 1:].sum()) / (C * p * p)
    return Q, U, M


def classify_row(r: dict) -> str:
    if r["F"] >= 1:
        return "FALSE"
    if r["Nbar_pois"] > 1:
        return "SOFT_c" if r["F"] < 0.85 else "SOFT_n"
    if r["Nbar_pois_orb"] > 1:
        return "STAR_o"  # Fano, max OK vs pois, Exc vs pois_orb
    if not r["holdsB"]:
        return "SOFT_B"  # Taylor fail, max OK both
    return "OK"


def main() -> None:
    cells = candidate_cells(None, 2e8, 6.0)
    print(f"candidates: {len(cells)}")
    rows = []
    for n, m, p in cells:
        r = analyze(p, n, m)
        if r["dens"] < 6:
            continue
        # Q/M from hist — recompute fibre once... analyze doesn't keep hist
        hist = fibre_dp(p, n, m)
        C = math.comb(n, m)
        Q, U, M = qm_split(hist, C, p)
        r["Q"], r["U"], r["M"] = Q, U, M
        r["cls"] = classify_row(r)
        rows.append(r)

    from collections import Counter

    print("\nclass counts:", Counter(r["cls"] for r in rows))

    def show(title: str, pred, lim=30):
        sel = [r for r in rows if pred(r)]
        sel = sorted(sel, key=lambda z: -z["Nbar_pois"])
        print(f"\n=== {title} ({len(sel)}) ===")
        print(
            f"{'cell':16} {'F':>5} {'Q':>5} {'M':>5} {'vf':>5} {'z':>5} "
            f"{'N/p':>5} {'N/o':>5} ax"
        )
        for r in sel[:lim]:
            print(
                f"({r['n']},{r['m']},{r['p']})".ljust(16),
                f"{r['F']:5.2f}",
                f"{r['Q']:5.2f}",
                f"{r['M']:5.2f}",
                f"{r['var_frac']:5.3f}",
                f"{r['z_max']:5.2f}",
                f"{r['Nbar_pois']:5.3f}",
                f"{r['Nbar_pois_orb']:5.3f}",
                int(r["on_axis"]),
            )

    show("SOFT_classical F<0.85 Exc_max", lambda r: r["cls"] == "SOFT_c")
    show("SOFT_nearFALSE 0.85≤F<1 Exc_max", lambda r: r["cls"] == "SOFT_n")
    show("FALSE Exc_max", lambda r: r["cls"] == "FALSE" and r["Nbar_pois"] > 1)
    show("STAR_orb (Fano, pois OK, pois_orb Exc)", lambda r: r["cls"] == "STAR_o")
    show("SOFT_B Taylor-fail max OK both", lambda r: r["cls"] == "SOFT_B")

    # Separating predicates
    print("\n=== separating predicates ===")
    soft_c = [r for r in rows if r["cls"] == "SOFT_c"]
    soft_n = [r for r in rows if r["cls"] == "SOFT_n"]
    false_e = [r for r in rows if r["cls"] == "FALSE" and r["Nbar_pois"] > 1]
    ok = [r for r in rows if r["cls"] == "OK"]

    def stats(name, rs, key):
        xs = [r[key] for r in rs]
        if not xs:
            print(f"  {name} {key}: empty")
            return
        print(
            f"  {name} {key}: min={min(xs):.3f} med={float(np.median(xs)):.3f} "
            f"max={max(xs):.3f}"
        )

    for key in ("F", "M", "Q", "var_frac", "z_max", "Nbar_pois"):
        stats("SOFT_c", soft_c, key)
        stats("SOFT_n", soft_n, key)
        stats("FALSE_e", false_e, key)
        stats("OK", ok, key)
        print()

    # Predicate: var_frac ≥ 0.05 separates SOFT_c from SOFT_n/FALSE?
    for thr in (0.02, 0.05, 0.08, 0.10):
        c_hit = sum(1 for r in soft_c if r["var_frac"] >= thr)
        n_hit = sum(1 for r in soft_n if r["var_frac"] >= thr)
        f_hit = sum(1 for r in false_e if r["var_frac"] >= thr)
        o_hit = sum(1 for r in ok if r["var_frac"] >= thr)
        print(
            f"  vf≥{thr}: SOFT_c {c_hit}/{len(soft_c)}, SOFT_n {n_hit}/{len(soft_n)}, "
            f"FALSE {f_hit}/{len(false_e)}, OK {o_hit}/{len(ok)}"
        )

    # M≥0.5 & F<0.85?
    print(
        f"  M≥0.5 among SOFT_c: {sum(1 for r in soft_c if r['M']>=0.5)}/{len(soft_c)}"
    )
    print(
        f"  M≥0.5 among SOFT_n: {sum(1 for r in soft_n if r['M']>=0.5)}/{len(soft_n)}"
    )

    # pois_orb certificate summary
    print("\n=== pois_orb certificate ===")
    exc_orb = [r for r in rows if r["Nbar_pois_orb"] > 1]
    fano_exc_orb = [r for r in exc_orb if r["F"] < 1]
    print(f"  Exc_orb: {len(exc_orb)} (was Exc_max {sum(1 for r in rows if r['Nbar_pois']>1)})")
    print(f"  F<1 Exc_orb: {len(fano_exc_orb)}")
    print(
        "  F<1 Exc_orb list:",
        [(r["n"], r["m"], r["p"], round(r["F"], 2), round(r["Nbar_pois_orb"], 3))
         for r in sorted(fano_exc_orb, key=lambda z: -z["Nbar_pois_orb"])],
    )

    # Deep 2473 height profile
    print("\n=== (24,7,73) orbit height profile ===")
    p, n, m = 73, 24, 7
    hist = fibre_dp(p, n, m)
    H = mu_n(p, n)
    from c1_dp_quotient_census import orbit_stats

    orb = orbit_stats(hist, H, p)
    g = np.sort(orb["heights"])[::-1]
    lam = float(np.delete(hist.ravel(), 0).mean())
    print(f"  ν={len(g)} λ={lam:.2f} top10 heights={g[:10].round(1).tolist()}")
    print(f"  top/λ={[round(x / lam, 2) for x in g[:10]]}")
    print(
        f"  percentiles: p50={np.percentile(g,50):.1f} p90={np.percentile(g,90):.1f} "
        f"p99={np.percentile(g,99):.1f} max={g[0]:.1f}"
    )
    # how many orbits above pois / pois_orb
    Nz = p * p - 1
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    pois_o = lam + math.sqrt(2 * lam * math.log(len(g)))
    print(
        f"  #orbits >pois: {int((g>pois).sum())}  >pois_orb: {int((g>pois_o).sum())}"
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
