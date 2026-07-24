#!/usr/bin/env python3
r"""PF4 multiplicity-weighted core — the sharpened open target.

After pf4_trace_cancellation.py showed each Sym^{2j} piece cancels to O(√p), the
remaining Lemma-X / PF4c question (symplectic_moment_formulas.md §5g) is:

    Does the MULTIPLICITY-WEIGHTED sum of piece traces cancel in quadrature, or
    do the pieces ALIGN into ~4^k √p (the trivial C=4 wall)?

For the canonical USp(2)/Kloosterman model, SU(2) Clebsch–Gordan gives

    a^{2k} = Σ_{r=0}^k mult(2k,r) · U_{2k-2r}(cos θ),
    mult(n,r) = C(n,r) − C(n,r−1)   (C(n,−1)=0),

so the raw tensor residual

    R_k(p) = Σ_t a_t^{2k} − (p−1) C_k
           = Σ_r mult(2k,r) · V_{2k-2r}(p)   (main-term subtracted via Catalan)

IS exactly the multiplicity-weighted sum. This script measures:

  (1) |R_k|/√p vs √(Σ mult²)  [quadrature] vs Σ|mult| [aligned]
  (2) coherence α = |Σ mult·v| / Σ|mult·v|   (α≪1 ⇒ cancel; α~1 ⇒ align)
  (3) robust δ* via MEDIAN over many primes (not a 5-point log-log fit)
  (4) depth relative to k_dim = ¼ log₂ p and k_* ≈ 0.69 log₂ p

Self-contained (numpy). Cost O(#primes · p²); default primes keep runtime modest.
"""
from __future__ import annotations

import math
import numpy as np


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def catalan(k: int) -> int:
    return math.comb(2 * k, k) // (k + 1)


def mult(n: int, r: int) -> int:
    """Multiplicity of Sym^{n-2r} in V^{⊗n} for SU(2)."""
    if r < 0 or 2 * r > n:
        return 0
    return math.comb(n, r) - (math.comb(n, r - 1) if r >= 1 else 0)


def kloosterman_a(p: int) -> np.ndarray:
    x = np.arange(1, p, dtype=np.int64)
    xinv = np.array([pow(int(v), p - 2, p) for v in x], dtype=np.int64)
    twpi = 2 * math.pi / p
    a = np.empty(p - 1)
    for i, t in enumerate(range(1, p)):
        ph = (x + (t * xinv) % p) % p
        a[i] = np.exp(1j * twpi * ph).sum().real / math.sqrt(p)
    return a


def U_char(theta: np.ndarray, m: int) -> np.ndarray:
    """U_m(cos θ) = sin((m+1)θ)/sin θ; U_m(±1)=(m+1)(±1)^m."""
    if m == 0:
        return np.ones_like(theta)
    num = np.sin((m + 1) * theta)
    den = np.sin(theta)
    small = np.abs(den) < 1e-12
    # at θ∈{0,π}: U_m(1)=m+1, U_m(-1)=(m+1)(-1)^m
    at1 = (m + 1.0) * np.where(np.abs(theta) < 1e-12, 1.0, (-1.0) ** m)
    return np.where(small, at1, num / den)


def piece_residuals(a: np.ndarray, k: int) -> tuple[float, list[tuple[int, int, float]]]:
    """Return R_k and list of (weight_m, mult, V_m) for m = 2k, 2k-2, ..., 0."""
    a_clip = np.clip(a, -2.0, 2.0)
    theta = np.arccos(a_clip / 2.0)
    n = 2 * k
    pieces = []
    weighted = 0.0
    for r in range(k + 1):
        m = n - 2 * r
        mu = mult(n, r)
        V = float(U_char(theta, m).sum())
        # subtract the H^0/H^2 / Sato–Tate main only on the full power via Catalan
        pieces.append((m, mu, V))
        weighted += mu * V
    R = float((a_clip ** n).sum()) - (len(a) ) * catalan(k)
    return R, pieces


def coherence(pieces: list[tuple[int, int, float]], catalan_main: float, n_pts: int) -> float:
    """α = |Σ mult V − main| / Σ |mult|·|V_centered-ish|.

    Use raw |Σ mult V − (p-1)C_k| / Σ |mult·(V − 1_{m=0}·(p-1))| as a
    proxy: the m=0 piece carries the bulk of the main term.
    """
    num = 0.0
    den = 0.0
    for m, mu, V in pieces:
        # center the trivial Sym^0 = 1 character
        Vc = V - (n_pts if m == 0 else 0.0)
        num += mu * Vc
        den += abs(mu * Vc) if abs(mu * Vc) > 0 else 0.0
    # fall back: if den tiny, use |R|/Σ|mult|
    if den < 1e-12:
        return float("nan")
    return abs(num) / den


def k_dim(p: int) -> float:
    return 0.25 * math.log(p) / math.log(2)


def k_star(p: int) -> float:
    return 0.69 * math.log(p) / math.log(2)


if __name__ == "__main__":
    # denser prime set than the 5-point δ* fit; keep p modest for O(p²)
    PRIMES = [p for p in range(100, 1600) if is_prime(p)]
    # subsample ~24 primes spread across the range
    if len(PRIMES) > 24:
        idx = np.linspace(0, len(PRIMES) - 1, 24).astype(int)
        PRIMES = [PRIMES[i] for i in idx]
    KMAX = 8

    print("=" * 78)
    print("PF4 multiplicity-weighted core (Kloosterman / USp(2) model)")
    print("quadrature target ~ √(Σ mult²); aligned ~ Σ mult ~ 4^k; R_k = weighted sum")
    print("=" * 78)
    print(f"primes ({len(PRIMES)}): {PRIMES}")
    print(f"depth refs at p={PRIMES[-1]}: k_dim={k_dim(PRIMES[-1]):.2f}  "
          f"k_*={k_star(PRIMES[-1]):.2f}")

    A = {p: kloosterman_a(p) for p in PRIMES}

    # identity check: Σ mult U = a^{2k} at one prime
    p0 = PRIMES[len(PRIMES) // 2]
    a0 = np.clip(A[p0], -2.0, 2.0)
    th0 = np.arccos(a0 / 2.0)
    for k in (2, 3, 4):
        n = 2 * k
        recon = np.zeros_like(a0)
        for r in range(k + 1):
            recon += mult(n, r) * U_char(th0, n - 2 * r)
        err = float(np.max(np.abs(recon - a0 ** n)))
        print(f"CG identity check p={p0} k={k}: max|Σmult U − a^{n}| = {err:.2e}")

    print("\n--- per-k robust stats over primes ---")
    print(f"{'k':>2} {'med|R|/√p':>11} {'q90':>9} {'med α':>8} "
          f"{'√Σμ²':>10} {'Σμ':>10} {'|R|/√Σμ²√p med':>16} {'δ*_med':>8}")

    summary = {}
    for k in range(1, KMAX + 1):
        n = 2 * k
        mults = [mult(n, r) for r in range(k + 1)]
        q_norm = math.sqrt(sum(m * m for m in mults))  # √(Σ mult²)
        a_norm = sum(abs(m) for m in mults)            # Σ|mult| (~2^{2k} scale)
        ratios = []
        alphas = []
        quad_ratios = []
        for p in PRIMES:
            R, pieces = piece_residuals(A[p], k)
            absR = abs(R)
            ratios.append(absR / math.sqrt(p))
            # coherence on centered pieces
            num = 0.0
            den = 0.0
            for m, mu, V in pieces:
                Vc = V - ((p - 1) if m == 0 else 0.0)
                num += mu * Vc
                den += abs(mu * Vc)
            alphas.append(abs(num) / den if den > 1e-12 else float("nan"))
            quad_ratios.append(absR / (q_norm * math.sqrt(p) + 1e-30))
        med = float(np.median(ratios))
        q90 = float(np.quantile(ratios, 0.90))
        med_a = float(np.nanmedian(alphas))
        med_q = float(np.median(quad_ratios))
        # δ* via median of log|R| − ½log p  (level, not slope): report slope-median hybrid
        # Use Theil–Sen style: pairwise slopes median
        logs = [(math.log(p), math.log(abs(
            (np.clip(A[p], -2, 2) ** n).sum() - (p - 1) * catalan(k)
        ) + 1e-30)) for p in PRIMES]
        slopes = []
        for i in range(len(logs)):
            for j in range(i + 1, len(logs)):
                dx = logs[j][0] - logs[i][0]
                if abs(dx) < 1e-12:
                    continue
                slopes.append((logs[j][1] - logs[i][1]) / dx)
        dstar = float(np.median(slopes)) - 0.5 if slopes else float("nan")
        summary[k] = dict(med=med, q90=q90, alpha=med_a, q_norm=q_norm,
                          a_norm=a_norm, med_q=med_q, dstar=dstar)
        print(f"{k:>2} {med:11.2f} {q90:9.2f} {med_a:8.3f} "
              f"{q_norm:10.1f} {a_norm:10.1f} {med_q:16.3f} {dstar:+8.3f}")

    print("\nINTERPRETATION")
    print("  med α ≪ 1  => piece traces cancel (quadrature / random phases)")
    print("  med α ~ 1  => pieces ALIGN (trivial wall realized)")
    print("  |R|/(√Σμ² √p) = O(1) => multiplicity-weighted PF4 HOLDS on this model")
    print("  δ*_med ~ 0 => p-growth is square-root (robust Theil–Sen, not 5-pt OLS)")
    print()
    # depth verdict relative to k_dim / k_*
    p_hi = PRIMES[-1]
    print(f"At largest p={p_hi}: k_dim={k_dim(p_hi):.2f}, k_*={k_star(p_hi):.2f}, "
          f"measured up to k={KMAX}")
    holding = [k for k, s in summary.items() if s["med_q"] < 5.0 and abs(s["dstar"]) < 0.25]
    print(f"PF4-mult HOLDING (med_q<5 and |δ*| <0.25) at k ∈ {holding}")
    weak = [k for k, s in summary.items() if s["med_q"] >= 5.0 or s["dstar"] > 0.35]
    print(f"STRESSED / unresolved at k ∈ {weak}")
    print()
    print("CAVEAT: this is the Kloosterman model (piece dims ~ linear). Our campaign")
    print("sheaf has the same CG multiplicities but Swan(F^{⊗2k})~4^k; the mechanism")
    print("tested here is inter-piece phase cancellation under those multiplicities.")
    print("Bridge-critical depth k~log p remains the asymptotic gap (need larger p).")
