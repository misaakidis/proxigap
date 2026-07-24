#!/usr/bin/env python3
r"""π₂-unlock: ζ=p₂/p₁² angle + vectorized E₄^{(2)} census.

Newton r=2 is exact for the truncated power sums:
  e_m^{(2)} = [t^m] exp(p₁ t − p₂ t²/2)
            = Σ_{k=0}^{⌊m/2⌋} (−p₂/2)^k / k! · p₁^{m−2k} / (m−2k)!

Liquids: E₄^{(2)} ≲ 3 (π₂ unlocks). Soft: E₄^{(2)} ≰ 3.
Observable ζ = p₂/p₁² on M; unlock ⇔ mass-weighted phase of e^{(2)}/e^{(1)}
kills Wick of |B|e^{iθ̂₁}.
"""
from __future__ import annotations

import math
import sys
from math import factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp, mu_n
from c1_hc2_dual import S4_of
from c1_newton_phase_quad import circ_corr


def power_sums_12(p: int, H: np.ndarray, H2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    def pk(k: int) -> np.ndarray:
        Wu = np.exp(2j * np.pi * np.outer((k * np.arange(p)) % p, H) / p)
        Wv = np.exp(2j * np.pi * np.outer((k * np.arange(p)) % p, H2) / p)
        return Wu @ Wv.T

    return pk(1), pk(2)


def e_m_r2(p1: np.ndarray, p2: np.ndarray, m: int) -> np.ndarray:
    """Vectorized [t^m] exp(p1 t - p2 t^2/2)."""
    out = np.zeros_like(p1, dtype=np.complex128)
    for k in range(m // 2 + 1):
        out += ((-p2 / 2) ** k) / factorial(k) * (p1 ** (m - 2 * k)) / factorial(m - 2 * k)
    return out


def cell_pi2(p: int, n: int, m: int) -> dict:
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, :] = 0
    B[:, 0] = 0
    H = mu_n(p, n).astype(np.int64)
    H2 = (H * H) % p
    p1, p2 = power_sums_12(p, H, H2)

    mask = np.abs(B) > 1e-12
    absB = np.abs(B)
    S2 = float(np.sum(absB**2))
    w = absB[mask]
    wn = w / w.sum()

    e1 = (p1**m) / factorial(m)
    e2 = e_m_r2(p1, p2, m)

    def E4_of_phase(Eapprox: np.ndarray) -> float:
        Bh = np.zeros_like(B)
        Bh[mask] = absB[mask] * np.exp(1j * np.angle(Eapprox[mask]))
        S4 = S4_of(Bh)
        return float((S4 - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0

    E4M = float((S4_of(B) - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0
    E41 = E4_of_phase(e1)
    E42 = E4_of_phase(e2)

    # ζ = p2/p1² on M mass
    p1m = p1[mask]
    p2m = p2[mask]
    zeta = p2m / (p1m**2 + 1e-30)
    # avoid tiny p1
    good = np.abs(p1m) > 0.05 * math.sqrt(p)
    if good.sum() < 10:
        good = np.ones(mask.sum(), dtype=bool)
    wg = wn[good]
    wg = wg / wg.sum()
    zg = zeta[good]
    mean_zeta = complex(np.sum(wg * zg))
    # circular mean of arg ζ
    circ_zeta = float(np.abs(np.sum(wg * np.exp(1j * np.angle(zg)))))
    mean_re_zeta = float(np.sum(wg * zg.real))
    mean_im_zeta = float(np.sum(wg * zg.imag))
    mean_abs_zeta = float(np.sum(wg * np.abs(zg)))

    # phase shift Δ = arg(e2) - arg(e1) mass-weighted
    dphi = np.angle(e2[mask]) - np.angle(e1[mask])
    circ_dphi = float(np.abs(np.sum(wn * np.exp(1j * dphi))))  # 1 = no unlock shift
    mean_abs_dphi = float(np.sum(wn * np.abs(np.arctan2(np.sin(dphi), np.cos(dphi)))))

    circ1 = circ_corr(np.angle(B[mask]), np.angle(e1[mask]), w)
    circ2 = circ_corr(np.angle(B[mask]), np.angle(e2[mask]), w)

    close1 = abs(E4M - E41) / max(abs(E4M), abs(E41), 1e-9)
    close2 = abs(E4M - E42) / max(abs(E4M), abs(E42), 1e-9)
    unlock = (E41 > 3) and (E42 <= 3)  # π₁ bad, π₂ cures
    soft_like = (E42 > 3) and (E4M > 3)  # r=2 still hot + actual hot

    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    m2 = float(np.mean((x - lam) ** 2))
    m4 = float(np.mean((x - lam) ** 4))
    F = m2 / lam
    k4 = (m4 - 3 * m2 * m2) / (m2 * m2) if m2 else float("nan")
    Nz = p * p - 1
    pois = lam + math.sqrt(2 * lam * math.log(Nz))

    return dict(
        n=n, m=m, p=p, F=F, k4_ratio=k4, Nbar_pois=float(x.max()) / pois,
        E4M=E4M, E41=E41, E42=E42,
        circ1=circ1, circ2=circ2,
        close1=close1, close2=close2,
        unlock=unlock, soft_like=soft_like,
        mean_re_zeta=mean_re_zeta, mean_im_zeta=mean_im_zeta,
        mean_abs_zeta=mean_abs_zeta, circ_zeta=circ_zeta,
        mean_zeta_abs=abs(mean_zeta),
        circ_dphi=circ_dphi, mean_abs_dphi=mean_abs_dphi,
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"),
        (24, 7, 73, "SOFT"),
        (32, 8, 97, "STAR"),
        (32, 8, 193, "liq2"),
        (22, 11, 89, "hiC"),
        (22, 10, 89, "near"),
        (16, 8, 17, "tiny"),
        (18, 6, 19, "hiκ"),
    ]
    print("=== π₂-unlock spot ===")
    print(
        f"{'cell':16} {'tag':5} {'E4M':>6} {'E41':>6} {'E42':>6} "
        f"{'|Δφ|':>5} {'Reζ':>6} {'unlk':>4} {'soft':>4}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_pi2(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:5}",
            f"{r['E4M']:6.2f}", f"{r['E41']:6.2f}", f"{r['E42']:6.2f}",
            f"{r['mean_abs_dphi']:5.2f}", f"{r['mean_re_zeta']:6.3f}",
            f"{str(r['unlock']):>4}", f"{str(r['soft_like']):>4}",
        )

    print("\n=== mid F∈[0.15,0.9): E₄^{(2)} census ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        F = float(np.delete(G.ravel(), 0).var()) / lam
        if not (0.15 <= F < 0.9):
            continue
        rows.append(cell_pi2(p, n, m))

    print(f"mid cells: {len(rows)}")
    soft_like = [r for r in rows if r["soft_like"]]
    unlocked = [r for r in rows if r["unlock"]]
    e42_hot = [r for r in rows if r["E42"] > 3]
    e41_hot = [r for r in rows if r["E41"] > 3]
    print(f"  E41>3: {len(e41_hot)}; E42>3: {len(e42_hot)}; unlock: {len(unlocked)}; soft_like: {len(soft_like)}")
    for r in soft_like:
        print(
            f"  soft_like ({r['n']},{r['m']},{r['p']}) E4M={r['E4M']:.2f} "
            f"E41={r['E41']:.2f} E42={r['E42']:.2f} |Δφ|={r['mean_abs_dphi']:.2f} "
            f"Reζ={r['mean_re_zeta']:.3f}"
        )
    print("  E42>3 cells:")
    for r in sorted(e42_hot, key=lambda z: -z["E42"]):
        print(
            f"    ({r['n']},{r['m']},{r['p']}) E42={r['E42']:.2f} E4M={r['E4M']:.2f} "
            f"E41={r['E41']:.2f} κ4={r['k4_ratio']:.2f} N/p={r['Nbar_pois']:.3f}"
        )

    # among E41>3, how many unlock?
    print(f"\n  among E41>3: unlock={sum(1 for r in e41_hot if r['unlock'])} "
          f"still E42>3={sum(1 for r in e41_hot if r['E42']>3)}")

    a = np.array([r["E4M"] for r in rows])
    for key in ("E42", "E41", "mean_abs_dphi", "mean_re_zeta", "mean_abs_zeta",
                "circ_dphi", "circ2"):
        b = np.array([r[key] for r in rows])
        c = float(np.corrcoef(a, b)[0, 1]) if b.std() >= 1e-12 else float("nan")
        print(f"  corr(E4M, {key}) = {c:.3f}")

    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73))
    liq = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 8, 73))
    print(
        f"\nSOFT/liq: E42 {soft['E42']:.2f}/{liq['E42']:.2f} "
        f"|Δφ| {soft['mean_abs_dphi']:.3f}/{liq['mean_abs_dphi']:.3f} "
        f"Reζ {soft['mean_re_zeta']:.3f}/{liq['mean_re_zeta']:.3f} "
        f"circΔ {soft['circ_dphi']:.3f}/{liq['circ_dphi']:.3f}"
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
