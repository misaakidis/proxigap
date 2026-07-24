#!/usr/bin/env python3
r"""L4 window reduction diagnostic — Fano headroom vs CGF remainder.

Windowed L4: K(θ) ≤ θ²λ/2 on [0,θ*].
Decompose K(θ) = (κ₂/2) θ² + R(θ). Then L4 ⟺

    R(θ) ≤ ((1−F) λ / 2) θ²     for all θ∈[0,θ*],

where F=κ₂/λ is the Fano factor. Headroom H=(1−F)λ/2; remainder must stay under it.

Also expands more liquid cells to stress-test the soft outlier (32,8,97).
"""
from __future__ import annotations

import itertools
import math
import time

import numpy as np


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primitive_root(p: int) -> int:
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


def mu_n(p: int, n: int) -> np.ndarray:
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return np.array(out, dtype=np.int64)


def fibre(p, n, m):
    H = mu_n(p, n)
    H2 = (H * H) % p
    C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    hist = np.zeros(p * p, dtype=np.int64)
    np.add.at(hist, (H[C].sum(1) % p) * p + (H2[C].sum(1) % p), 1)
    return np.delete(hist, 0).astype(np.float64)


def cgf(G, thetas):
    lam = G.mean()
    Gc = G - lam
    out = np.empty(len(thetas))
    for i, th in enumerate(thetas):
        x = th * Gc
        m = x.max()
        out[i] = m + math.log(np.exp(x - m).mean())
    return out, lam


def diagnose(p, n, m, n_grid=40):
    G = fibre(p, n, m)
    lam = float(G.mean())
    var = float(G.var())
    F = var / lam
    Nz = float(len(G))
    dens = lam / (2 * math.log(p))
    theta_star = math.sqrt(2.0 * math.log(Nz) / lam)
    thetas = np.linspace(0.0, theta_star, n_grid)
    K, _ = cgf(G, thetas)
    # Gaussian piece and remainder
    quad = 0.5 * var * thetas ** 2
    R = K - quad
    headroom = 0.5 * (1.0 - F) * lam * thetas ** 2  # ((1-F)λ/2) θ²
    envelope = 0.5 * lam * thetas ** 2
    # L4 slack: envelope - K; positive => holds
    slack = envelope - K
    # worst θ in (0,θ*]
    mask = thetas > 0
    min_slack = float(slack[mask].min())
    # worst remainder vs headroom: need R ≤ headroom
    # at θ=0 both 0; compare R/headroom
    with np.errstate(divide="ignore", invalid="ignore"):
        rh = np.where(headroom[mask] > 1e-15, R[mask] / headroom[mask], np.nan)
    max_rh = float(np.nanmax(rh)) if np.any(np.isfinite(rh)) else float("nan")
    # cumulants for Taylor check
    Gc = G - lam
    k3 = float((Gc ** 3).mean())
    k4 = float((Gc ** 4).mean()) - 3.0 * var * var
    # Taylor remainder proxy at θ*: k3 θ³/6 + k4 θ⁴/24
    ts = theta_star
    taylor_R = abs(k3) * ts ** 3 / 6 + abs(k4) * ts ** 4 / 24
    head_at_star = 0.5 * (1.0 - F) * lam * ts ** 2
    Nbar = int(G.max())
    pois_max = lam + math.sqrt(2 * lam * math.log(Nz))
    return dict(
        p=p, n=n, m=m, dens=dens, F=F, lam=lam, theta_star=ts,
        min_slack=min_slack,
        holds=min_slack >= -1e-9,
        max_R_over_head=max_rh,
        k3_over_lam=k3 / lam, k4_over_lam=k4 / lam,
        taylor_R=taylor_R, head_at_star=head_at_star,
        taylor_vs_head=taylor_R / head_at_star if head_at_star > 0 else float("nan"),
        Nbar_over_pois=Nbar / pois_max,
    )


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 96)
    print("L4 REDUCTION DIAGNOSTIC: R(θ) vs Fano headroom ((1−F)λ/2)θ²")
    print("=" * 96)

    CELLS = [
        (24, 12, 73), (24, 12, 97), (24, 12, 49), (24, 12, 145),
        (20, 10, 41), (20, 10, 61), (20, 10, 31),
        (32, 8, 97), (32, 8, 193), (32, 8, 257), (32, 8, 353),
        (16, 8, 17),
    ]
    # filter valid
    cells = []
    for n, m, p in CELLS:
        if is_prime(p) and (p - 1) % n == 0 and math.comb(n, m) <= 12_000_000:
            cells.append((n, m, p))
    # dedupe
    cells = sorted(set(cells))

    print(f"{'tag':7s} {'(n,m,p)':14s} {'dens':6s} {'F':5s} {'slack':8s} "
          f"{'R/head':7s} {'|κ4|/λ':8s} {'Tay/head':8s} {'N̄/pois':7s}")
    rows = []
    for n, m, p in cells:
        r = diagnose(p, n, m)
        rows.append(r)
        tag = "LIQUID" if r["dens"] >= 6 else ("MARG" if r["dens"] >= 1.5 else "SPARSE")
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['dens']:6.2f} {r['F']:5.2f} "
              f"{r['min_slack']:+8.3f} {r['max_R_over_head']:7.2f} "
              f"{abs(r['k4_over_lam']):8.1f} {r['taylor_vs_head']:8.2f} "
              f"{r['Nbar_over_pois']:7.3f}")

    liq = [r for r in rows if r["dens"] >= 6]
    print("\nLIQUID")
    print(f"  L4 holds (slack≥0): {sum(r['holds'] for r in liq)}/{len(liq)}")
    print(f"  soft (slack≥ -0.05·?): check min_slack values")
    if liq:
        print(f"  min_slack range: {min(r['min_slack'] for r in liq):+.4f} .. "
              f"{max(r['min_slack'] for r in liq):+.4f}")
        print(f"  R/headroom max:  {[round(r['max_R_over_head'],2) for r in liq]}")
        print(f"  Taylor/head:     {[round(r['taylor_vs_head'],2) for r in liq]}")

    print("\nREDUCTION")
    print("  L4 ⟺ R(θ) ≤ ((1−F)λ/2) θ² on [0,θ*]")
    print("  ⟸  F ≤ 1−δ  and  |R(θ)| ≤ (δ λ/2) θ²")
    print("  For small θ*: R(θ)≈κ3θ³/6+κ4θ⁴/24; need Taylor ≲ headroom.")
    print("  Sheaf side: bound F=κ₂/λ and the windowed remainder (traces on H¹_c).")
    print(f"\nDone in {time.time()-t0:.1f}s")
