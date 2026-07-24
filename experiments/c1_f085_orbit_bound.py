#!/usr/bin/env python3
r"""F<0.85 certificate stress + (24,7,73) orbit-height Fourier attack.

1. Widen dens≥6 census (ops-max configurable): exceptions to F<τ ⇒ N̄≤pois.
2. At (24,7,73): invert dual; measure how much of the max-orbit spike is
   carried by M-modes / top-|A| modes; compare crude bounds to N̄.
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import analyze, candidate_cells, fibre_dp, mu_n, orbit_stats


def f_threshold_sweep(ops_max: float, dens_min: float = 6.0) -> None:
    cells = candidate_cells(None, ops_max, dens_min)
    print(f"F-threshold sweep: {len(cells)} candidates ops_max={ops_max}")
    rows = []
    for n, m, p in cells:
        r = analyze(p, n, m)
        if r["dens"] < dens_min:
            continue
        rows.append(r)
    print(f"  dens≥{dens_min} cells: {len(rows)}")
    for tau in (0.70, 0.80, 0.85, 0.90, 0.95, 1.0):
        exc = [
            (r["n"], r["m"], r["p"], round(r["F"], 3), round(r["Nbar_pois"], 3))
            for r in rows
            if r["F"] < tau and r["Nbar_pois"] > 1
        ]
        print(f"  F<{tau} ⇒ N̄≤pois exceptions ({len(exc)}): {exc}")


def softb_fourier_attack() -> None:
    p, n, m = 73, 24, 7
    print(f"\n=== Fourier attack ({n},{m},{p}) ===")
    hist = fibre_dp(p, n, m)
    C = math.comb(n, m)
    H = mu_n(p, n)
    orb = orbit_stats(hist, H, p)
    lam = float(np.delete(hist.ravel(), 0).mean())
    Nz = p * p - 1
    Nbar = orb["max_g"]
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    pois_o = lam + math.sqrt(2 * lam * math.log(orb["n_orb"]))
    s1, s2 = orb["max_rep"]
    print(
        f"  λ={lam:.2f} N̄={Nbar:.0f} pois={pois:.2f} pois_orb={pois_o:.2f} "
        f"rep=({s1},{s2})"
    )

    A = np.fft.fft2(hist)
    # numpy: hist = ifft2(A); at (s1,s2): G = p^{-2} Σ A[u,v] ω^{-(...)}
    # Actually ifft2(A)[s1,s2] = p^{-2} Σ A[u,v] exp(2πi(us1+vs2)/p)
    # fft2 definition: A[u,v] = Σ hist[x,y] exp(-2πi(...))
    # so hist = ifft2(A) works.
    g_check = np.fft.ifft2(A).real
    assert abs(g_check[s1, s2] - Nbar) < 1e-6

    mag = np.abs(A)
    mag[0, 0] = 0  # drop DC
    # Sort dual modes by |A|
    flat_idx = np.argsort(mag.ravel())[::-1]
    us = flat_idx // p
    vs = flat_idx % p

    def partial_G(keep: int) -> float:
        mask = np.zeros_like(A, dtype=bool)
        for i in range(keep):
            mask[us[i], vs[i]] = True
        Ap = np.where(mask, A, 0)
        Ap[0, 0] = C  # restore DC
        return float(np.fft.ifft2(Ap).real[s1, s2])

    print("  top-K dual reconstruction of N̄:")
    for K in (1, 2, 4, 8, 16, 24, 48, 96, 200, 500, p * p - 1):
        gK = partial_G(min(K, p * p - 1))
        print(f"    K={K:4d}: G_K={gK:7.2f}  ({100 * gK / Nbar:5.1f}% of N̄)")

    # M-only / Q-only / U-only reconstructions
    def band_G(band: str) -> float:
        Ap = np.zeros_like(A)
        Ap[0, 0] = C
        if band == "Q":
            Ap[0, 1:] = A[0, 1:]
        elif band == "U":
            Ap[1:, 0] = A[1:, 0]
        elif band == "M":
            Ap[1:, 1:] = A[1:, 1:]
        elif band == "QM":
            Ap[0, 1:] = A[0, 1:]
            Ap[1:, 1:] = A[1:, 1:]
        return float(np.fft.ifft2(Ap).real[s1, s2])

    for band in ("Q", "U", "M", "QM"):
        gB = band_G(band)
        print(f"  {band}-only at max site: G={gB:.2f} ({100 * gB / Nbar:.1f}% of N̄)")

    # Crude bounds
    Mmax = float(mag.max())
    # |G-λ| ≤ p^{-2} Σ|A| ≤ (p²-1) Mmax / p²
    bound_l1 = lam + Mmax  # since Σ|A|/p² ≤ Mmax * (p²-1)/p² < Mmax
    # Better: |G-λ| ≤ p^{-2} * n_orb_dual * n * max_on_orbit...
    # Dual orbits under (u,v)↦(λu,λ²v): same A on orbit
    # Σ|A| = Σ_O n_O |A_O| ≤ n * ν * Mmax wait ν≈(p²-1)/n, so Σ|A|≤(p²-1)Mmax
    bound_l1 = lam + (p * p - 1) * Mmax / (p * p)
    # Single dual orbit coherent: |contrib| ≤ n * Mmax / p² * n? 
    # One dual value A0 appears n times on dual orbit; at a primal site aligned,
    # contrib = n A0 / p² * phase. |contrib| ≤ n Mmax / p²
    bound_1orb = lam + n * Mmax / (p * p)
    print(f"  |A|_max={Mmax:.1f}")
    print(f"  crude λ+(1-1/p²)|A|max = {bound_l1:.1f} (vs N̄={Nbar})")
    print(f"  one dual-orbit: λ+n|A|max/p² = {bound_1orb:.2f}")

    # How many dual orbits needed if each contributes ≤ n|A|/p²?
    # Actual excess = Nbar-lam; need excess / (n Mmax/p²) orbits if coherent
    excess = Nbar - lam
    unit = n * Mmax / (p * p)
    print(f"  excess={excess:.1f}; dual-orbit unit≤{unit:.3f}; "
          f"need ≥{excess / unit:.1f} coherent units")

    # Exact: sum |A| over dual / p²
    bound_l1exact = lam + float(mag.sum()) / (p * p)
    print(f"  λ+Σ|A|/p² = {bound_l1exact:.1f}")

    # Compare liquid neighbor (24,8,73) at its max
    print("\n  control (24,8,73):")
    hist2 = fibre_dp(73, 24, 8)
    A2 = np.fft.fft2(hist2)
    mag2 = np.abs(A2)
    mag2[0, 0] = 0
    N2 = float(np.delete(hist2.ravel(), 0).max())
    lam2 = float(np.delete(hist2.ravel(), 0).mean())
    s = np.unravel_index(np.argmax(np.where(np.arange(73 * 73) != 0, hist2.ravel(), -1)), (73, 73))
    # fix max site
    hist2[0, 0] = -1
    s1b, s2b = np.unravel_index(np.argmax(hist2), (73, 73))
    hist2[0, 0] = C  # wrong C for m=8
    C8 = math.comb(24, 8)
    hist2 = fibre_dp(73, 24, 8)
    A2 = np.fft.fft2(hist2)
    mag2 = np.abs(A2)
    mag2[0, 0] = 0
    flat = hist2.ravel().copy()
    flat[0] = -1
    idx = int(np.argmax(flat))
    s1b, s2b = idx // 73, idx % 73
    N2 = flat[idx]
    lam2 = float(np.delete(hist2.ravel(), 0).mean())
    M2 = float(mag2.max())
    print(
        f"    N̄={N2:.0f} λ={lam2:.1f} |A|max={M2:.1f} "
        f"λ+n|A|max/p²={lam2 + 24 * M2 / (73 * 73):.2f}"
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ops-max", type=float, default=5e8)
    ap.add_argument("--skip-sweep", action="store_true")
    args = ap.parse_args()
    if not args.skip_sweep:
        f_threshold_sweep(args.ops_max)
    softb_fourier_attack()


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
