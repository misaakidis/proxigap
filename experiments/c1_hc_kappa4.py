#!/usr/bin/env python3
r"""HC proof attack: κ₄ ↔ ρ₂, dual L⁴, and Bonami degree heuristics.

Exact (site, mean-zero X=G−λ, σ²=Fλ=m₂):
    m₄ = E X⁴ = κ₄ + 3 σ⁴
    ρ₂ = ‖X‖₄/(√2 σ) = (m₄)^{1/4}/(√2 σ) = (3 + κ₄/σ⁴)^{1/4}/√2

So (HC at k=2) ρ₂≤C ⟺ κ₄/σ⁴ ≤ (C√2)⁴ − 3.

Plancherel (numpy fft2): Σ_{s}(G−λ)² = p^{-2} Σ_{(u,v)≠0}|A|².
Fourth moment via dual is not |A|-only (needs 4-fold correlations);
we record dual R₄ := (Σ|A|⁴)^{1/4}/(Σ|A|²)^{1/2} as a coherence proxy.

Bonami heuristic: degree-m boolean fn satisfies ‖f‖_q ≤ (q-1)^{m/2} ‖f‖_2;
histogram bins are not that fn — but if effective degree d_eff ≪ m,
ρ_k ≲ (2k-1)^{d_eff/2}/√k stays O(1).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp


def cell_stats(p: int, n: int, m: int) -> dict:
    hist = fibre_dp(p, n, m)
    x = np.delete(hist.ravel(), 0)
    lam = float(x.mean())
    xc = x - lam
    m2 = float(np.mean(xc**2))
    m4 = float(np.mean(xc**4))
    m6 = float(np.mean(xc**6))
    m8 = float(np.mean(xc**8))
    F = m2 / lam
    sig2 = m2
    k4 = m4 - 3 * m2 * m2
    # ρ_k
    def rho(mom, k):
        return (mom ** (1 / (2 * k))) / (math.sqrt(k) * math.sqrt(sig2))

    rho2 = rho(m4, 2)
    rho3 = rho(m6, 3)
    rho4 = rho(m8, 4)
    Cstar = max(rho2, rho3, rho4)

    # dual
    A = np.fft.fft2(hist)
    mag2 = np.abs(A) ** 2
    mag2[0, 0] = 0
    S2 = float(mag2.sum())
    S4 = float((mag2**2).sum())  # Σ|A|⁴
    # R4 = (Σ|A|⁴)^{1/4} / (Σ|A|²)^{1/2} ∈ [N^{-1/4}, 1]; large ⇒ coherent
    R4 = (S4**0.25) / (S2**0.5) if S2 > 0 else 0.0
    # M-fraction of Σ|A|²
    M = float(mag2[1:, 1:].sum()) / (S2 + 1e-18)
    Q = float(mag2[0, 1:].sum()) / (S2 + 1e-18)

    Nz = p * p - 1
    Nbar = float(x.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))

    # HC k=2 threshold: κ4/σ⁴ ≤ (C√2)^4 - 3
    def k4_room(C):
        return (C * math.sqrt(2)) ** 4 - 3

    return dict(
        n=n, m=m, p=p, F=F, lam=lam, Nbar_pois=Nbar / pois,
        k4_over_sig4=k4 / (sig2**2),
        rho2=rho2, rho3=rho3, rho4=rho4, Cstar=Cstar,
        R4=R4, M=M, Q=Q,
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"), (32, 8, 193, "liq"), (32, 8, 257, "liq"),
        (32, 8, 97, "STAR"), (24, 7, 73, "SOFT"),
        (24, 12, 193, "FALSE"), (32, 8, 353, "FALSE"),
        (32, 10, 449, "nearF"), (28, 14, 673, "nearF"),
    ]
    print("=== κ₄/σ⁴ ↔ ρ₂; dual R₄ ===")
    print(
        f"{'cell':16} {'tag':6} {'F':>5} {'κ4/σ4':>8} {'ρ2':>5} {'C*':>5} "
        f"{'R4':>6} {'M':>5} {'N/p':>5}"
    )
    for n, m, p, tag in keys:
        r = cell_stats(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:6}", f"{r['F']:5.2f}",
            f"{r['k4_over_sig4']:8.2f}", f"{r['rho2']:5.2f}", f"{r['Cstar']:5.2f}",
            f"{r['R4']:6.3f}", f"{r['M']:5.2f}", f"{r['Nbar_pois']:5.3f}",
        )
        # verify identity ρ2 = (3+κ4/σ4)^{1/4}/√2
        pred = (3 + r["k4_over_sig4"]) ** 0.25 / math.sqrt(2)
        assert abs(pred - r["rho2"]) < 1e-6, (pred, r["rho2"])

    print("\nκ₄/σ⁴ ceilings for ρ₂≤C: C=1→", f"{(1*math.sqrt(2))**4-3:.3f}",
          " C=1.2→", f"{(1.2*math.sqrt(2))**4-3:.3f}",
          " C=1.5→", f"{(1.5*math.sqrt(2))**4-3:.3f}")

    # Census F<0.9: does ρ2≤1.2 or κ4/σ4 cut recover C*≤1.5 certificate?
    print("\n=== F<0.9 census (ops≤2e8): ρ₂ / κ₄ cuts ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        hist = fibre_dp(p, n, m)
        x = np.delete(hist.ravel(), 0)
        lam = float(x.mean())
        dens = lam / (2 * math.log(p))
        if dens < 6:
            continue
        F = float(x.var()) / lam
        if F >= 0.9:
            continue
        r = cell_stats(p, n, m)
        rows.append(r)

    print(f"cells: {len(rows)}")
    for C in (1.0, 1.1, 1.2, 1.3, 1.4, 1.5):
        under = [r for r in rows if r["rho2"] <= C]
        viol = [r for r in under if r["Nbar_pois"] > 1]
        print(
            f"  ρ₂≤{C}: {len(under)} cells; Exc inside: "
            f"{[(r['n'],r['m'],r['p']) for r in viol]}"
        )

    # κ4/σ4 cuts matching ρ2
    for thr, label in [(0.0, "≤0 (sub-Poisson4)"), (1.0, "≤1"), (3.0, "≤3"),
                       (5.25, "≤5.25 (ρ2≤1.2)"), (15.0, "≤15 (ρ2≤1.5)")]:
        # (C√2)^4 - 3 for C=1.2: 1.2^4 * 4 - 3 = 2.0736*4 - 3 = 5.294
        under = [r for r in rows if r["k4_over_sig4"] <= thr]
        viol = [r for r in under if r["Nbar_pois"] > 1]
        print(
            f"  κ4/σ⁴ {label}: {len(under)}; Exc: "
            f"{[(r['n'],r['m'],r['p'], round(r['k4_over_sig4'],2)) for r in viol]}"
        )

    # Who has largest κ4/σ4 in F<0.9?
    print("\nTop κ₄/σ⁴ in F<0.9:")
    for r in sorted(rows, key=lambda z: -z["k4_over_sig4"])[:10]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) κ4/σ4={r['k4_over_sig4']:.2f} "
            f"ρ2={r['rho2']:.2f} C*={r['Cstar']:.2f} N/pois={r['Nbar_pois']:.3f} "
            f"R4={r['R4']:.3f} M={r['M']:.2f}"
        )

    # Degree heuristic: Bonami (q-1)^{m/2} with q=2k — absurd for m=7
    print("\nBonami crude (2k-1)^{m/2}/√k at k=2 for m=7,8,12:")
    for m in (7, 8, 12, 16):
        for k in (2, 4):
            q = 2 * k
            bound = ((q - 1) ** (m / 2)) / math.sqrt(k)
            print(f"  m={m} k={k}: Bonami ρ≲{bound:.1e} (useless)")


if __name__ == "__main__":
    # fix dict keys with dots - invalid in the write above!
    sys.stdout.reconfigure(line_buffering=True)
    main()
