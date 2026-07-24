#!/usr/bin/env python3
r"""HC₂ dual attack: express Σ(G−μ)⁴ via 4-fold A-sum; M/Q split; majorants.

On F_p², X=G−μ, μ=C/p², A=fft2(G), B=A with B_{00}=0:

    Σ_s X(s)² = p^{-2} Σ|B|² =: p^{-2} S₂
    Σ_s X(s)⁴ = p^{-6} Σ_{ξ1+ξ2+ξ3+ξ4=0} B_{ξ1}…B_{ξ4}
              = p^{-6} Σ_η (B∗B)(η) (B∗B)(−η) =: p^{-6} S₄

Gaussian/Wick benchmark: S₄ ≈ 3 S₂².
Excess E₄ := S₄ − 3 S₂² drives kurtosis.

Band split B=Q+U+M (axis / linear / mixed); expand S₄ into band monomials.
Majorants: |S₄| ≤ (Σ|B|)⁴, ≤ S₂² · #(support), etc.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp


def S2_S4(A: np.ndarray) -> tuple[float, complex, float]:
    p = A.shape[0]
    B = A.copy()
    B[0, 0] = 0
    S2 = float(np.sum(np.abs(B) ** 2))
    F = np.fft.fft2(B)
    conv = np.fft.ifft2(F * F)
    conv_neg = np.empty_like(conv)
    for u in range(p):
        for v in range(p):
            conv_neg[u, v] = conv[(-u) % p, (-v) % p]
    S4 = np.sum(conv * conv_neg)
    return S2, S4, float((S4 - 3 * S2 * S2).real)


def band_masks(p: int) -> dict[str, np.ndarray]:
    Q = np.zeros((p, p), dtype=bool)
    U = np.zeros((p, p), dtype=bool)
    M = np.zeros((p, p), dtype=bool)
    Q[0, 1:] = True
    U[1:, 0] = True
    M[1:, 1:] = True
    return dict(Q=Q, U=U, M=M)


def S4_of(B: np.ndarray) -> complex:
    p = B.shape[0]
    F = np.fft.fft2(B)
    conv = np.fft.ifft2(F * F)
    conv_neg = np.empty_like(conv)
    for u in range(p):
        for v in range(p):
            conv_neg[u, v] = conv[(-u) % p, (-v) % p]
    return np.sum(conv * conv_neg)


def cell_dual_k4(p: int, n: int, m: int) -> dict:
    G = fibre_dp(p, n, m)
    C = float(G.sum())
    mu = C / (p * p)
    A = np.fft.fft2(G)
    S2, S4, E4 = S2_S4(A)

    # full-grid moments
    X = G - mu
    m2_full = float(np.mean(X**2))
    m4_full = float(np.mean(X**4))
    # nonzero-site (certificate convention)
    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    xc = x - lam
    m2 = float(np.mean(xc**2))
    m4 = float(np.mean(xc**4))
    F = m2 / lam
    k4 = m4 - 3 * m2 * m2
    k4_ratio = k4 / (m2 * m2) if m2 > 0 else float("nan")

    # band contributions to S4: for each nonempty subset of {Q,U,M} as multiset
    # Compute S4(B_band) for pure bands and cross by polarization
    masks = band_masks(p)
    B = A.copy()
    B[0, 0] = 0
    parts = {name: np.where(mask, B, 0) for name, mask in masks.items()}
    pure = {name: S4_of(Bi) for name, Bi in parts.items()}
    # pairwise: S4(Bi+Bj) - S4(Bi) - S4(Bj) contains cross; for full split use
    # S4(Q+U+M) = sum pure + cross terms
    S4_QU = S4_of(parts["Q"] + parts["U"])
    S4_QM = S4_of(parts["Q"] + parts["M"])
    S4_UM = S4_of(parts["U"] + parts["M"])
    S4_all = S4_of(B)
    # Inclusion cross masses (real parts)
    # Not a full 15-term expansion; report pure |S4| and residual
    pure_sum = pure["Q"] + pure["U"] + pure["M"]
    residual = S4_all - pure_sum

    # Majorants for |S4|
    absB = np.abs(B)
    maj_l1 = float(absB.sum()) ** 4
    maj_l2 = S2**2  # |S4| ≤ ? not always; Wick uses 3 S2²
    # |S4| ≤ S2 * max|B|² * (#nonzero) rough
    maxB = float(absB.max())
    maj_max = S2 * (maxB**2) * (p * p - 1)  # crude

    # Implied full-grid κ4 ratio from dual
    # mean X² = S2/p^4, mean X^4 = Re(S4)/p^8
    # κ4_full = m4 - 3 m2² = Re(S4)/p^8 - 3 (S2/p^4)^2 = E4 / p^8
    k4_full_ratio = (E4 / (p**8)) / (m2_full**2) if m2_full > 0 else float("nan")

    Nz = p * p - 1
    Nbar = float(x.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))

    return dict(
        n=n, m=m, p=p, F=F, lam=lam,
        k4_ratio=k4_ratio,  # κ4/σ⁴ nonzero convention
        k4_full_ratio=k4_full_ratio,
        Nbar_pois=Nbar / pois,
        S2=S2, E4=E4, S4_re=float(S4.real),
        E4_over_S2sq=E4 / (S2 * S2) if S2 else float("nan"),
        pure_Q=float(pure["Q"].real),
        pure_U=float(pure["U"].real),
        pure_M=float(pure["M"].real),
        residual=float(residual.real),
        frac_M_S2=float(np.sum(np.abs(parts["M"])**2)) / S2 if S2 else 0,
        maj_l1=maj_l1, maj_max=maj_max,
        # HC₂ target: k4_ratio ≤ 3
        hc2_ok=k4_ratio <= 3.0,
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"), (32, 8, 193, "liq"), (32, 8, 257, "liq"),
        (32, 8, 97, "STAR"), (24, 7, 73, "SOFT"),
        (24, 12, 193, "FALSE"), (32, 8, 353, "FALSE"),
        (32, 10, 449, "nearF"), (28, 14, 673, "nearF"),
    ]
    print("=== dual E₄=(S₄−3S₂²) and band pure S₄ ===")
    print(
        f"{'cell':16} {'tag':6} {'κ4/σ4':>7} {'E4/S2²':>8} {'fM':>5} "
        f"{'pureM/S2²':>10} {'resid/S2²':>10}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_dual_k4(p, n, m)
        s2sq = r["S2"] ** 2
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:6}",
            f"{r['k4_ratio']:7.2f}",
            f"{r['E4_over_S2sq']:8.3f}",
            f"{r['frac_M_S2']:5.2f}",
            f"{r['pure_M']/s2sq:10.3f}",
            f"{r['residual']/s2sq:10.3f}",
        )

    print("\n=== F<0.9 census: is E₄/S₂² ≈ κ₄/σ⁴? does pure-M dominate SOFT? ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        F = float(np.delete(G.ravel(), 0).var()) / lam
        if F >= 0.9:
            continue
        r = cell_dual_k4(p, n, m)
        rows.append(r)

    print(f"cells: {len(rows)}")
    # correlation E4/S2² vs k4_ratio
    a = np.array([r["E4_over_S2sq"] for r in rows])
    b = np.array([r["k4_ratio"] for r in rows])
    print(f"corr(E4/S2², κ4/σ⁴)={np.corrcoef(a,b)[0,1]:.4f}")
    print(f"median |E4/S2² − κ4/σ⁴|={np.median(np.abs(a-b)):.4f}")

    soft = [r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73)][0]
    others = [r for r in rows if (r["n"], r["m"], r["p"]) != (24, 7, 73)]
    print(
        f"SOFT E4/S2²={soft['E4_over_S2sq']:.3f} pureM/S2²={soft['pure_M']/soft['S2']**2:.3f} "
        f"resid/S2²={soft['residual']/soft['S2']**2:.3f} fM={soft['frac_M_S2']:.3f}"
    )
    print(
        f"F<0.9\\SOFT: max κ4/σ⁴={max(r['k4_ratio'] for r in others):.3f} "
        f"max E4/S2²={max(r['E4_over_S2sq'] for r in others):.3f} "
        f"max |pureM|/S2²={max(abs(r['pure_M'])/r['S2']**2 for r in others):.3f}"
    )

    # Majorant test: does |E4| ≤ c S2² with c=3 prove HC₂ except SOFT?
    for c in (1, 2, 3, 4, 5):
        viol = [
            r for r in rows
            if abs(r["E4_over_S2sq"]) > c and (r["n"], r["m"], r["p"]) != (24, 7, 73)
        ]
        print(f"  |E4|/S2² > {c} off SOFT: {len(viol)}")

    # Propose: |pure_M|/S2² ≤ 3 ∧ F<0.9 ⇒ HC₂?
    for thr in (1.0, 2.0, 3.0, 4.0, 5.0):
        under = [r for r in rows if abs(r["pure_M"]) / r["S2"] ** 2 <= thr]
        viol = [r for r in under if r["k4_ratio"] > 3]
        print(
            f"  |pureM|/S2²≤{thr}: {len(under)}; among them κ4/σ⁴>3: "
            f"{[(r['n'],r['m'],r['p'], round(r['k4_ratio'],2)) for r in viol]}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
