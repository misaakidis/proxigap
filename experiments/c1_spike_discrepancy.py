#!/usr/bin/env python3
r"""Spike lemma audit + (D2) angular discrepancy vs K_eff / condensation.

1. Spike: relate z_max to z_pois=√(2 log N_z). Show where
   `F<1 ∧ z≤4.5 ⇒ N̄≤pois` is tautological (4.5 < z_pois) vs contentful.

2. Discrepancy: for phases θ_a = (u a + v a²)/p on μ_n (or axis μ_{n/2}),
   compute star discrepancy D* and Erdős–Turán proxy max_{k≤K}|π_k|/n;
   correlate with axis L / K_eff / z_max.
"""
from __future__ import annotations

import math
import sys
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import analyze, candidate_cells, mu_n
from c1_newton_majorant import actual_e_from_omegas, pi_axis


def prim_root(p: int) -> int:
    fac, nn, q = [], p - 1, 2
    while q * q <= nn:
        if nn % q == 0:
            fac.append(q)
            while nn % q == 0:
                nn //= q
        q += 1
    if nn > 1:
        fac.append(nn)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def star_disc(thetas: np.ndarray) -> float:
    """Star discrepancy of points in [0,1)."""
    x = np.sort(thetas % 1.0)
    N = len(x)
    # D* = max_i max(i/N - x_i, x_i - (i-1)/N)
    i = np.arange(1, N + 1)
    d1 = i / N - x
    d2 = x - (i - 1) / N
    return float(max(np.max(d1), np.max(d2)))


def axis_disc_Ke(p: int, n: int, m: int) -> dict:
    """Worst-coset discrepancy + K_eff + L."""
    assert n % 2 == 0
    N = n // 2
    Gamma = mu_n(p, N).tolist() if hasattr(mu_n(p, N), "tolist") else list(mu_n(p, N))
    # mu_n returns ndarray
    Gamma = [int(x) for x in mu_n(p, N)]
    C = comb(n, m)
    g = prim_root(p)
    ncos = (p - 1) // N
    null = sum(math.sqrt(comb(N, j) * comb(N, m - j)) for j in range(m + 1))
    Lnull = null / math.sqrt(C * p)
    best = None
    for jr in range(ncos):
        v = pow(g, jr, p)
        thetas = np.array([((v * s) % p) / p for s in Gamma], dtype=np.float64)
        D = star_disc(thetas)
        # cluster near 1/2 (phase −1)
        near = float(np.mean(np.abs(thetas - 0.5) < 0.1))
        abs_pi = pi_axis(p, Gamma, v, m)
        P = max(abs_pi[1:]) if m else 0.0
        ET = max(abs_pi[k] / N for k in range(1, min(m, 8) + 1))
        omegas = [np.exp(2j * np.pi * ((v * s) % p) / p) for s in Gamma]
        e = actual_e_from_omegas(omegas, m)
        A = sum(e[j] * e[m - j] for j in range(m + 1))
        L = abs(A) / math.sqrt(C * p)
        Keff = math.sqrt(L / Lnull) if Lnull > 0 else float("nan")
        Ks = [
            abs(e[j]) / math.sqrt(comb(N, j)) if comb(N, j) else 0.0
            for j in range(m + 1)
        ]
        row = dict(
            v=v, D=D, near=near, ET=ET, P=P, L=L, Keff=Keff, CohK=max(Ks),
        )
        if best is None or L > best["L"]:
            best = row
    best["Lnull"] = Lnull
    return best


def spike_audit(ops_max: float | None = 2e8) -> None:
    cells = candidate_cells(None, ops_max, 6.0)
    print(f"spike audit candidates: {len(cells)} (ops_max={ops_max})")
    rows = []
    for n, m, p in cells:
        r = analyze(p, n, m)
        if r["dens"] < 6:
            continue
        Nz = p * p - 1
        z_pois = math.sqrt(2 * math.log(Nz))
        z_orb = math.sqrt(2 * math.log(r["nu"]))
        r["z_pois"] = z_pois
        r["z_orb"] = z_orb
        r["gap"] = r["z_max"] - z_pois  # >0 ⇒ Exc_max
        rows.append(r)

    fano = [r for r in rows if r["F"] < 1]
    exc = [r for r in rows if r["Nbar_pois"] > 1]
    fano_exc = [r for r in fano if r["Nbar_pois"] > 1]

    print(f"\ntotal={len(rows)} F<1={len(fano)} Exc_max={len(exc)} F<1∩Exc={len(fano_exc)}")

    # tautology region: zcut < z_pois ⇒ z≤zcut ⇒ N̄≤pois always
    for zcut in (4.0, 4.5, 5.0):
        taut = [r for r in rows if r["z_pois"] > zcut]
        content = [r for r in fano if r["z_pois"] <= zcut]
        fail = [r for r in fano if r["z_max"] <= zcut and r["Nbar_pois"] > 1]
        print(
            f"  z≤{zcut}: tautological on {len(taut)}/{len(rows)} cells "
            f"(z_pois>zcut); F<1 in contentful p-band: {len(content)}; "
            f"exceptions: {[(r['n'],r['m'],r['p']) for r in fail]}"
        )

    print("\nF<1 Exc_max detail (z vs z_pois):")
    for r in sorted(fano_exc, key=lambda z: -z["Nbar_pois"]):
        print(
            f"  ({r['n']},{r['m']},{r['p']}) F={r['F']:.2f} "
            f"N̄/pois={r['Nbar_pois']:.3f} z={r['z_max']:.2f} "
            f"z_pois={r['z_pois']:.2f} gap={r['gap']:.2f} "
            f"z_orb={r['z_orb']:.2f} vf={r['var_frac']:.3f}"
        )

    # contentful claim: among F<1 with p such that z_pois < 4.5, max gap above pois
    content_fano = [r for r in fano if r["z_pois"] < 4.5]
    content_exc = [r for r in content_fano if r["Nbar_pois"] > 1]
    print(
        f"\nContentful band z_pois<4.5: {len(content_fano)} F<1 cells, "
        f"{len(content_exc)} Exc_max"
    )
    if content_exc:
        for r in content_exc:
            print(
                f"  only Exc: ({r['n']},{r['m']},{r['p']}) "
                f"z-z_pois={r['gap']:.3f}"
            )
    # margin: all F<1 OK cells have z ≤ z_pois (by def of OK)
    # among F<1, distribution of z/z_pois
    ratios = [r["z_max"] / r["z_pois"] for r in fano]
    print(
        f"F<1 z/z_pois: min={min(ratios):.3f} median={float(np.median(ratios)):.3f} "
        f"max={max(ratios):.3f}"
    )
    print(
        f"F<1 Exc z/z_pois: "
        f"{[round(r['z_max']/r['z_pois'],3) for r in sorted(fano_exc, key=lambda z:-z['Nbar_pois'])]}"
    )


def disc_audit() -> None:
    cells = [
        (24, 8, 73, "liq"),
        (24, 12, 73, "liq"),
        (32, 8, 193, "liq"),
        (32, 8, 257, "liq"),
        (32, 8, 97, "STAR"),
        (24, 7, 73, "SOFT"),
        (24, 12, 193, "FALSE"),
        (32, 8, 353, "FALSE"),
        (30, 8, 271, "FALSE"),
        (32, 10, 449, "softE"),
        (30, 10, 421, "softE"),
        (28, 14, 673, "softE"),
    ]
    print("\n=== D2 discrepancy (axis worst coset) ===")
    print(
        f"{'cell':16} {'tag':6} {'D*':>6} {'near½':>6} {'ET':>6} {'P':>6} "
        f"{'L':>6} {'Keff':>6} {'CohK':>6}"
    )
    rows = []
    for n, m, p, tag in cells:
        if (p - 1) % n or n % 2:
            continue
        d = axis_disc_Ke(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16),
            f"{tag:6}",
            f"{d['D']:6.3f}",
            f"{d['near']:6.3f}",
            f"{d['ET']:6.3f}",
            f"{d['P']:6.2f}",
            f"{d['L']:6.3f}",
            f"{d['Keff']:6.3f}",
            f"{d['CohK']:6.3f}",
        )
        rows.append((tag, d))
    # correlations among this set
    Ls = np.array([d["L"] for _, d in rows])
    for name in ("D", "near", "ET", "P", "Keff"):
        xs = np.array([d[name] for _, d in rows])
        if xs.std() > 1e-12 and Ls.std() > 1e-12:
            corr = float(np.corrcoef(xs, Ls)[0, 1])
        else:
            corr = float("nan")
        print(f"  corr({name}, L) = {corr:.3f}")


def main() -> None:
    spike_audit(ops_max=2e8)
    disc_audit()


if __name__ == "__main__":
    main()
