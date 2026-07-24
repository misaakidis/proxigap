#!/usr/bin/env python3
r"""Pure Gauss P0: E₄(π₁^m 1_M) structure, Soft uniqueness, Weil-scale maj.

π₁(ξ)=Σ_{a∈μ_n} ψ(ξ·(a,a²)). Target: E₄(π₁^m / m! on M) ≤ 2.2 off Soft.

Probes:
  (1) |π₁|/√p histogram Soft vs liquid
  (2) E₄(π₁^k) vs k — Soft peak at k=m?
  (3) nearby cells (24,7,p'), (24,m,73), (n,7,73)
  (4) crude maj from L^∞ / L^2 of π₁^m
  (5) orbit fold of |π₁^m|² IPR
"""
from __future__ import annotations

import math
import sys
from math import factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import fibre_dp, mu_n, primes_upto
from c1_hc2_dual import S4_of
from c1_m_cancellation import dual_orbit_fold
from c1_pi2_unlock import power_sums_12


def pi1_field(p: int, n: int) -> np.ndarray:
    H = mu_n(p, n).astype(np.int64)
    H2 = (H * H) % p
    p1, _ = power_sums_12(p, H, H2)
    return p1


def E4_pi1_power(p1: np.ndarray, k: int, use_fact: bool = True) -> dict:
    """E₄ of F = 1_M · π₁^k / (k! if use_fact)."""
    p = p1.shape[0]
    F = np.zeros_like(p1)
    M = np.ones((p, p), dtype=bool)
    M[0, :] = False
    M[:, 0] = False
    if use_fact:
        F[M] = (p1[M] ** k) / factorial(k)
    else:
        F[M] = p1[M] ** k
    S2 = float(np.sum(np.abs(F) ** 2))
    S4 = S4_of(F)
    E4 = float((S4 - 3 * S2 * S2).real) / (S2 * S2) if S2 > 1e-30 else 0.0
    linf = float(np.max(np.abs(F)))
    # crude: |S4| ≤ linf² S2² / ?  actually |S4| ≤ (Σ|F|)⁴
    l1 = float(np.sum(np.abs(F)))
    maj_l1 = (l1**4) / (S2 * S2) - 3 if S2 else 0.0
    # |S4| ≤ S2 · (max|F|²) · #supp  → E4 ≤ (#supp)(linf²/S2)·(S2/S2) wait
    # |Σ F1F2F3F4| ≤ linf² Σ |F1F2| over pairs with constraints — use
    # S4 ≤ S2² * (linf² * nM / S2) = S2 · linf² · nM  ⇒ E4 ≤ nM linf²/S2 - 3
    nM = int(M.sum())
    maj_inf = (nM * linf**2) / S2 - 3 if S2 else 0.0
    return dict(E4=E4, S2=S2, linf=linf, maj_l1=maj_l1, maj_inf=maj_inf, nM=nM)


def pi1_stats(p1: np.ndarray, p: int) -> dict:
    M = np.ones_like(p1, dtype=bool)
    M[0, :] = False
    M[:, 0] = False
    z = np.abs(p1[M]) / math.sqrt(p)
    return dict(
        mean=float(z.mean()),
        std=float(z.std()),
        p90=float(np.percentile(z, 90)),
        p99=float(np.percentile(z, 99)),
        max=float(z.max()),
        frac_gt1=float(np.mean(z > 1.0)),
        frac_gt1_5=float(np.mean(z > 1.5)),
    )


def cell_gauss(p: int, n: int, m: int) -> dict:
    p1 = pi1_field(p, n)
    e = E4_pi1_power(p1, m, use_fact=True)
    st = pi1_stats(p1, p)
    # IPR of |π₁^m|² on M via dual fold of that field
    Fm = np.zeros_like(p1)
    M = np.ones_like(p1, dtype=bool)
    M[0, :] = False
    M[:, 0] = False
    Fm[M] = (p1[M] ** m) / factorial(m)
    H = mu_n(p, n)
    fold = dual_orbit_fold(Fm, H, "M")
    # E4 vs k curve (cheap powers)
    e_vs_k = {}
    for k in range(1, min(m + 3, 12)):
        e_vs_k[k] = E4_pi1_power(p1, k, use_fact=True)["E4"]

    # fibre moments for context (optional light)
    G = fibre_dp(p, n, m)
    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    Fano = float(x.var()) / lam
    return dict(
        n=n, m=m, p=p, F=Fano,
        E4_pi=e["E4"], maj_inf=e["maj_inf"], maj_l1=e["maj_l1"],
        ipr=fold["ipr"], neff=fold["neff"],
        e_vs_k=e_vs_k, **{f"z_{k}": v for k, v in st.items()},
    )


def main() -> None:
    print("=== Soft vs neighbors: E₄(π₁^m) ===")
    keys = [
        (24, 8, 73, "liq"),
        (24, 7, 73, "SOFT"),
        (24, 6, 73, "m6"),
        (24, 9, 73, "m9"),
        (24, 7, 97, "p97"),
        (24, 7, 89, "p89"),
        (24, 7, 193, "p193"),
        (32, 8, 97, "STAR"),
        (22, 7, 67, "n22"),
        (26, 7, 53, "nearW1"),
        (16, 8, 17, "tiny"),
    ]
    print(
        f"{'cell':16} {'tag':6} {'E4π':>6} {'IPR':>5} {'zmax':>5} "
        f"{'z>1.5':>5} {'maj∞':>8}"
    )
    rows = []
    for n, m, p, tag in keys:
        if (p - 1) % n or p <= n:
            print(f"({n},{m},{p})".ljust(16), f"{tag:6}", "skip")
            continue
        r = cell_gauss(p, n, m)
        r["tag"] = tag
        rows.append(r)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:6}",
            f"{r['E4_pi']:6.2f}", f"{r['ipr']:5.3f}", f"{r['z_max']:5.2f}",
            f"{r['z_frac_gt1_5']:5.2f}", f"{r['maj_inf']:8.1f}",
        )

    soft = next(r for r in rows if r["tag"] == "SOFT")
    print("\nE₄(π₁^k)/k! vs k (Soft vs liq):")
    liq = next(r for r in rows if r["tag"] == "liq")
    ks = sorted(set(soft["e_vs_k"]) | set(liq["e_vs_k"]))
    print(f"  {'k':>3} {'SOFT':>7} {'liq':>7}")
    for k in ks:
        print(
            f"  {k:3} {soft['e_vs_k'].get(k, float('nan')):7.2f} "
            f"{liq['e_vs_k'].get(k, float('nan')):7.2f}"
        )

    print("\n=== (24,7,p) sweep: is Soft p=73 unique? ===")
    print(f"{'p':>5} {'E4π':>6} {'F':>5} {'zmax':>5}")
    for p in primes_upto(300):
        if (p - 1) % 24 or p <= 24:
            continue
        # dens filter rough: C(24,7)/p² / 2log p
        C = math.comb(24, 7)
        dens = (C / (p * p)) / (2 * math.log(p))
        if dens < 3:
            continue
        r = cell_gauss(p, 24, 7)
        mark = " <-- SOFT" if p == 73 else ""
        print(f"{p:5} {r['E4_pi']:6.2f} {r['F']:5.2f} {r['z_max']:5.2f}{mark}")

    print("\n=== (24,m,73) m-sweep ===")
    for m in range(4, 13):
        r = cell_gauss(73, 24, m)
        print(f"  m={m:2} E4π={r['E4_pi']:6.2f} F={r['F']:.2f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
