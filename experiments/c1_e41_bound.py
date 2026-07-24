#!/usr/bin/env python3
r"""E₄¹ bound attack: orbit fold + phase-quad coherence + crude majorants.

E₄¹ = E₄(|B_M| exp(i m arg π₁)). Soft iff E₄¹>3 on mid-band.

Tests:
  (1) dual-orbit IPR of |B| vs of the π₁-phased field — Soft not |B|-IPR
  (2) mass fraction in top orbits needed to recreate E₄¹
  (3) mean cos(m Σ_{j=1}^4 arg π₁(ξ_j)) on additive M-quadruples,
      weighted by Π|B| — Soft coherence spike?
  (4) crude maj: (Σ|B|)⁴ / S₂² and Weil-flat |B|=const — do they force ≤3?
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp, mu_n
from c1_hc2_dual import S4_of
from c1_m_cancellation import dual_orbit_fold
from c1_pi2_unlock import power_sums_12


RNG = np.random.default_rng(2)


def cell_e41(p: int, n: int, m: int, n_quad: int = 8000) -> dict:
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, :] = 0
    B[:, 0] = 0
    H = mu_n(p, n).astype(np.int64)
    H2 = (H * H) % p
    p1, _p2 = power_sums_12(p, H, H2)

    mask = np.abs(B) > 1e-12
    absB = np.abs(B)
    S2 = float(np.sum(absB**2))
    Bh = np.zeros_like(B)
    Bh[mask] = absB[mask] * np.exp(1j * m * np.angle(p1[mask]))
    S4h = S4_of(Bh)
    E41 = float((S4h - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0
    E4M = float((S4_of(B) - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0

    fold = dual_orbit_fold(B, H, "M")
    orbs = fold["orbs"]
    ipr = fold["ipr"]

    # top-k mass rebuild of E41: keep only top k orbits' |B|, zero rest
    orbs_sorted = orbs  # already sorted by mass
    Hl = H.tolist()
    top_e41 = {}
    for k in (1, 2, 4, 8, 16):
        Bt = np.zeros_like(B)
        for o in orbs_sorted[:k]:
            u0, v0 = o["u"], o["v"]
            for lam in Hl:
                uu = (int(lam) * u0) % p
                vv = (int(lam) * int(lam) * v0) % p
                if uu > 0 and vv > 0 and absB[uu, vv] > 1e-12:
                    Bt[uu, vv] = absB[uu, vv] * np.exp(1j * m * np.angle(p1[uu, vv]))
        s2t = float(np.sum(np.abs(Bt) ** 2))
        if s2t < 1e-18:
            top_e41[k] = float("nan")
            continue
        e = float((S4_of(Bt) - 3 * s2t * s2t).real) / (s2t * s2t)
        top_e41[k] = e

    # MC: weighted phase coherence on additive quads
    # sample ξ1,ξ2,ξ3 uniform on M with |B|>0; ξ4= -ξ1-ξ2-ξ3; require M
    us, vs = np.where(mask)
    nsite = len(us)
    if nsite < 4:
        cos_mean = 0.0
        wcos = 0.0
    else:
        csum = 0.0
        wsum = 0.0
        hits = 0
        for _ in range(n_quad):
            i = RNG.integers(0, nsite, size=3)
            u1, v1 = int(us[i[0]]), int(vs[i[0]])
            u2, v2 = int(us[i[1]]), int(vs[i[1]])
            u3, v3 = int(us[i[2]]), int(vs[i[2]])
            u4 = (-u1 - u2 - u3) % p
            v4 = (-v1 - v2 - v3) % p
            if u4 == 0 or v4 == 0:
                continue
            if absB[u4, v4] < 1e-12:
                continue
            th = m * (
                np.angle(p1[u1, v1])
                + np.angle(p1[u2, v2])
                + np.angle(p1[u3, v3])
                + np.angle(p1[u4, v4])
            )
            wt = absB[u1, v1] * absB[u2, v2] * absB[u3, v3] * absB[u4, v4]
            csum += wt * np.cos(th)
            wsum += wt
            hits += 1
        wcos = float(csum / wsum) if wsum > 0 else 0.0
        cos_mean = wcos

    # crude majorants for E41+3 = S4/S2²
    l1 = float(absB.sum())
    maj_l1 = (l1**4) / (S2 * S2) if S2 else 0.0  # S4 ≤ l1^4
    # flat-phase random: E41≈0; coherent all phases 0: S4=(Σ|B|²)² = S2² → E41=-2?
    # fully coherent Bh = |B| (all phase 0): S4 = S4_of(absB)
    E4_abs = float((S4_of(absB.astype(np.complex128)) - 3 * S2 * S2).real) / (S2 * S2)

    # Weil-ish: replace |B| by const on M, phases = m arg π₁
    nM = int(np.sum(mask))
    flat = np.zeros_like(B)
    flat[mask] = (math.sqrt(S2 / nM)) * np.exp(1j * m * np.angle(p1[mask]))
    s2f = float(np.sum(np.abs(flat) ** 2))
    E41_flat = float((S4_of(flat) - 3 * s2f * s2f).real) / (s2f * s2f) if s2f else 0.0

    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    m2 = float(np.mean((x - lam) ** 2))
    m4 = float(np.mean((x - lam) ** 4))
    F = m2 / lam
    k4 = (m4 - 3 * m2 * m2) / (m2 * m2) if m2 else float("nan")

    return dict(
        n=n, m=m, p=p, F=F, k4_ratio=k4, E4M=E4M, E41=E41,
        ipr=ipr, n_orb=len(orbs),
        top1=top_e41.get(1), top2=top_e41.get(2), top4=top_e41.get(4),
        top8=top_e41.get(8), top16=top_e41.get(16),
        wcos=cos_mean, E4_abs=E4_abs, E41_flat=E41_flat,
        maj_l1=maj_l1, frac_top4=float(sum(o["mass"] for o in orbs_sorted[:4]) / S2),
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"),
        (24, 7, 73, "SOFT"),
        (32, 8, 97, "STAR"),
        (22, 11, 89, "hiC"),
        (22, 10, 89, "near"),
        (16, 8, 17, "tiny"),
    ]
    print("=== E₄¹ structure / coherence ===")
    print(
        f"{'cell':16} {'tag':5} {'E41':>6} {'wcos':>6} {'IPR':>5} "
        f"{'top4':>6} {'flat':>6} {'|B|ph':>6}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_e41(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:5}",
            f"{r['E41']:6.2f}", f"{r['wcos']:6.3f}", f"{r['ipr']:5.3f}",
            f"{r['top4']:6.2f}", f"{r['E41_flat']:6.2f}", f"{r['E4_abs']:6.2f}",
        )
        print(
            f"{'':16} tops E41: 1={r['top1']:.2f} 2={r['top2']:.2f} "
            f"4={r['top4']:.2f} 8={r['top8']:.2f} 16={r['top16']:.2f} "
            f"f4={r['frac_top4']:.2f}"
        )

    print("\n=== mid-band: does wcos / top4 isolate Soft? ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        F = float(np.delete(G.ravel(), 0).var()) / lam
        if not (0.15 <= F < 0.9):
            continue
        rows.append(cell_e41(p, n, m, n_quad=4000))

    print(f"mid: {len(rows)}")
    hot = [r for r in rows if r["E41"] > 3]
    print(f"E41>3: {len(hot)}")
    for r in hot:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) E41={r['E41']:.2f} wcos={r['wcos']:.3f} "
            f"top4={r['top4']:.2f} IPR={r['ipr']:.3f}"
        )

    a = np.array([r["E41"] for r in rows])
    for key in ("wcos", "ipr", "top4", "E41_flat", "E4_abs", "frac_top4", "E4M"):
        b = np.array([r[key] for r in rows], dtype=np.float64)
        c = float(np.corrcoef(a, b)[0, 1]) if np.nanstd(b) >= 1e-12 else float("nan")
        print(f"  corr(E41, {key}) = {c:.3f}")

    print("\nTop wcos mid:")
    for r in sorted(rows, key=lambda z: -z["wcos"])[:8]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) wcos={r['wcos']:.3f} E41={r['E41']:.2f} "
            f"E4M={r['E4M']:.2f} IPR={r['ipr']:.3f}"
        )

    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73))
    liq = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 8, 73))
    print(
        f"\nSOFT/liq: wcos {soft['wcos']:.3f}/{liq['wcos']:.3f} "
        f"top4 {soft['top4']:.2f}/{liq['top4']:.2f} "
        f"flat {soft['E41_flat']:.2f}/{liq['E41_flat']:.2f} "
        f"IPR {soft['ipr']:.3f}/{liq['ipr']:.3f}"
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
