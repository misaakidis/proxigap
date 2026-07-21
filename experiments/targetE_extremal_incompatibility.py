#!/usr/bin/env python3
"""Extremal-incompatibility probe for the collision conic at ρ = s/√p ≤ 1.

Question (from notes/targetE_conic_density_aware.md): at critical density, can
the disc-(−3) pencil realize the García–Voloch / Corvaja–Zannier extremal
N ≍ s^{2/3}, or is that branch incompatible so the density term O(s²/p) governs?

Uses maxN_and_witness from targetE_conic_density_aware.py.
"""
from __future__ import annotations

import math
import sys

sys.path.insert(0, "experiments")
from targetE_conic_density_aware import is_prime, maxN_and_witness


def nearest_p(s: int, tgt: int):
    lo, hi = max(tgt // 2, s + 1), min(tgt * 2 + 2000, tgt * 3)
    cand = [p for p in range(lo, hi) if is_prime(p) and (p - 1) % s == 0]
    return min(cand, key=lambda q: abs(q - tgt)) if cand else None


def twopower_ladder():
    print("=== 2-power at ρ≈1 ===")
    pts = []
    for v in range(3, 8):
        s = 2**v
        p = nearest_p(s, s * s)
        if not p:
            print(f"s={s}: no p")
            continue
        N, _, _, _ = maxN_and_witness(p, s)
        r = N / s ** (2 / 3)
        pts.append((s, N, r, p))
        print(
            f"s={s} p={p} ρ={s / p**0.5:.3f} N={N} "
            f"N/s23={r:.4f} N/(s2/p)={N / (s * s / p):.2f}",
            flush=True,
        )
    use = [(math.log(s), math.log(r)) for s, N, r, _ in pts if s >= 16]
    if len(use) >= 2:
        n = len(use)
        mx = sum(x for x, _ in use) / n
        my = sum(y for _, y in use) / n
        slope = sum((x - mx) * (y - my) for x, y in use) / sum(
            (x - mx) ** 2 for x, y in use
        )
        print(
            f"fit N/s^{{2/3}} ~ s^{{{slope:.3f}}} (δ={-slope:.3f}) "
            f"for s=16..{pts[-1][0]}",
            flush=True,
        )
    return pts


def three_split():
    print("\n=== 3|s vs 3∤s at ρ≈1 ===")
    for s in (12, 15, 20, 21, 24, 28, 36, 40, 48, 56, 60, 63, 72, 80):
        p = nearest_p(s, s * s)
        if not p:
            continue
        if abs(s / p**0.5 - 1) > 0.2:
            continue
        N, _, _, _ = maxN_and_witness(p, s)
        print(
            f"s={s} 3|s={'Y' if s % 3 == 0 else 'N'} p={p} "
            f"ρ={s / p**0.5:.2f} N={N} N/s23={N / s**(2/3):.3f} "
            f"N/s={N / s:.3f} N/(s2/p)={N / (s * s / p):.1f}",
            flush=True,
        )


def rho_sweep_fixed_s():
    print("\n=== fixed s=32,64: N/s23 vs ρ ===")
    for s in (32, 64):
        # primes with s|p-1 spanning ρ ~ 0.5..3
        tgt_ps = []
        for target_rho in (0.5, 1.0, 1.5, 2.0, 3.0):
            # ρ = s/√p ⇒ p = (s/ρ)^2
            tgt = int((s / target_rho) ** 2)
            p = nearest_p(s, tgt)
            if p:
                tgt_ps.append(p)
        for p in sorted(set(tgt_ps)):
            N, _, _, _ = maxN_and_witness(p, s)
            rho = s / p**0.5
            print(
                f"s={s} p={p} ρ={rho:.2f} N={N} "
                f"N/s23={N / s**(2/3):.3f} N/(s2/p)={N / max(s*s/p, 1e-9):.2f}",
                flush=True,
            )


if __name__ == "__main__":
    twopower_ladder()
    three_split()
    rho_sweep_fixed_s()
    print("\nDone. See notes/targetE_extremal_incompatibility.md")
