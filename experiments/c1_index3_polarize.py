#!/usr/bin/env python3
r"""Index-3 polarization: π₁=(G₀+G₁+G₂)/3; which pieces drive W(m)?

Probes for index=(p−1)/n=3:
  (1) W full vs leave-one-out (drop one G_ℓ)
  (2) W of pure (G_ℓ/3)^m
  (3) circ corr of (G_ℓ/3)^m vs π₁^m
  (4) L² mass of multinomial types (i,j,k) in π₁^m expansion
  Soft vs cool idx-3.
"""
from __future__ import annotations

import sys
from math import factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_gauss_e4_pi1 import E4_pi1_power
from c1_hc2_dual import S4_of
from c1_subgroup_projector import reconstruct_pi1


def W_of_power(F: np.ndarray, m: int) -> float:
    """E₄(1_M · F^m / m!)."""
    p = F.shape[0]
    M = np.ones((p, p), dtype=bool)
    M[0, :] = False
    M[:, 0] = False
    Fm = np.zeros_like(F)
    Fm[M] = (F[M] ** m) / factorial(m)
    S2 = float(np.sum(np.abs(Fm) ** 2))
    if S2 < 1e-30:
        return 0.0
    return float((S4_of(Fm) - 3 * S2 * S2).real) / (S2 * S2)


def cell_polarize(p: int, n: int, m: int) -> dict:
    assert (p - 1) // n == 3
    pi, Gs = reconstruct_pi1(p, n)
    s = 1.0 / 3.0
    W_full = W_of_power(pi, m)
    W_ref = E4_pi1_power(pi, m)["E4"]

    Wp = [W_of_power(G * s, m) for G in Gs]
    Wloo = []
    for drop in range(3):
        F = s * sum(G for i, G in enumerate(Gs) if i != drop)
        Wloo.append(W_of_power(F, m))

    M = np.ones((p, p), dtype=bool)
    M[0, :] = False
    M[:, 0] = False
    pm = pi[M] ** m
    w = np.abs(pm)
    wn = w / (w.sum() + 1e-30)

    circs = []
    for G in Gs:
        gm = (s * G[M]) ** m
        circs.append(float(np.abs(np.sum(wn * np.exp(1j * (np.angle(gm) - np.angle(pm)))))))

    # multinomial L² mass shares of π₁^m = Σ C(m;ijk) s^m G0^i G1^j G2^k
    tnorm = float(np.sum(np.abs(pm) ** 2)) + 1e-30
    type_mass: dict[tuple[int, int, int], float] = {}
    G0, G1, G2 = Gs
    for i in range(m + 1):
        for j in range(m - i + 1):
            k = m - i - j
            coef = factorial(m) // (factorial(i) * factorial(j) * factorial(k))
            F = coef * (s**m) * (G0**i) * (G1**j) * (G2**k)
            mass = float(np.sum(np.abs(F[M]) ** 2)) / tnorm
            key = tuple(sorted((i, j, k), reverse=True))
            type_mass[key] = type_mass.get(key, 0.0) + mass

    top = sorted(type_mass.items(), key=lambda z: -z[1])[:6]
    # mixedness: mass not on pure (m,0,0)
    pure_mass = type_mass.get((m, 0, 0), 0.0)
    # types with all three nonzero
    triple = sum(v for (a, b, c), v in type_mass.items() if a and b and c)
    double = sum(
        v for (a, b, c), v in type_mass.items() if (a and b and not c) or (a and c and not b) or (b and c and not a)
    )

    return dict(
        n=n, p=p, m=m, W=W_full, W_ref=W_ref,
        Wp=Wp, Wloo=Wloo, mean_loo=float(np.mean(Wloo)),
        delta_loo=W_full - float(np.mean(Wloo)),
        circs=circs, top=top,
        pure_mass=pure_mass, double=double, triple=triple,
    )


def main() -> None:
    keys = [
        (24, 73, 7, "SOFT"),
        (24, 73, 8, "liq"),
        (22, 67, 7, "cool"),
        (26, 79, 7, "coolb"),
        (32, 97, 8, "star"),
        (20, 61, 7, "reheat"),
    ]
    print("=== index-3 Soft vs cool polarization ===")
    print(
        f"{'tag':7} {'cell':12} {'W':>6} {'loo':>6} {'Δloo':>6} "
        f"{'pure%':>5} {'dbl%':>5} {'tri%':>5}"
    )
    rows = []
    for n, p, m, tag in keys:
        if (p - 1) % n or (p - 1) // n != 3:
            continue
        r = cell_polarize(p, n, m)
        r["tag"] = tag
        rows.append(r)
        print(
            f"{tag:7} ({n},{p})m{m}".ljust(20),
            f"{r['W']:6.2f} {r['mean_loo']:6.2f} {r['delta_loo']:+6.2f} "
            f"{100*r['pure_mass']:5.1f} {100*r['double']:5.1f} {100*r['triple']:5.1f}"
        )
        print(
            f"{'':20} Wp={[round(x,2) for x in r['Wp']]} "
            f"circ={[round(c,2) for c in r['circs']]}"
        )
        print(
            f"{'':20} top " + ", ".join(f"{k}:{v:.2f}" for k, v in r["top"][:4])
        )

    soft = next(r for r in rows if r["tag"] == "SOFT")
    cool = next(r for r in rows if r["tag"] == "cool")
    print("\nSOFT − cool (m=7 idx=3):")
    for key in ("W", "mean_loo", "delta_loo", "pure_mass", "double", "triple"):
        print(f"  {key}: Soft={soft[key]:.4f} cool={cool[key]:.4f} Δ={soft[key]-cool[key]:+.4f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
