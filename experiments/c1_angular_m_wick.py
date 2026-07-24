#!/usr/bin/env python3
r"""Angular M-band Wick probes — phase cancellation, not |B| mass.

SOFT disease is uncancelled M 4-wise phases. Mass norms (L⁴, R₄, Gowers of |B|)
do not separate SOFT from liquids; this script measures phase forms that should.

Probes on B_M (DC and axes zeroed):
  phCancel   = |S₄(B_M)| / S₄(|B_M|)          (existing)
  unitWick   = Re S₄(U) / S₂(U)²,  U=B_M/|B_M|  (equal-mass phases)
  cosMean    = Re S₄(U) / S₄(ones_M)            (mean cos Σθ on additive quads)
  scramble z = E₄ᴹ(B_M) / mean |E₄ᴹ(|B|e^{iθ_rand})|  (alignment vs null)
  residFrac  = Re(S₄(B)−Σ_pure) / S₂²           (cross-band salvage)

Target: z ≫ 1 and unitWick large at SOFT; liquids near random-phase null.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp
from c1_hc2_dual import S2_S4, S4_of, band_masks


RNG = np.random.default_rng(0)


def BM_of(A: np.ndarray) -> np.ndarray:
    B = A.copy()
    B[0, :] = 0
    B[:, 0] = 0
    return B


def unitize(B: np.ndarray) -> np.ndarray:
    absB = np.abs(B)
    U = np.zeros_like(B)
    mask = absB > 1e-18
    U[mask] = B[mask] / absB[mask]
    return U


def scramble(B: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    absB = np.abs(B)
    mask = absB > 1e-18
    out = np.zeros_like(B)
    th = rng.uniform(0, 2 * np.pi, size=int(mask.sum()))
    out[mask] = absB[mask] * np.exp(1j * th)
    return out


def cell_angular(p: int, n: int, m: int, n_scramble: int = 24) -> dict:
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, 0] = 0
    BM = BM_of(A)
    masks = band_masks(p)
    parts = {name: np.where(mask, B, 0) for name, mask in masks.items()}

    S2, S4, E4 = S2_S4(A)
    S2M = float(np.sum(np.abs(BM) ** 2))
    S4M = S4_of(BM)
    E4M = float((S4M - 3 * S2M * S2M).real)
    S4abs = S4_of(np.abs(BM).astype(np.complex128))
    phCancel = abs(S4M) / abs(S4abs) if abs(S4abs) > 1e-18 else 0.0

    U = unitize(BM)
    S2U = float(np.sum(np.abs(U) ** 2))  # = #supp_M
    S4U = S4_of(U)
    unitWick = float(S4U.real) / (S2U * S2U) if S2U else 0.0
    ones = (np.abs(BM) > 1e-18).astype(np.complex128)
    S4ones = S4_of(ones)
    cosMean = float(S4U.real) / float(S4ones.real) if abs(S4ones.real) > 1e-18 else 0.0

    # random-phase null on same |B_M|
    null_e4 = []
    for _ in range(n_scramble):
        Bs = scramble(BM, RNG)
        s2 = float(np.sum(np.abs(Bs) ** 2))
        e4 = float((S4_of(Bs) - 3 * s2 * s2).real)
        null_e4.append(e4 / (s2 * s2) if s2 else 0.0)
    null_mean = float(np.mean(np.abs(null_e4)))
    null_std = float(np.std(null_e4))
    e4m_n = E4M / (S2M * S2M) if S2M else 0.0
    z_null = (e4m_n - float(np.mean(null_e4))) / null_std if null_std > 1e-12 else 0.0
    align_vs_null = abs(e4m_n) / null_mean if null_mean > 1e-12 else 0.0

    pure_sum = S4_of(parts["Q"]) + S4_of(parts["U"]) + S4_of(parts["M"])
    residual = S4_of(B) - pure_sum
    resid_frac = float(residual.real) / (S2 * S2) if S2 else 0.0
    pureM_frac = float(S4_of(parts["M"]).real) / (S2 * S2) if S2 else 0.0

    # cross salvage: how much residual offsets pure-M
    salvage = -resid_frac / pureM_frac if abs(pureM_frac) > 1e-9 else 0.0

    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    m2 = float(np.mean((x - lam) ** 2))
    m4 = float(np.mean((x - lam) ** 4))
    F = m2 / lam
    k4_ratio = (m4 - 3 * m2 * m2) / (m2 * m2) if m2 else float("nan")
    Nz = p * p - 1
    pois = lam + math.sqrt(2 * lam * math.log(Nz))

    return dict(
        n=n, m=m, p=p, F=F, k4_ratio=k4_ratio,
        Nbar_pois=float(x.max()) / pois,
        E4=E4 / (S2 * S2) if S2 else 0.0,
        E4M=e4m_n,
        phCancel=phCancel,
        unitWick=unitWick,
        cosMean=cosMean,
        z_null=z_null,
        align_vs_null=align_vs_null,
        null_mean=null_mean,
        pureM_frac=pureM_frac,
        resid_frac=resid_frac,
        salvage=salvage,
        suppM=int(S2U),
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"), (32, 8, 193, "liq"), (32, 8, 257, "liq"),
        (32, 8, 97, "STAR"), (24, 7, 73, "SOFT"),
        (24, 12, 193, "FALSE"), (32, 8, 353, "FALSE"),
        (22, 11, 89, "hiC"),
    ]
    print("=== Angular M Wick: SOFT vs liquids ===")
    print(
        f"{'cell':16} {'tag':6} {'E4M':>6} {'κ4':>5} {'phC':>5} "
        f"{'uWick':>7} {'cosμ':>6} {'zNull':>6} {'align':>6} {'salv':>5}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_angular(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:6}",
            f"{r['E4M']:6.2f}", f"{r['k4_ratio']:5.2f}", f"{r['phCancel']:5.3f}",
            f"{r['unitWick']:7.3f}", f"{r['cosMean']:6.3f}",
            f"{r['z_null']:6.2f}", f"{r['align_vs_null']:6.2f}",
            f"{r['salvage']:5.2f}",
        )

    print("\n=== F<0.9 census: do angular probes track E4M? ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        Fano = float(np.delete(G.ravel(), 0).var()) / lam
        if Fano >= 0.9:
            continue
        rows.append(cell_angular(p, n, m, n_scramble=12))

    mid = [r for r in rows if r["F"] >= 0.15]
    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73))
    print(f"F<0.9: {len(rows)}; mid F≥0.15: {len(mid)}")

    def corr(key: str) -> float:
        a = np.array([r["E4M"] for r in mid])
        b = np.array([r[key] for r in mid])
        if a.std() < 1e-12 or b.std() < 1e-12:
            return float("nan")
        return float(np.corrcoef(a, b)[0, 1])

    for key in ("phCancel", "unitWick", "cosMean", "z_null", "align_vs_null",
                "salvage", "pureM_frac", "k4_ratio"):
        print(f"  corr(E4M, {key}) mid = {corr(key):.3f}")

    print(
        f"SOFT: E4M={soft['E4M']:.2f} uWick={soft['unitWick']:.3f} "
        f"cosμ={soft['cosMean']:.3f} zNull={soft['z_null']:.2f} "
        f"align={soft['align_vs_null']:.2f} salv={soft['salvage']:.2f}"
    )

    print("\nTop |z_null| mid:")
    for r in sorted(mid, key=lambda z: -abs(z["z_null"]))[:8]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) z={r['z_null']:+.2f} "
            f"E4M={r['E4M']:.2f} uWick={r['unitWick']:.3f} "
            f"align={r['align_vs_null']:.2f} κ4={r['k4_ratio']:.2f}"
        )

    # Separation: SOFT alone above angular cuts?
    for key, thr in (("z_null", 4.0), ("align_vs_null", 3.0), ("unitWick", 0.5)):
        hot = [r for r in mid if r[key] > thr]
        soft_in = any((r["n"], r["m"], r["p"]) == (24, 7, 73) for r in hot)
        print(
            f"  mid {key}>{thr}: {len(hot)}; SOFT in={soft_in}; "
            f"max={max(r[key] for r in mid):.3f}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
