#!/usr/bin/env python3
r"""Wick/Gowers attack on M 4-linear form.

S₄(B) = Σ_{ξ1+ξ2+ξ3+ξ4=0} B_ξ1…B_ξ4
      = Σ_{x,y,z} B(x) B(y) B(z) B(−x−y−z).

Gowers U²: ‖f‖_{U²}^4 = E_{a,b,c} f(a)f̄(a+b)f̄(a+c)f(a+b+c)
(for real/complex on F_p²). Related to additive energy of |f| and to
bilinear structure of S₄.

Combinatorics: B(u,v) = Σ_{|S|=m} ψ(u Σa + v Σa²) = Σ_{|S|=m} χ_ξ(φ(S)).
So S₄ counts 4-tuples (S₁..S₄) of m-subsets weighted by 1_{φ(S1)+…+φ(S4)=0}
(with M-projection on the Fourier side = remove axis).

Tests:
  - ‖B_M‖_{U²} vs E₄ᴹ
  - additive energy of μ=|B_M|²
  - compare liquids / SOFT / ★
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp, mu_n
from c1_hc2_dual import S2_S4, S4_of


def gowers_u2(f: np.ndarray) -> float:
    """‖f‖_{U²}^4 on F_p² via FFT (standard formula for finite abelian groups).

    ‖f‖_{U²}^4 = p^{-6} Σ_h |Σ_x f(x) conj(f(x+h))|² * p² wait:
    For F_q^n, ‖f‖_{U²}^4 = q^{-3n} Σ_{a,b,c} ...
    Equiv: ‖f‖_{U²}^4 = q^{-2n} Σ_ξ |ˆf(ξ)|⁴   for the U² norm when f is
    on the group and ˆ is normalized Fourier — actually for boolean analysis
    different conventions.

    Practical: compute C(h) = Σ_x f(x) conj(f(x+h)), then
    ‖f‖_{U²}^4 = p^{-2} Σ_h |C(h)|² / p²? 
    Standard: ‖f‖_{U²}^4 = E_{x,a,b} f(x)conj(f(x+a))conj(f(x+b))f(x+a+b)
             = p^{-6} Σ_{x,a,b} ... for |G|=p² so factor p^{-6}.

    Via FFT: C = ifft(|fft(f)|² style correlation:
    C = ifft(fft(f) * conj(fft(f))) but that's autocorrelation of f as array.
    """
    p = f.shape[0]
    # autocorrelation C(h) = Σ_x f(x) conj(f(x-h))  (or x+h)
    F = np.fft.fft2(f)
    # Σ_x f(x) conj(f(x-h)) = ifft(|F|²) * something
    # numpy: ifft(F * conj(F)) gives circular correlation scaled
    C = np.fft.ifft2(F * np.conj(F))
    # ‖f‖_{U²}^4 = p^{-4} Σ_h |C(h)|² / p² ? 
    # E_{x,a,b} = p^{-6} Σ_{x,a,b} f(x)conj(f(x+a))conj(f(x+b))f(x+a+b)
    # = p^{-6} Σ_{a,b} C(a) conj? Let me use:
    # Σ_{a,b} |C(a)|² is wrong.
    # Known identity: Σ_{x,a,b} f(x)conj(f(x+a))conj(f(x+b))f(x+a+b) = Σ_ξ |ˆf(ξ)|⁴
    # with unnormalized ˆf = fft. For numpy fft: Σ |fft(f)|⁴ / ? 
    # Parseval: Σ |f|² = p^{-2} Σ |F|² for ifft pair... 
    # Direct: Σ_{x,a,b} ... = Σ_ξ |F(ξ)|⁴ / p²  ? verify on small random
    return float(np.sum(np.abs(F) ** 4))  # unnormalized; compare ratios


def additive_energy(mu: np.ndarray) -> float:
    """Σ_{a+b=c+d} μ(a)μ(b)μ(c)μ(d) = Σ_η |(μ∗μ)(η)|²."""
    F = np.fft.fft2(mu)
    conv = np.fft.ifft2(F * F)
    return float(np.sum(np.abs(conv) ** 2))


def cell_gowers(p: int, n: int, m: int) -> dict:
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, 0] = 0
    BM = B.copy()
    BM[0, :] = 0
    BM[:, 0] = 0

    S2, S4, E4 = S2_S4(A)
    S2M = float(np.sum(np.abs(BM) ** 2))
    S4M = S4_of(BM)
    E4M = float((S4M - 3 * S2M * S2M).real)

    # Unnormalized U² mass U4 := Σ |fft(BM)|⁴ — but BM is already Fourier of G!
    # BM lives on frequency space. Treat BM as a function on the dual group.
    # Then Σ_ξ |BM(ξ)|⁴ is exactly the dual L4 mass.
    L4M = float(np.sum(np.abs(BM) ** 4))
    # Gowers when viewing BM as spatial function on dual:
    U2mass = gowers_u2(BM)  # = Σ |fft(BM)|⁴

    mu = np.abs(BM) ** 2
    E_add = additive_energy(mu)
    # Normalized additive energy ∈ [1, #supp]: E_add / S2M² 
    # For probability measures often E_add / ‖μ‖1^4
    # Here: AE := E_add / S2M²  (since S4 Wick uses S2²); 
    # Actually E_add = Σ |(μ*μ)|², and if μ were flat on K points each S2M/K,
    # etc. Use AE_norm = p² * E_add / S2M^4  (~1 if diffuse)

    # Phase-sensitive vs phase-free
    S4abs = S4_of(np.abs(BM).astype(np.complex128))
    phCancel = abs(S4M) / abs(S4abs) if abs(S4abs) > 1e-18 else 0.0

    # Combinatorial proxy: fourth moment of G via counting — already have m4
    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    F = float(x.var()) / lam
    m2 = float(np.mean((x - lam) ** 2))
    m4 = float(np.mean((x - lam) ** 4))
    k4_ratio = (m4 - 3 * m2 * m2) / (m2 * m2)

    Nz = p * p - 1
    Nbar = float(x.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))

    # Key normalized ratios for M
    # Σ|B|⁴ / S₂² : dual L4 coherence (R4² related)
    R4M = (L4M**0.25) / (S2M**0.5) if S2M > 0 else 0.0
    L4_over_S2sq = L4M / (S2M * S2M) if S2M else 0.0

    # How much of S4M is explained by diagonal Wick-type Σ|B|⁴ terms?
    # For independent random phases, S4 ≈ 3 S2², and Σ|B|⁴ is the "diagonal"
    # contribution scale. Ratio L4/S2² small ⇒ many equal |B|; large ⇒ sparse.
    return dict(
        n=n, m=m, p=p, F=F, Nbar_pois=Nbar / pois, k4_ratio=k4_ratio,
        E4=E4 / (S2 * S2) if S2 else 0,
        E4M=E4M / (S2M * S2M) if S2M else 0,
        L4_over_S2sq=L4_over_S2sq,
        R4M=R4M,
        phCancel=phCancel,
        AE_norm=E_add / (S2M**2) * (p * p) / (S2M**2) if S2M else 0,  # messy
        AE=E_add / (S2M**2) if S2M else 0,  # Σ|μ*μ|² / S2M²
        U2_over=U2mass / (S2M * S2M) if S2M else 0,
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"), (32, 8, 193, "liq"), (32, 8, 257, "liq"),
        (32, 8, 97, "STAR"), (24, 7, 73, "SOFT"),
        (24, 12, 193, "FALSE"), (32, 8, 353, "FALSE"),
        (32, 10, 449, "nearF"), (22, 11, 89, "hiC"),
    ]
    print("=== Gowers / L4 / additive energy on B_M ===")
    print(
        f"{'cell':16} {'tag':6} {'E4M':>6} {'L4/S2²':>7} {'R4M':>5} "
        f"{'phC':>5} {'AE/S2²':>7} {'κ4':>5}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_gowers(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:6}",
            f"{r['E4M']:6.2f}", f"{r['L4_over_S2sq']:7.4f}", f"{r['R4M']:5.3f}",
            f"{r['phCancel']:5.3f}", f"{r['AE']:7.2f}", f"{r['k4_ratio']:5.2f}",
        )

    print("\n=== F<0.9 census: which dual norm tracks E4M / κ4? ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        Fano = float(np.delete(G.ravel(), 0).var()) / lam
        if Fano >= 0.9:
            continue
        rows.append(cell_gowers(p, n, m))

    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73))
    # correlations among mid-band: exclude tiny F < 0.15 artifacts?
    mid = [r for r in rows if r["F"] >= 0.15]
    print(f"F<0.9 cells: {len(rows)}; mid F≥0.15: {len(mid)}")

    def corr(key):
        a = np.array([r["E4M"] for r in mid])
        b = np.array([r[key] for r in mid])
        if a.std() < 1e-12 or b.std() < 1e-12:
            return float("nan")
        return float(np.corrcoef(a, b)[0, 1])

    for key in ("L4_over_S2sq", "R4M", "phCancel", "AE", "E4", "k4_ratio"):
        print(f"  corr(E4M, {key}) on mid = {corr(key):.3f}")

    print(
        f"SOFT: E4M={soft['E4M']:.3f} L4/S2²={soft['L4_over_S2sq']:.4f} "
        f"phC={soft['phCancel']:.3f} AE={soft['AE']:.2f}"
    )
    # Separating: L4/S2² 
    for thr in (0.01, 0.02, 0.05, 0.1):
        hot = [r for r in mid if r["L4_over_S2sq"] > thr]
        print(
            f"  mid L4/S2²>{thr}: {len(hot)}; SOFT in={any((r['n'],r['m'],r['p'])==(24,7,73) for r in hot)}; "
            f"max={max(r['L4_over_S2sq'] for r in mid):.4f}"
        )

    # Wick deficit identity check: E4M vs (something with L4)
    # Random phase model: Var(S4) related to L4
    print("\nTop E4M in mid F≥0.15:")
    for r in sorted(mid, key=lambda z: -z["E4M"])[:10]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) E4M={r['E4M']:.2f} E4={r['E4']:.2f} "
            f"L4={r['L4_over_S2sq']:.4f} phC={r['phCancel']:.3f} "
            f"κ4={r['k4_ratio']:.2f} N/p={r['Nbar_pois']:.3f}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
