#!/usr/bin/env python3
"""Soft driver: W(binom(m,2) P² R^{m-2}/m!) among index-3 dens≥6 cells."""
from __future__ import annotations

import math
import sys
from math import comb, factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import fibre_dp, p_max_for_dens, primes_upto
from c1_hc2_dual import S4_of
from c1_index3_polarize import W_of_power
from c1_subgroup_projector import reconstruct_pi1


def W_field(F: np.ndarray) -> float:
    p = F.shape[0]
    M = np.ones((p, p), dtype=bool)
    M[0, :] = False
    M[:, 0] = False
    Fm = np.zeros_like(F)
    Fm[M] = F[M]
    S2 = float(np.sum(np.abs(Fm) ** 2))
    if S2 < 1e-30:
        return 0.0
    return float((S4_of(Fm) - 3 * S2 * S2).real) / (S2 * S2)


def main() -> None:
    rows = []
    for n in range(12, 40, 2):
        for m in range(max(1, n // 4), n // 2 + 1):
            C = math.comb(n, m)
            if C < 100:
                continue
            for p in primes_upto(p_max_for_dens(C, 6.0)):
                if p <= n or (p - 1) % n or (p - 1) // n != 3:
                    continue
                dens = (C / (p * p)) / (2 * math.log(p))
                if dens < 5.5 or n * m * p * p > 3e8:
                    continue
                G = fibre_dp(p, n, m)
                lam = float(np.delete(G.ravel(), 0).mean())
                densG = lam / (2 * math.log(p))
                if densG < 6:
                    continue
                Fvar = float(np.delete(G.ravel(), 0).var()) / lam
                pi, Gs = reconstruct_pi1(p, n)
                P, R = Gs[0] / 3, (Gs[1] + Gs[2]) / 3
                W = W_of_power(pi, m)
                T2 = comb(m, 2) * (P**2) * (R ** (m - 2)) / factorial(m)
                W2 = W_field(T2)
                dPR = W - W_of_power(R, m)
                rows.append((W, W2, dPR, n, m, p, densG, Fvar))

    print("=== idx-3 dens≥6: W vs W(P²R^{m-2}) ===")
    print(f"{'W':>5} {'W2':>6} {'ΔPR':>5} cell")
    for t in sorted(rows, reverse=True)[:20]:
        W, W2, dPR, n, m, p, d, F = t
        tag = "SOFT" if (n, m, p) == (24, 7, 73) else ""
        print(f"{W:5.2f} {W2:6.2f} {dPR:5.2f} ({n},{m},{p}) dens={d:.1f} F={F:.2f} {tag}")

    soft = [t for t in rows if t[0] > 2.2]
    hot2 = [t for t in rows if t[1] > 1.5]
    print(f"\nW>2.2 count={len(soft)}  W2>1.5 count={len(hot2)}")
    print("W2>1.5 cells:", [(t[3], t[4], t[5], t[1]) for t in hot2])


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
