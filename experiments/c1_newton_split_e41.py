#!/usr/bin/env python3
r"""Newton split of E₄¹: w = w¹ + δw with w¹=|π₁|^m/m!, θ=m arg π₁.

Bh = w e^{iθ}. Expand S₄(Bh) by polarization in (w¹, δw):
  S₄(w¹+δw) = S₄(w¹) + 4⟨w¹,w¹,w¹,δw⟩ + 6⟨w¹,w¹,δw,δw⟩
            + 4⟨w¹,δw,δw,δw⟩ + S₄(δw)
(all with common phase e^{iθ} on each slot).

Empiric claim (c1_e41_bound): Soft excess lives in cross/δw terms;
pure w¹ is Wick-safe (flat trial).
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
from c1_pi2_unlock import power_sums_12


def phased(w: np.ndarray, theta: np.ndarray) -> np.ndarray:
    return w * np.exp(1j * theta)


def E4_phased(w: np.ndarray, theta: np.ndarray) -> tuple[float, float, complex]:
    """Return (E4, S2, S4) for field w e^{iθ} (w real array, may be negative)."""
    F = phased(w, theta)
    S2 = float(np.sum(np.abs(F) ** 2))
    S4 = S4_of(F)
    E4 = float((S4 - 3 * S2 * S2).real) / (S2 * S2) if S2 > 1e-18 else 0.0
    return E4, S2, S4


def multilin_S4(a: np.ndarray, b: np.ndarray, c: np.ndarray, d: np.ndarray) -> complex:
    """Σ_{sum ξ=0} A_ξ B_ξ C_ξ D — via generating polarization.

    S4(x1+x2+x3+x4) expands; use:
    24⟨A,B,C,D⟩ = S4(A+B+C+D) - Σ S4(three) + Σ S4(two) - Σ S4(one)
    for distinct fields. For speed when many are equal, use fewer evals.
    """
    # General 4-linear via FFT convolution chain:
    # Σ_{x+y+z+w=0} a_x b_y c_z d_w = Σ_η (a∗b)(η) (c∗d)(-η)
    # but here a,b,c,d are all functions of the SAME ξ in the monomial
    # A_ξ B_ξ C_ξ D_ξ with sum of frequencies = 0 — that's S4 of pointwise products? NO.
    #
    # S₄(F) = Σ_{ξ1+ξ2+ξ3+ξ4=0} F_ξ1 F_ξ2 F_ξ3 F_ξ4
    # The polarized form ⟨A,B,C,D⟩ = Σ A_ξ1 B_ξ2 C_ξ3 D_ξ4 over sum=0.
    Fa, Fb, Fc, Fd = a, b, c, d
    # conv ab = a∗b, cd = c∗d, then Σ_η ab(η) cd(-η)
    p = a.shape[0]

    def fft_conv(X, Y):
        return np.fft.ifft2(np.fft.fft2(X) * np.fft.fft2(Y))

    ab = fft_conv(Fa, Fb)
    cd = fft_conv(Fc, Fd)
    idx = (-np.arange(p)) % p
    cd_neg = cd[np.ix_(idx, idx)]
    return np.sum(ab * cd_neg)


def cell_split(p: int, n: int, m: int) -> dict:
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, :] = 0
    B[:, 0] = 0
    H = mu_n(p, n).astype(np.int64)
    H2 = (H * H) % p
    p1, _ = power_sums_12(p, H, H2)

    mask = (np.abs(B) > 1e-12) & (np.abs(p1) > 1e-18)
    w = np.zeros((p, p), dtype=np.float64)
    w1 = np.zeros((p, p), dtype=np.float64)
    theta = np.zeros((p, p), dtype=np.float64)
    w[mask] = np.abs(B[mask])
    w1[mask] = np.abs(p1[mask]) ** m / factorial(m)
    theta[mask] = m * np.angle(p1[mask])
    dw = w - w1  # δw, may be negative

    # clip: only M
    w[~mask] = 0
    w1[~mask] = 0
    dw[~mask] = 0
    theta[~mask] = 0

    E4_full, S2, S4 = E4_phased(w, theta)
    E4_1, S2_1, S4_1 = E4_phased(w1, theta)
    E4_d, S2_d, S4_d = E4_phased(dw, theta)

    # polarized cross terms with common phase field factors
    W1 = phased(w1, theta)
    Dd = phased(dw, theta)
    # ⟨W1,W1,W1,D⟩ etc.
    c111d = multilin_S4(W1, W1, W1, Dd)
    c11dd = multilin_S4(W1, W1, Dd, Dd)
    c1ddd = multilin_S4(W1, Dd, Dd, Dd)

    # Reconstruction: S4(W1+D) = S4(W1)+4 c111d+6 c11dd+4 c1ddd+S4(D)
    S4_rec = S4_1 + 4 * c111d + 6 * c11dd + 4 * c1ddd + S4_d
    recon_err = abs(S4_rec - S4) / max(abs(S4), 1.0)

    # Contribution of each piece to (S4 - 3 S2²)/S2²
    # Note S2 = Σ(w1+dw)² = Σ w1² + Σ dw² + 2 Σ w1 dw  (pointwise, same θ cancels in |·|²)
    # For diagnostics, report Re(piece)/S2² and E4 of pure parts.
    def nrm(z: complex) -> float:
        return float(z.real) / (S2 * S2) if S2 > 1e-18 else 0.0

    # Soft excess proxy: E4_full - E4_1, and cross mass
    cross_sum = nrm(4 * c111d + 6 * c11dd + 4 * c1ddd)
    pure1 = nrm(S4_1)
    pured = nrm(S4_d)
    # Wick uses 3 S2² of FULL S2 — compare pieces to that scale
    wick = 3.0
    E41_excess = E4_full  # already (S4-3S2²)/S2²

    # relative L1 mass of |δw| vs w
    abs_dw = float(np.sum(np.abs(dw)))
    abs_w = float(np.sum(w))
    abs_w1 = float(np.sum(w1))
    # where w1 overshoots (δw<0) vs undershoots
    frac_over = float(np.sum(np.clip(-dw, 0, None))) / abs_w if abs_w else 0.0
    frac_under = float(np.sum(np.clip(dw, 0, None))) / abs_w if abs_w else 0.0

    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    m2v = float(np.mean((x - lam) ** 2))
    m4 = float(np.mean((x - lam) ** 4))
    F = m2v / lam
    k4 = (m4 - 3 * m2v * m2v) / (m2v * m2v) if m2v else float("nan")

    return dict(
        n=n, m=m, p=p, F=F, k4_ratio=k4,
        E41=E4_full, E4_w1=E4_1, E4_dw=E4_d,
        pure1=pure1, pured=pured, cross=cross_sum,
        recon_err=recon_err,
        c111d=nrm(4 * c111d), c11dd=nrm(6 * c11dd), c1ddd=nrm(4 * c1ddd),
        abs_dw_over_w=abs_dw / abs_w if abs_w else 0.0,
        abs_w1_over_w=abs_w1 / abs_w if abs_w else 0.0,
        frac_over=frac_over, frac_under=frac_under,
        S2_ratio_1=S2_1 / S2 if S2 else 0.0,
        S2_ratio_d=S2_d / S2 if S2 else 0.0,
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"),
        (24, 7, 73, "SOFT"),
        (32, 8, 97, "STAR"),
        (22, 11, 89, "hiC"),
        (22, 10, 89, "near"),
        (16, 8, 17, "tiny"),
        (18, 6, 19, "hiκ"),
    ]
    print("=== Newton split E₄¹ = w¹ + δw ===")
    print(
        f"{'cell':16} {'tag':5} {'E41':>6} {'E4(w1)':>7} {'E4(δ)':>6} "
        f"{'cross':>7} {'recon':>6}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_split(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:5}",
            f"{r['E41']:6.2f}", f"{r['E4_w1']:7.2f}", f"{r['E4_dw']:6.2f}",
            f"{r['cross']:7.2f}", f"{r['recon_err']:6.1e}",
        )
        print(
            f"{'':16} pieces/S2²: pure1={r['pure1']:.2f} "
            f"4⟨1³δ⟩={r['c111d']:.2f} 6⟨1²δ²⟩={r['c11dd']:.2f} "
            f"4⟨1δ³⟩={r['c1ddd']:.2f} pureδ={r['pured']:.2f}"
        )
        print(
            f"{'':16} |δw|/|w|={r['abs_dw_over_w']:.2f} "
            f"|w1|/|w|={r['abs_w1_over_w']:.2f} "
            f"over={r['frac_over']:.2f} under={r['frac_under']:.2f}"
        )

    print("\n=== mid-band: which piece tracks Soft / E41? ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        F = float(np.delete(G.ravel(), 0).var()) / lam
        if not (0.15 <= F < 0.9):
            continue
        rows.append(cell_split(p, n, m))

    print(f"mid: {len(rows)}; max recon_err={max(r['recon_err'] for r in rows):.2e}")
    hot = [r for r in rows if r["E41"] > 3]
    print(f"E41>3: {[(r['n'],r['m'],r['p'], round(r['E41'],2)) for r in hot]}")

    a = np.array([r["E41"] for r in rows])
    for key in ("E4_w1", "E4_dw", "cross", "c111d", "c11dd", "c1ddd",
                "pure1", "pured", "abs_dw_over_w", "frac_under"):
        b = np.array([r[key] for r in rows])
        c = float(np.corrcoef(a, b)[0, 1]) if b.std() >= 1e-12 else float("nan")
        print(f"  corr(E41, {key}) = {c:.3f}")

    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73))
    liq = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 8, 73))
    print("\nSOFT vs liq piece Δ:")
    for key in ("E41", "E4_w1", "E4_dw", "cross", "c111d", "c11dd", "c1ddd", "pured"):
        print(f"  {key}: Soft={soft[key]:.3f} liq={liq[key]:.3f} Δ={soft[key]-liq[key]:+.3f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
