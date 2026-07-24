#!/usr/bin/env python3
r"""Newton truncation: when does e_m lock to π₁^m?

B_ξ = e_m(ω), ω_a=ψ(ξ·(a,a²)), p_k=Σ ω_a^k = π_k(ξ).
Newton–Girard:
  k e_k = Σ_{j=1}^k (-1)^{j-1} e_{k-j} p_j,  e_0=1.

Truncate p_j=0 for j>r → e_m^{(r)}. Leading r=1: e_m^{(1)} = p_1^m / m!.

Soft lock ⇔ actual arg e_m ≈ arg(p_1^m) on M-mass.
"""
from __future__ import annotations

import math
import sys
from math import factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp, mu_n
from c1_hc2_dual import S4_of
from c1_newton_phase_quad import circ_corr


def power_sums(p: int, H: np.ndarray, H2: np.ndarray, kmax: int) -> list[np.ndarray]:
    out = []
    for k in range(1, kmax + 1):
        Wu = np.exp(2j * np.pi * np.outer((k * np.arange(p)) % p, H) / p)
        Wv = np.exp(2j * np.pi * np.outer((k * np.arange(p)) % p, H2) / p)
        out.append(Wu @ Wv.T)
    return out


def newton_e_from_p(pvecs: list[complex], m: int) -> complex:
    e = [1 + 0j] + [0j] * m
    for k in range(1, m + 1):
        s = 0j
        for j in range(1, k + 1):
            pj = pvecs[j - 1] if j - 1 < len(pvecs) else 0j
            s += ((-1) ** (j - 1)) * e[k - j] * pj
        e[k] = s / k
    return e[m]


def trunc_field(pis: list[np.ndarray], m: int, r: int, mask: np.ndarray) -> np.ndarray:
    p = pis[0].shape[0]
    out = np.zeros((p, p), dtype=np.complex128)
    us, vs = np.where(mask)
    for u, v in zip(us.tolist(), vs.tolist()):
        pvecs = [pis[j][u, v] for j in range(r)]
        while len(pvecs) < m:
            pvecs.append(0j)
        out[u, v] = newton_e_from_p(pvecs[:m], m)
    return out


def cell_trunc(p: int, n: int, m: int, higher: bool = False) -> dict:
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, :] = 0
    B[:, 0] = 0
    H = mu_n(p, n).astype(np.int64)
    H2 = (H * H) % p
    pis = power_sums(p, H, H2, 2)
    mask = np.abs(B) > 1e-12
    absB = np.abs(B)
    S2 = float(np.sum(absB**2))

    e1 = np.zeros_like(B)
    e1[mask] = (pis[0][mask] ** m) / factorial(m)

    def fid(Eapprox: np.ndarray) -> dict:
        am = absB[mask]
        cc = circ_corr(np.angle(B[mask]), np.angle(Eapprox[mask]), am)
        rel = float(
            np.sum(am * np.abs(B[mask] - Eapprox[mask]))
            / (np.sum(am * absB[mask]) + 1e-30)
        )
        Bh = np.zeros_like(B)
        Bh[mask] = absB[mask] * np.exp(1j * np.angle(Eapprox[mask]))
        S4 = S4_of(Bh)
        E4 = float((S4 - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0
        return dict(circ=cc, rel=rel, E4=E4)

    f1 = fid(e1)
    S4B = S4_of(B)
    E4M = float((S4B - 3 * S2 * S2).real) / (S2 * S2) if S2 else 0.0
    close1 = abs(E4M - f1["E4"]) / max(abs(E4M), abs(f1["E4"]), 1e-9)

    out: dict = dict(
        n=n, m=m, p=p, E4M=E4M,
        circ1=f1["circ"], rel1=f1["rel"], E4_1=f1["E4"], close1=close1,
        lock1=(close1 < 0.35) and (E4M > 3),
    )

    if higher and p <= 100:
        pis_full = power_sums(p, H, H2, m)
        f2 = fid(trunc_field(pis_full, m, 2, mask))
        out.update(circ2=f2["circ"], rel2=f2["rel"], E4_2=f2["E4"])
        if p <= 80:
            f3 = fid(trunc_field(pis_full, m, 3, mask))
            out.update(circ3=f3["circ"], rel3=f3["rel"], E4_3=f3["E4"])

    p1 = np.abs(pis[0][mask])
    w = absB[mask]
    w = w / w.sum()
    out["mean_P1"] = float(np.sum(w * p1) / math.sqrt(p))
    out["mean_P2overP1"] = float(np.sum(w * np.abs(pis[1][mask]) / (p1**2 + 1e-12)))
    lead_abs = np.abs(e1[mask])
    tight = (lead_abs > 0) & (absB[mask] < 2 * lead_abs) & (absB[mask] > 0.5 * lead_abs)
    out["frac_lead_tight"] = float(np.sum(w[tight])) if tight.any() else 0.0

    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    m2 = float(np.mean((x - lam) ** 2))
    m4 = float(np.mean((x - lam) ** 4))
    out["F"] = m2 / lam
    out["k4_ratio"] = (m4 - 3 * m2 * m2) / (m2 * m2) if m2 else float("nan")
    return out


def main() -> None:
    keys = [
        (24, 8, 73, "liq"),
        (24, 7, 73, "SOFT"),
        (32, 8, 97, "STAR"),
        (32, 8, 193, "liq2"),
        (22, 11, 89, "hiC"),
        (22, 10, 89, "near"),
        (16, 8, 17, "tiny"),
        (18, 6, 19, "hiκ"),
    ]
    print("=== Newton truncation fidelity (r=1 leading) ===")
    print(
        f"{'cell':16} {'tag':5} {'E4M':>6} {'E4¹':>6} {'circ1':>5} {'rel1':>5} "
        f"{'P1':>5} {'P2/P1²':>7} {'lock1':>5}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = cell_trunc(p, n, m, higher=True)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:5}",
            f"{r['E4M']:6.2f}", f"{r['E4_1']:6.2f}", f"{r['circ1']:5.3f}",
            f"{r['rel1']:5.2f}", f"{r['mean_P1']:5.2f}",
            f"{r['mean_P2overP1']:7.3f}", f"{str(r['lock1']):>5}",
        )
        if "circ2" in r:
            print(
                f"{'':16} {'r=2':5} {'':6} {r['E4_2']:6.2f} {r['circ2']:5.3f} "
                f"{r['rel2']:5.2f}"
            )
        if "circ3" in r:
            print(
                f"{'':16} {'r=3':5} {'':6} {r['E4_3']:6.2f} {r['circ3']:5.3f} "
                f"{r['rel3']:5.2f}"
            )

    print("\n=== mid-band F<0.9: lock1 uniqueness ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        F = float(np.delete(G.ravel(), 0).var()) / lam
        if F >= 0.9 or F < 0.15:
            continue
        rows.append(cell_trunc(p, n, m, higher=False))

    print(f"mid cells: {len(rows)}")
    locked = [r for r in rows if r["lock1"]]
    print(f"lock1: {len(locked)}")
    for r in locked:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) E4M={r['E4M']:.2f} "
            f"E4¹={r['E4_1']:.2f} circ1={r['circ1']:.3f} P1={r['mean_P1']:.2f}"
        )

    a = np.array([r["E4M"] for r in rows])
    for key in ("circ1", "rel1", "close1", "mean_P1", "mean_P2overP1", "E4_1"):
        b = np.array([r[key] for r in rows])
        c = float(np.corrcoef(a, b)[0, 1]) if b.std() >= 1e-12 else float("nan")
        print(f"  corr(E4M, {key}) = {c:.3f}")

    print("\nTop circ1 mid:")
    for r in sorted(rows, key=lambda z: -z["circ1"])[:10]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) circ1={r['circ1']:.3f} "
            f"E4M={r['E4M']:.2f} E4¹={r['E4_1']:.2f} close1={r['close1']:.2f} "
            f"P1={r['mean_P1']:.2f} κ4={r['k4_ratio']:.2f}"
        )

    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73))
    liq = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 8, 73))
    print(
        f"\nSOFT vs liq: circ1 {soft['circ1']:.3f}/{liq['circ1']:.3f} "
        f"rel1 {soft['rel1']:.3f}/{liq['rel1']:.3f} "
        f"P2/P1² {soft['mean_P2overP1']:.3f}/{liq['mean_P2overP1']:.3f} "
        f"tight {soft['frac_lead_tight']:.3f}/{liq['frac_lead_tight']:.3f}"
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
