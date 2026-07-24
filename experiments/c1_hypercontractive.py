#!/usr/bin/env python3
r"""Hypercontractive moment comparison for fibre G — site and orbit.

Target lemma: centered field X=G−λ satisfies, for some absolute C,
    (E|X|^{2k})^{1/k}  ≤  (C k σ²)^k / wait — standard HC form:

    ‖X‖_{2k}  ≤  C √k  ‖X‖_2     i.e.  (E|X|^{2k})^{1/(2k)} ≤ C √k √(Fλ)

which implies Bernstein-type max ≲ √(Fλ log N) after optimizing k.

Tests:
  1) site:  ρ_k = ‖X‖_{2k} / (√k √(Fλ)); want ρ_k ≲ C on liquids
  2) orbit: same on {g_O − λ} over ν orbits (honest EV sample)
  3) extract C_*(cell)=max_{k=2..K} ρ_k; census under F<0.9
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import analyze, candidate_cells, fibre_dp, mu_n, orbit_stats


def rho_profile(xc: np.ndarray, prox: float, kmax: int = 6) -> list[float]:
    """ρ_k = ‖X‖_{2k} / (√k √prox) for k=1..kmax. ρ_1≡1 if prox=Var."""
    out = []
    sig = math.sqrt(max(prox, 1e-18))
    for k in range(1, kmax + 1):
        m = float(np.mean(np.abs(xc) ** (2 * k)))
        nrm = m ** (1 / (2 * k))
        out.append(nrm / (math.sqrt(k) * sig))
    return out


def cell_hc(p: int, n: int, m: int) -> dict:
    hist = fibre_dp(p, n, m)
    H = mu_n(p, n)
    x = np.delete(hist.ravel(), 0)
    lam = float(x.mean())
    F = float(x.var()) / lam
    prox = F * lam
    xc = x - lam
    Nz = p * p - 1
    Nbar = float(x.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    pois_F = lam + math.sqrt(2 * prox * math.log(Nz))

    orb = orbit_stats(hist, H, p)
    g = orb["heights"]
    # variance of orbit heights (should ≈ Fλ if equal sizes)
    lam_o = float(g.mean())
    var_o = float(g.var())
    prox_o = var_o if var_o > 0 else prox
    gc = g - lam_o
    nu = len(g)
    pois_o = lam_o + math.sqrt(2 * lam_o * math.log(nu))
    pois_oF = lam_o + math.sqrt(2 * prox_o * math.log(nu))

    rho_s = rho_profile(xc, prox)
    rho_o = rho_profile(gc, prox_o)
    return dict(
        n=n, m=m, p=p, F=F, lam=lam, Nbar=Nbar,
        Nbar_pois=Nbar / pois, Nbar_pois_F=Nbar / pois_F,
        rho_s=rho_s, C_s=max(rho_s[1:]),  # k≥2
        rho_o=rho_o, C_o=max(rho_o[1:]),
        Nbar_pois_o=Nbar / pois_o, Nbar_pois_oF=Nbar / pois_oF,
        nu=nu, var_frac=orb["max_size"] * (Nbar - lam) ** 2 / max(float(np.sum(xc**2)), 1e-18),
    )


def main() -> None:
    # Key cells first
    keys = [
        (24, 8, 73), (24, 12, 73), (32, 8, 193), (32, 8, 257),
        (32, 8, 97), (24, 7, 73),
        (24, 12, 193), (32, 8, 353), (30, 8, 271),
        (32, 10, 449), (28, 14, 673), (32, 11, 449),
    ]
    print("=== key cells: C_*=max_{k≥2} ρ_k  (want O(1) for HC) ===")
    print(
        f"{'cell':16} {'F':>5} {'C_s':>5} {'C_o':>5} {'N/p':>5} {'N/pF':>5} "
        f"{'N/oF':>5}  rho_s[2..5]"
    )
    for n, m, p in keys:
        if (p - 1) % n:
            continue
        r = cell_hc(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16),
            f"{r['F']:5.2f}",
            f"{r['C_s']:5.2f}",
            f"{r['C_o']:5.2f}",
            f"{r['Nbar_pois']:5.3f}",
            f"{r['Nbar_pois_F']:5.3f}",
            f"{r['Nbar_pois_oF']:5.3f}",
            " ".join(f"{x:.2f}" for x in r["rho_s"][1:5]),
        )

    # Census F<0.9 on ops≤2e8
    print("\n=== census F<0.9 (ops≤2e8): C_s distribution ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        r = analyze(p, n, m)
        if r["dens"] < 6 or r["F"] >= 0.9:
            continue
        # lighter: reuse analyze fields + quick hist for rho
        h = cell_hc(p, n, m)
        rows.append(h)

    Cs = np.array([r["C_s"] for r in rows])
    Co = np.array([r["C_o"] for r in rows])
    print(f"F<0.9 cells: {len(rows)}")
    print(
        f"  C_s: min={Cs.min():.2f} med={np.median(Cs):.2f} "
        f"p90={np.percentile(Cs,90):.2f} max={Cs.max():.2f}"
    )
    print(
        f"  C_o: min={Co.min():.2f} med={np.median(Co):.2f} "
        f"p90={np.percentile(Co,90):.2f} max={Co.max():.2f}"
    )

    # Does C_s ≤ C0 certify N̄≤pois?
    for C0 in (1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0):
        under = [r for r in rows if r["C_s"] <= C0]
        viol = [r for r in under if r["Nbar_pois"] > 1]
        soft = [r for r in rows if r["Nbar_pois"] > 1]
        caught = [r for r in soft if r["C_s"] > C0]
        print(
            f"  C_s≤{C0}: {len(under)} cells; N̄>pois among them: "
            f"{[(r['n'],r['m'],r['p']) for r in viol]}; "
            f"Exc caught by C_s>{C0}: {len(caught)}/{len(soft)}"
        )

    # Same for C_o and pois / pois_oF
    print("\n=== C_o vs max ===")
    for C0 in (1.3, 1.5, 1.8, 2.0, 2.5):
        under = [r for r in rows if r["C_o"] <= C0]
        viol_p = [r for r in under if r["Nbar_pois"] > 1]
        viol_oF = [r for r in under if r["Nbar_pois_oF"] > 1]
        print(
            f"  C_o≤{C0}: n={len(under)} Exc_pois={len(viol_p)} "
            f"Exc_pois_oF={len(viol_oF)} "
            f"pois_list={[(r['n'],r['m'],r['p']) for r in viol_p]}"
        )

    # Top C_s among F<0.9
    print("\nTop C_s in F<0.9:")
    for r in sorted(rows, key=lambda z: -z["C_s"])[:12]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) C_s={r['C_s']:.2f} C_o={r['C_o']:.2f} "
            f"F={r['F']:.3f} N/pois={r['Nbar_pois']:.3f} N/pF={r['Nbar_pois_F']:.3f} "
            f"vf={r['var_frac']:.3f}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
