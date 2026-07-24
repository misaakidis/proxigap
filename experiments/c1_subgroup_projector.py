#!/usr/bin/env python3
r"""Subgroup projector: π₁ = (1/index) Σ_{χ: μ_n⊂ker χ} G_χ.

G_χ(u,v)=Σ_{a≠0} χ(a)ψ(ua+va²) — full-field two-term / generalized Gauss sum.
index=(p−1)/n. Soft has index=3 ⇒ only 3 twisted sums.

Checks:
  (1) identity on M
  (2) principal vs nontrivial energy share
  (3) W(m) vs W(principal) vs W(residual)
"""
from __future__ import annotations

import math
import sys
from math import factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import mu_n, prim_root
from c1_gauss_e4_pi1 import E4_pi1_power, pi1_field
from c1_hc2_dual import S4_of


def characters_trivial_on_mu_n(p: int, n: int) -> list[np.ndarray]:
    """Characters χ with μ_n ⊂ ker χ. There are index=(p−1)/n of them.

    χ_ℓ(g^k) = exp(2πi ℓ k / index), ℓ=0..index−1.
    1_{μ_n}(a) = (1/index) Σ_ℓ χ_ℓ(a).
    """
    assert (p - 1) % n == 0
    index = (p - 1) // n
    g = prim_root(p)
    dlog = np.full(p, -1, dtype=np.int64)
    x = 1
    for k in range(p - 1):
        dlog[x] = k
        x = (x * g) % p
    out = []
    for ell in range(index):
        chi = np.zeros(p, dtype=np.complex128)
        for a in range(1, p):
            chi[a] = np.exp(2j * np.pi * ell * dlog[a] / index)
        out.append(chi)
    return out


def G_chi_plane(p: int, chi: np.ndarray) -> np.ndarray:
    """G_χ[u,v] = Σ_{a=1}^{p-1} χ(a) ψ(u a + v a²)."""
    a = np.arange(1, p)
    a2 = (a * a) % p
    Wu = np.exp(2j * np.pi * np.outer(np.arange(p), a) / p)
    Wv = np.exp(2j * np.pi * np.outer(np.arange(p), a2) / p)
    return (Wu * chi[a][None, :]) @ Wv.T


def reconstruct_pi1(p: int, n: int) -> tuple[np.ndarray, list[np.ndarray]]:
    """π₁ = (1/index) Σ_{χ: μ_n ⊂ ker χ} G_χ."""
    index = (p - 1) // n
    chis = characters_trivial_on_mu_n(p, n)
    Gs = [G_chi_plane(p, chi) for chi in chis]
    pi_rec = sum(Gs) / index
    return pi_rec, Gs


def cell_projector(p: int, n: int, m: int) -> dict:
    pi_direct = pi1_field(p, n)
    pi_rec, Gs = reconstruct_pi1(p, n)
    M = np.ones((p, p), dtype=bool)
    M[0, :] = False
    M[:, 0] = False
    err = float(np.max(np.abs(pi_direct[M] - pi_rec[M])))
    # principal = j=0
    G0 = Gs[0]
    # energy shares on M
    e_pi = float(np.sum(np.abs(pi_direct[M]) ** 2))
    e0 = float(np.sum(np.abs(G0[M] / n) ** 2))
    # residual R = π₁ - G0/n
    R = pi_direct - G0 / n
    eR = float(np.sum(np.abs(R[M]) ** 2))
    # cross 2 Re <G0/n, R>
    cross = e_pi - e0 - eR

    # W from full π₁, from principal piece only, from residual
    def W_of(F: np.ndarray) -> float:
        Fm = np.zeros_like(F)
        Fm[M] = (F[M] ** m) / factorial(m)
        S2 = float(np.sum(np.abs(Fm) ** 2))
        if S2 < 1e-30:
            return 0.0
        return float((S4_of(Fm) - 3 * S2 * S2).real) / (S2 * S2)

    W = W_of(pi_direct)
    W0 = W_of(G0 / n)
    WR = W_of(R)

    # Weil-scale: mean |G_χ|/√p on M for each χ
    weil = []
    for G in Gs:
        z = np.abs(G[M]) / math.sqrt(p)
        weil.append(float(z.mean()))

    return dict(
        n=n, p=p, m=m, index=(p - 1) // n,
        err=err, e0_frac=e0 / e_pi if e_pi else 0.0,
        eR_frac=eR / e_pi if e_pi else 0.0,
        cross_frac=cross / e_pi if e_pi else 0.0,
        W=W, W0=W0, WR=WR,
        weil0=weil[0], weil_max=max(weil), weil_mean=float(np.mean(weil)),
    )


def main() -> None:
    print("=== projector identity π₁=(1/idx)Σ_{μ_n⊂ker χ} G_χ ===")
    keys = [
        (24, 73, 7, "SOFT"),
        (24, 73, 8, "liq"),
        (24, 97, 7, "cool24"),
        (22, 67, 7, "idx3"),
        (26, 79, 7, "idx3b"),
        (32, 97, 8, "STAR"),
        (16, 17, 8, "tiny"),
    ]
    print(
        f"{'cell':14} {'tag':7} {'err':>8} {'e0%':>5} {'eR%':>5} "
        f"{'W':>6} {'W0':>6} {'WR':>6} {'|G0|':>5}"
    )
    for n, p, m, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_projector(p, n, m)
        print(
            f"({n},{p}) m={m}".ljust(14), f"{tag:7}",
            f"{r['err']:.1e}", f"{100*r['e0_frac']:5.1f}", f"{100*r['eR_frac']:5.1f}",
            f"{r['W']:6.2f}", f"{r['W0']:6.2f}", f"{r['WR']:6.2f}",
            f"{r['weil0']:5.2f}",
        )

    print("\n=== Soft vs cool: nontrivial χ energy ===")
    for n, p, m, tag in [(24, 73, 7, "SOFT"), (24, 97, 7, "p97"),
                         (22, 67, 7, "n22"), (26, 79, 7, "n26")]:
        if (p - 1) % n:
            continue
        r = cell_projector(p, n, m)
        print(
            f"  {tag:6} idx={r['index']} eR%={100*r['eR_frac']:.1f} "
            f"W={r['W']:.2f} W0={r['W0']:.2f} WR={r['WR']:.2f} "
            f"weil_mean={r['weil_mean']:.2f}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
