#!/usr/bin/env python3
r"""Structured Newton/ψ phase Err on M-quadruples.

B_ξ = [t^m]∏(1+t ψ(ξ·(a,a²))). Predict phase from the Gauss-sum walk:
  π₁(ξ) = Σ_a ψ(ξ·(a,a²)),  θ̂_ξ := m · arg(π₁(ξ))
(leading monomial intuition when |π₁| dominates). Compare:

  (1) corr / circular corr of arg(B_ξ) with θ̂ on M
  (2) weighted 4-linear form using e^{iθ̂} vs actual B / |B|
  (3) residual phase δ_ξ = arg(B)−θ̂; S₄(e^{iδ}) on M

If Soft is a structured π₁-alignment, (1)–(2) spike; if Soft is residual-δ
alignment, (3) spikes while (1) stays liquid-like.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import fibre_dp, mu_n
from c1_hc2_dual import S4_of


def circ_corr(a: np.ndarray, b: np.ndarray, w: np.ndarray) -> float:
    """Weighted circular correlation of angles a,b."""
    w = w / w.sum()
    z = np.exp(1j * (a - b))
    return float(np.abs(np.sum(w * z)))


def cell_newton_phase(p: int, n: int, m: int) -> dict:
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, :] = 0
    B[:, 0] = 0  # M only
    H = [int(x) for x in mu_n(p, n)]
    H2 = [(a * a) % p for a in H]

    # π₁(u,v) and B on M
    pi1 = np.zeros((p, p), dtype=np.complex128)
    for u in range(1, p):
        for v in range(1, p):
            s = 0j
            for a, a2 in zip(H, H2):
                s += np.exp(2j * np.pi * ((u * a + v * a2) % p) / p)
            pi1[u, v] = s

    mask = np.abs(B) > 1e-12
    absB = np.abs(B)
    argB = np.angle(B)
    argHat = np.angle(pi1) * m
    # wrap
    w = absB[mask]
    cc = circ_corr(argB[mask], argHat[mask], w)

    # unit actual vs unit predicted
    U = np.zeros_like(B)
    Uh = np.zeros_like(B)
    Bh = np.zeros_like(B)  # mass × π₁-predicted phase
    U[mask] = B[mask] / absB[mask]
    Uh[mask] = np.exp(1j * argHat[mask])
    Bh[mask] = absB[mask] * np.exp(1j * argHat[mask])
    S2 = float(np.sum(absB**2))
    S4U = S4_of(U)
    S4h = S4_of(Uh)
    S4Bh = S4_of(Bh)
    S4B = S4_of(B)
    E4M = float((S4B - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0
    E4hat = float((S4Bh - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0

    # residual phases
    delta = np.zeros_like(B)
    delta[mask] = np.exp(1j * (argB[mask] - argHat[mask]))
    S4d = S4_of(delta * absB)  # mass × residual phase
    S4d_u = S4_of(delta)

    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    m2 = float(np.mean((x - lam) ** 2))
    m4 = float(np.mean((x - lam) ** 4))
    k4 = (m4 - 3 * m2 * m2) / (m2 * m2) if m2 else float("nan")

    return dict(
        n=n, m=m, p=p, F=m2 / lam, k4_ratio=k4, E4M=E4M,
        circ_corr=cc,
        unitWick=float(S4U.real) / (mask.sum() ** 2),
        hatWick=float(S4h.real) / (mask.sum() ** 2),
        E4hat=E4hat,  # E₄ of |B|·e^{i m arg π₁}
        residMass_E4=float((S4d - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0,
        residUnit=float(S4d_u.real) / (mask.sum() ** 2),
        mean_abs_pi1=float(np.mean(np.abs(pi1[mask]))),
        frac_expl=E4hat / E4M if abs(E4M) > 1e-6 else float("nan"),
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"),
        (24, 7, 73, "SOFT"),
        (32, 8, 97, "STAR"),
        (32, 8, 193, "liq2"),
        (22, 11, 89, "hiC"),
        (16, 8, 17, "tiny"),
    ]
    print("=== Newton π₁-phase predictor on M ===")
    print(
        f"{'cell':16} {'tag':5} {'κ4':>5} {'E4M':>6} {'E4π':>6} {'circ':>5} "
        f"{'fracπ':>6} {'resE4':>7}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_newton_phase(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:5}",
            f"{r['k4_ratio']:5.2f}", f"{r['E4M']:6.2f}", f"{r['E4hat']:6.2f}",
            f"{r['circ_corr']:5.3f}", f"{r['frac_expl']:6.2f}",
            f"{r['residMass_E4']:7.2f}",
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
