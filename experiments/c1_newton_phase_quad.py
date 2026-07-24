#!/usr/bin/env python3
r"""Structured Newton/ψ phase Err on M-quadruples + F<0.9 census.

B_ξ = [t^m]∏(1+t ψ(ξ·(a,a²))). Predict phase from the Gauss-sum walk:
  π₁(ξ) = Σ_a ψ(ξ·(a,a²)),  θ̂_ξ := m · arg(π₁(ξ))

Soft lock candidate predicates (census):
  circ_corr(arg B, θ̂) large, and/or E₄ᴹ ≈ E₄^π := E₄(|B|e^{iθ̂}).
Liquids: circ small, E₄^π may be large but actual E₄ᴹ cancels.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp, mu_n
from c1_hc2_dual import S4_of


def circ_corr(a: np.ndarray, b: np.ndarray, w: np.ndarray) -> float:
    w = w / w.sum()
    return float(np.abs(np.sum(w * np.exp(1j * (a - b)))))


def pi1_plane(p: int, H: np.ndarray, H2: np.ndarray) -> np.ndarray:
    """π₁[u,v] = Σ_a ψ(u a + v a²), vectorized."""
    Wu = np.exp(2j * np.pi * np.outer(np.arange(p), H) / p)   # (p, n)
    Wv = np.exp(2j * np.pi * np.outer(np.arange(p), H2) / p)  # (p, n)
    return Wu @ Wv.T  # (p, p): sum_a Wu[u,a] Wv[v,a]


def cell_newton_phase(p: int, n: int, m: int) -> dict:
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, :] = 0
    B[:, 0] = 0
    H = mu_n(p, n).astype(np.int64)
    H2 = (H * H) % p
    pi1 = pi1_plane(p, H, H2)

    mask = np.abs(B) > 1e-12
    absB = np.abs(B)
    argB = np.angle(B)
    argHat = np.angle(pi1) * m
    cc = circ_corr(argB[mask], argHat[mask], absB[mask])

    Bh = np.zeros_like(B)
    Bh[mask] = absB[mask] * np.exp(1j * argHat[mask])
    S2 = float(np.sum(absB**2))
    S4B = S4_of(B)
    S4Bh = S4_of(Bh)
    E4M = float((S4B - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0
    E4hat = float((S4Bh - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0

    delta = np.zeros_like(B)
    delta[mask] = np.exp(1j * (argB[mask] - argHat[mask]))
    S4d = S4_of(delta * absB)
    resid = float((S4d - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0

    # lock scores
    close = abs(E4M - E4hat) / max(abs(E4hat), abs(E4M), 1e-9)
    # Soft-like: π₁ form explains actual excess and excess is supercritical
    lock = (close < 0.35) and (E4M > 3.0)

    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    m2 = float(np.mean((x - lam) ** 2))
    m4 = float(np.mean((x - lam) ** 4))
    F = m2 / lam
    k4 = (m4 - 3 * m2 * m2) / (m2 * m2) if m2 else float("nan")
    Nz = p * p - 1
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    Nbar = float(x.max())

    return dict(
        n=n, m=m, p=p, F=F, k4_ratio=k4,
        E4M=E4M, E4hat=E4hat, resid=resid,
        circ_corr=cc, close=close, lock=lock,
        Nbar_pois=Nbar / pois,
        mean_abs_pi1=float(np.mean(np.abs(pi1[1:, 1:]))),
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"),
        (24, 7, 73, "SOFT"),
        (32, 8, 97, "STAR"),
        (32, 8, 193, "liq2"),
        (22, 11, 89, "hiC"),
        (16, 8, 17, "tiny"),
        (18, 6, 19, "hiκ"),
    ]
    print("=== Newton π₁-phase (spot) ===")
    print(
        f"{'cell':16} {'tag':5} {'κ4':>5} {'E4M':>6} {'E4π':>6} {'circ':>5} "
        f"{'close':>5} {'lock':>4} {'res':>6}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_newton_phase(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:5}",
            f"{r['k4_ratio']:5.2f}", f"{r['E4M']:6.2f}", f"{r['E4hat']:6.2f}",
            f"{r['circ_corr']:5.3f}", f"{r['close']:5.2f}",
            f"{str(r['lock']):>4}", f"{r['resid']:6.2f}",
        )

    print("\n=== F<0.9 dens≥6 census: does π₁-lock isolate Soft? ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)  # dens filter
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        F = float(np.delete(G.ravel(), 0).var()) / lam
        if F >= 0.9:
            continue
        rows.append(cell_newton_phase(p, n, m))

    mid = [r for r in rows if r["F"] >= 0.15]
    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73))
    print(f"F<0.9 cells: {len(rows)}; mid F≥0.15: {len(mid)}")

    def corr(a_key: str, b_key: str = "E4M") -> float:
        a = np.array([r[b_key] for r in mid])
        b = np.array([r[a_key] for r in mid])
        if a.std() < 1e-12 or b.std() < 1e-12:
            return float("nan")
        return float(np.corrcoef(a, b)[0, 1])

    for key in ("circ_corr", "close", "E4hat", "resid", "k4_ratio"):
        print(f"  corr(E4M, {key}) mid = {corr(key):.3f}")

    locked = [r for r in mid if r["lock"]]
    print(f"  lock predicate (close<0.35 ∧ E4M>3): {len(locked)} cells")
    for r in locked:
        print(
            f"    ({r['n']},{r['m']},{r['p']}) E4M={r['E4M']:.2f} "
            f"E4π={r['E4hat']:.2f} circ={r['circ_corr']:.3f} "
            f"κ4={r['k4_ratio']:.2f} N/p={r['Nbar_pois']:.3f}"
        )

    # circ cuts
    for thr in (0.05, 0.10, 0.15, 0.20):
        hot = [r for r in mid if r["circ_corr"] > thr]
        soft_in = any((r["n"], r["m"], r["p"]) == (24, 7, 73) for r in hot)
        mx = max(r["circ_corr"] for r in mid)
        print(
            f"  mid circ>{thr}: {len(hot)}; Soft in={soft_in}; "
            f"max={mx:.3f} @ "
            + str(
                max(
                    ((r["circ_corr"], r["n"], r["m"], r["p"]) for r in mid),
                )[1:]
            )
        )

    # HC₂ fail vs lock
    hc2_fail = [r for r in mid if r["k4_ratio"] > 3]
    print(f"  mid κ4/σ⁴>3: {len(hc2_fail)}")
    for r in hc2_fail:
        print(
            f"    ({r['n']},{r['m']},{r['p']}) κ4={r['k4_ratio']:.2f} "
            f"E4M={r['E4M']:.2f} circ={r['circ_corr']:.3f} lock={r['lock']}"
        )

    print(
        f"SOFT: circ={soft['circ_corr']:.3f} close={soft['close']:.3f} "
        f"E4M={soft['E4M']:.2f} E4π={soft['E4hat']:.2f} lock={soft['lock']}"
    )

    # Top circ in mid
    print("\nTop circ mid:")
    for r in sorted(mid, key=lambda z: -z["circ_corr"])[:12]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) circ={r['circ_corr']:.3f} "
            f"E4M={r['E4M']:.2f} E4π={r['E4hat']:.2f} close={r['close']:.2f} "
            f"κ4={r['k4_ratio']:.2f} N/p={r['Nbar_pois']:.3f}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
