#!/usr/bin/env python3
r"""M-cancellation attack: fold dual 4-linear form onto μ_n-orbits.

Dual scaling: A(λu, λ²v) = A(u,v) for λ∈μ_n (plane). Orbits in dual F_p²\{0}
have size |O| | n. Fold B to orbit reps; S₂ = Σ_O |O| |B_O|².

For M-band (u,v both nonzero), study:
  - IPR_M = Σ_O (|O||B_O|²)² / S₂(M)²   (dual orbit concentration)
  - phase alignment of top M-orbits at the primal max site
  - majorant: |E₄| ≤ f(IPR, max|B|, Weil P)

Also compare |B_O| to Newton maj from π_k on that (u,v).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp, mu_n
from c1_hc2_dual import S2_S4, S4_of
from c1_newton_majorant import majorant_e, pi_plane


def prim_root(p: int) -> int:
    fac, nn, q = [], p - 1, 2
    while q * q <= nn:
        if nn % q == 0:
            fac.append(q)
            while nn % q == 0:
                nn //= q
        q += 1
    if nn > 1:
        fac.append(nn)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def dual_orbit_fold(B: np.ndarray, H: np.ndarray, band: str = "M") -> dict:
    """Fold |B|² into μ_n dual orbits; return orbit list for given band."""
    p = B.shape[0]
    seen = np.zeros((p, p), dtype=bool)
    orbs = []  # (u,v, size, Bval, mass=size*|B|²)
    for u in range(p):
        for v in range(p):
            if u == 0 and v == 0:
                continue
            if band == "M" and (u == 0 or v == 0):
                continue
            if band == "Q" and not (u == 0 and v != 0):
                continue
            if band == "U" and not (u != 0 and v == 0):
                continue
            if seen[u, v]:
                continue
            pts = []
            for lam in H.tolist():
                uu = (lam * u) % p
                vv = (lam * lam * v) % p
                if not seen[uu, vv]:
                    seen[uu, vv] = True
                    pts.append((uu, vv))
            # B constant on orbit?
            vals = [B[uu, vv] for uu, vv in pts]
            b0 = vals[0]
            if any(abs(v - b0) > 1e-6 * max(1, abs(b0)) for v in vals):
                # allow; take mean
                b0 = sum(vals) / len(vals)
            mass = len(pts) * abs(b0) ** 2
            orbs.append(dict(u=u, v=v, size=len(pts), B=b0, mass=mass, absB=abs(b0)))
    masses = np.array([o["mass"] for o in orbs], dtype=np.float64)
    S2 = float(masses.sum())
    ipr = float(np.sum(masses**2) / S2**2) if S2 > 0 else 0.0
    # participation number
    neff = 1.0 / ipr if ipr > 0 else 0.0
    orbs.sort(key=lambda o: -o["mass"])
    return dict(orbs=orbs, S2=S2, ipr=ipr, neff=neff, n_orb=len(orbs))


def phase_align_at_site(
    B: np.ndarray, H: np.ndarray, s1: int, s2: int, top: list[dict], p: int
) -> dict:
    """Alignment of top M dual orbits' full orbit sums at primal (s1,s2)."""
    num = 0j
    den = 0.0
    for o in top:
        u0, v0 = o["u"], o["v"]
        sm = 0j
        for lam in H.tolist():
            uu = (lam * u0) % p
            vv = (lam * lam * v0) % p
            w = np.exp(-2j * np.pi * ((uu * s1 + vv * s2) % p) / p)
            sm += B[uu, vv] * w
        num += sm
        den += abs(sm)  # coherent vs incoherent orbit-sum magnitudes
    # Better den: sum of |orbit contrib|
    den = 0.0
    num = 0j
    for o in top:
        u0, v0 = o["u"], o["v"]
        sm = 0j
        for lam in H.tolist():
            uu = (lam * u0) % p
            vv = (lam * lam * v0) % p
            w = np.exp(-2j * np.pi * ((uu * s1 + vv * s2) % p) / p)
            sm += B[uu, vv] * w
        num += sm
        den += abs(sm)
    coh = abs(num) / den if den > 0 else 0.0
    return dict(coh=coh, abs_sum=abs(num), l1=den)


def newton_bound_at(p: int, n: int, m: int, u: int, v: int) -> dict:
    H = [int(x) for x in mu_n(p, n)]
    H2 = [(a * a) % p for a in H]
    abs_pi = pi_plane(p, H, H2, u, v, m)
    P = max(abs_pi[1:]) if m else 0.0
    ehat = majorant_e(abs_pi, m)
    return dict(P=P, maj=ehat[m], Weil=2 * math.sqrt(p))


def analyze_cell(p: int, n: int, m: int) -> dict:
    G = fibre_dp(p, n, m)
    H = mu_n(p, n)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, 0] = 0
    S2, S4, E4 = S2_S4(A)
    # M-only
    BM = B.copy()
    BM[0, :] = 0
    BM[:, 0] = 0
    S2M = float(np.sum(np.abs(BM) ** 2))
    S4M = S4_of(BM)
    E4M = float((S4M - 3 * S2M * S2M).real)

    fold = dual_orbit_fold(B, H, "M")
    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    F = float(x.var()) / lam
    Nbar = float(x.max())
    # max site
    flat = G.ravel().copy()
    flat[0] = -1
    idx = int(np.argmax(flat))
    s1, s2 = idx // p, idx % p

    top = fold["orbs"][: min(12, len(fold["orbs"]))]
    align = phase_align_at_site(B, H, s1, s2, top, p)
    # Newton maj at top orbit and at max-|B| M orbit
    top_newt = (
        newton_bound_at(p, n, m, top[0]["u"], top[0]["v"]) if top else dict(P=0, maj=0)
    )
    # actual |A| at top vs maj
    ratio_maj = top[0]["absB"] / top_newt["maj"] if top and top_newt["maj"] else float("nan")

    Nz = p * p - 1
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    return dict(
        n=n, m=m, p=p, F=F, Nbar_pois=Nbar / pois,
        E4_over_S2sq=E4 / (S2 * S2) if S2 else float("nan"),
        E4M_over_S2Msq=E4M / (S2M * S2M) if S2M else float("nan"),
        fM=S2M / S2 if S2 else 0,
        ipr_M=fold["ipr"], neff_M=fold["neff"],
        n_orb_M=fold["n_orb"],
        top_absB=top[0]["absB"] if top else 0,
        top_mass_frac=top[0]["mass"] / fold["S2"] if top and fold["S2"] else 0,
        align12=align["coh"],
        top_P=top_newt["P"], top_maj_ratio=ratio_maj,
        s1=s1, s2=s2,
    )


def main() -> None:
    keys = [
        (24, 8, 73, "liq"), (32, 8, 193, "liq"), (32, 8, 257, "liq"),
        (32, 8, 97, "STAR"), (24, 7, 73, "SOFT"),
        (24, 12, 193, "FALSE"), (32, 8, 353, "FALSE"),
        (32, 10, 449, "nearF"), (28, 14, 673, "nearF"),
        (26, 13, 157, "hiC"), (22, 11, 89, "hiC"),
    ]
    print("=== M-orbit fold / alignment / Newton ===")
    print(
        f"{'cell':16} {'tag':6} {'E4':>6} {'E4M':>6} {'IPR':>6} {'neff':>5} "
        f"{'top%':>5} {'align':>5} {'|B|/maj':>7} {'N/p':>5}"
    )
    for n, m, p, tag in keys:
        if (p - 1) % n:
            continue
        r = analyze_cell(p, n, m)
        print(
            f"({n},{m},{p})".ljust(16), f"{tag:6}",
            f"{r['E4_over_S2sq']:6.2f}",
            f"{r['E4M_over_S2Msq']:6.2f}",
            f"{r['ipr_M']:6.4f}",
            f"{r['neff_M']:5.1f}",
            f"{r['top_mass_frac']:5.3f}",
            f"{r['align12']:5.3f}",
            f"{r['top_maj_ratio']:7.3f}",
            f"{r['Nbar_pois']:5.3f}",
        )

    print("\n=== F<0.9 census: does IPR_M or align separate SOFT? ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        F = float(np.delete(G.ravel(), 0).var()) / lam
        if F >= 0.9:
            continue
        rows.append(analyze_cell(p, n, m))

    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73))
    others = [r for r in rows if (r["n"], r["m"], r["p"]) != (24, 7, 73)]
    print(f"cells: {len(rows)}")
    print(
        f"SOFT: E4={soft['E4_over_S2sq']:.3f} E4M={soft['E4M_over_S2Msq']:.3f} "
        f"IPR={soft['ipr_M']:.4f} neff={soft['neff_M']:.1f} "
        f"align={soft['align12']:.3f} top%={soft['top_mass_frac']:.3f}"
    )
    print(
        f"others max E4={max(r['E4_over_S2sq'] for r in others):.3f} "
        f"max E4M={max(r['E4M_over_S2Msq'] for r in others):.3f} "
        f"max IPR={max(r['ipr_M'] for r in others):.4f} "
        f"max align={max(r['align12'] for r in others):.3f}"
    )

    # Separating cuts
    for name, key, thr in [
        ("IPR_M", "ipr_M", 0.02),
        ("IPR_M", "ipr_M", 0.05),
        ("align12", "align12", 0.5),
        ("align12", "align12", 0.7),
        ("E4M", "E4M_over_S2Msq", 3.0),
        ("E4M", "E4M_over_S2Msq", 4.0),
        ("E4M", "E4M_over_S2Msq", 5.0),
    ]:
        hot = [r for r in rows if r[key] > thr]
        print(
            f"  {name}>{thr}: {len(hot)} cells; "
            f"includes SOFT={any((r['n'],r['m'],r['p'])==(24,7,73) for r in hot)}; "
            f"list={[(r['n'],r['m'],r['p'], round(r[key],3)) for r in sorted(hot, key=lambda z:-z[key])[:6]]}"
        )

    # Proposed majorant: E4 ≤ 3 + c*(neff_M)^{-1} * something
    # Test: E4M ≤ 3 + 6*IPR_M * neff? 
    print("\nFit: E4M vs IPR")
    for r in sorted(rows, key=lambda z: -z["E4M_over_S2Msq"])[:8]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) E4M={r['E4M_over_S2Msq']:.2f} "
            f"IPR={r['ipr_M']:.4f} align={r['align12']:.3f} E4={r['E4_over_S2sq']:.2f}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
