#!/usr/bin/env python3
r"""Menu §2 probe: F_p^*-dilation amplifier for max|P|.

CRITICAL: μ_n-dilation leaves P invariant (P(ζt,ζ²u)=P), so amplifying over
μ_n is vacuous. The usable symmetry is dilation by general λ∈F_p^*:
  P ↦ P^{(λ)}(t,u) := P(λ t, λ² u) = Σ_{a∈μ_n} e_p(t(λa)+u(λa)²)
which is the theta sum on the coset λμ_n (different function for λ∉μ_n).

Short amplifier: A_L = Σ_{k=0}^{L-1} P^{(g^k)} for primitive root g.

Emp: 𝔼|A|² = L 𝔼|P|² (incoherent); max|A|/(L max|P|) ≪ 1 decays in L.

See notes/c1_amplifier_maxP.md.
"""
from __future__ import annotations

import math
import sys
import time

import numpy as np
import sympy


def gmat(p: int, n: int):
    g = int(sympy.primitive_root(p))
    zeta = pow(g, (p - 1) // n, p)
    mu = np.array([pow(zeta, k, p) for k in range(n)], dtype=np.int64)
    t = np.arange(p)
    M = np.exp(2j * np.pi * (np.outer(t, mu) % p) / p)
    a2 = (mu * mu) % p
    Ph = np.exp(2j * np.pi * (np.outer(a2, t) % p) / p)
    return M @ Ph, g


def dilate(P: np.ndarray, p: int, lam: int) -> np.ndarray:
    lam2 = (lam * lam) % p
    ts = (lam * np.arange(p)) % p
    us = (lam2 * np.arange(p)) % p
    return P[np.ix_(ts, us)]


def main() -> None:
    cells = [(16, 257), (16, 337), (16, 577), (32, 1153), (32, 1217)]
    print("=== F_p^*-dilation amplifier (μ_n amp is vacuous) ===")
    print(f"{'n':>4} {'p':>6} {'L':>4} {'ev':>7} {'ratio':>7} {'peak':>7} "
          f"{'max|A|/√(L n log)':>18}")
    t0 = time.time()
    for n, p in cells:
        P, g = gmat(p, n)
        # sanity: μ_n invariance
        zeta = pow(g, (p - 1) // n, p)
        assert np.max(np.abs(dilate(P, p, zeta) - P)) < 1e-8

        absP = np.abs(P)
        absP0 = absP.copy()
        absP0[0, 0] = 0
        mP = float(absP0.max())
        meanP2 = float((absP ** 2).mean())
        ev = mP / math.sqrt(n * math.log(p))

        for L in [1, 2, 4, 8, 16, min(32, (p - 1) // 2)]:
            if L > p - 1:
                continue
            A = np.zeros_like(P)
            for k in range(L):
                A += dilate(P, p, pow(g, k, p))
            absA = np.abs(A)
            absA0 = absA.copy()
            absA0[0, 0] = 0
            meanA2 = float((absA ** 2).mean())
            ratio = meanA2 / (L * meanP2)
            mA = float(absA0.max())
            peak = mA / (L * mP) if mP else float("nan")
            amp_ev = mA / math.sqrt(L * n * math.log(p * p))
            print(f"{n:4d} {p:6d} {L:4d} {ev:7.3f} {ratio:7.3f} {peak:7.3f} "
                  f"{amp_ev:18.3f}")
        print()
    print(f"elapsed {time.time()-t0:.1f}s")
    print("ratio~1: L2-incoherent (usable). peak≪1: peak cancellation.")
    print("μ_n check: P(ζt,ζ²u)=P identically — do not amplify over μ_n.")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
