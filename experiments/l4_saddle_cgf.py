#!/usr/bin/env python3
r"""L4 saddle-window CGF probe — K_p(θ) vs Poisson in the LD window.

Corrected L4 (l4_fibre_cumulants_probe.md): not κ_j≤λ ∀j, but

    K_p(θ) ≤ θ² λ / 2 + o(θ²λ)   for |θ| ≤ Θ(√(log N_z / λ)),

i.e. the cumulant generating function of the centred fibre field Ĝ = G−λ stays
at or below the Gaussian/Poisson quadratic in the large-deviation window that
controls N̄ = max G.

This script MEASURES, for true-liquid cells:
  K(θ) = log E_z[ exp(θ Ĝ(z)) ]   (empirical mean over nonzero-syndrome sites)
and compares to
  K_gauss(θ) = θ² λ / 2           (Gaussian with variance λ — Poisson leading)
  K_pois(θ)  = λ(e^θ − 1 − θ)     (exact centred Poisson CGF)
at θ on a grid up to θ* = √(2 log N_z / λ) (the LD saddle for N_z sites).

Supportive for windowed L4 iff K(θ) ≤ K_pois(θ) (or ≤ K_gauss) on [0, θ*].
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


def fibre_occupations(p: int, n: int, m: int) -> np.ndarray:
    H = mu_n(p, n)
    H2 = (H * H) % p
    C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    s1 = H[C].sum(axis=1) % p
    s2 = H2[C].sum(axis=1) % p
    hist = np.zeros(p * p, dtype=np.int64)
    np.add.at(hist, s1 * p + s2, 1)
    return np.delete(hist, 0)  # drop z=0


def cgf_empirical(G: np.ndarray, thetas: np.ndarray) -> np.ndarray:
    """K(θ) = log mean_z exp(θ (G−λ)), stable via logsumexp-style shift."""
    G = G.astype(np.float64)
    lam = G.mean()
    Gc = G - lam
    out = np.empty(len(thetas))
    for i, th in enumerate(thetas):
        # log mean exp(θ Gc) = logsumexp(θ Gc) - log N
        x = th * Gc
        m = x.max()
        out[i] = m + math.log(np.exp(x - m).mean())
    return out, lam


def k_gauss(theta, lam):
    return 0.5 * lam * theta * theta


def k_pois(theta, lam):
    # centred Poisson: λ(e^θ − 1 − θ)
    return lam * (np.exp(theta) - 1.0 - theta)


def probe(p: int, n: int, m: int, n_grid: int = 25) -> dict:
    G = fibre_occupations(p, n, m)
    lam = float(G.mean())
    Nz = float(len(G))
    dens = lam / (2 * math.log(p))
    # LD saddle for max over Nz sites, Gaussian rate
    theta_star = math.sqrt(2.0 * math.log(Nz) / lam) if lam > 0 else 0.0
    thetas = np.linspace(0.0, theta_star, n_grid)
    K, _ = cgf_empirical(G, thetas)
    var = float(G.var())  # κ₂
    Kg = k_gauss(thetas, lam)          # Poisson/Gaussian baseline (var=λ)
    Kv = k_gauss(thetas, var)          # true-variance Gaussian (var=κ₂)
    Kp = k_pois(thetas, lam)
    mask = thetas > 0
    ratio_g = K[mask] / Kg[mask]
    ratio_v = K[mask] / np.maximum(Kv[mask], 1e-30)
    ratio_p = K[mask] / Kp[mask]
    max_rg = float(ratio_g.max())
    max_rv = float(ratio_v.max())
    max_rp = float(ratio_p.max())
    Ks, Kgs, Kvs, Kps = float(K[-1]), float(Kg[-1]), float(Kv[-1]), float(Kp[-1])
    Nbar = int(G.max())
    pois_max = lam + math.sqrt(max(0.0, 2.0 * lam * math.log(Nz)))
    return dict(
        p=p, n=n, m=m, lam=lam, var=var, fano=var / lam if lam else float("nan"),
        dens=dens, Nz=Nz, theta_star=theta_star,
        max_K_over_gauss=max_rg,
        max_K_over_var=max_rv,
        max_K_over_pois=max_rp,
        K_at_star=Ks, Kg_at_star=Kgs, Kv_at_star=Kvs, Kp_at_star=Kps,
        ratio_star_g=Ks / Kgs if Kgs else float("nan"),
        ratio_star_v=Ks / Kvs if Kvs else float("nan"),
        ratio_star_p=Ks / Kps if Kps else float("nan"),
        below_gauss=max_rg <= 1.02,
        below_var=max_rv <= 1.05,   # mild tolerance for discreteness
        below_pois=max_rp <= 1.02,
        Nbar=Nbar, pois_max=pois_max,
        Nbar_over_pois=Nbar / pois_max if pois_max else float("nan"),
        thetas=thetas, K=K, Kg=Kg, Kv=Kv, Kp=Kp,
    )


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 92)
    print("L4 SADDLE-WINDOW CGF: K(θ)/K_gauss and K(θ)/K_pois on [0, θ*]")
    print("θ* = √(2 log N_z / λ)  — LD saddle for max over N_z sites")
    print("=" * 92)

    CELLS = [
        (24, 12, 73), (24, 12, 97), (20, 10, 41), (20, 10, 61),
        (32, 8, 97), (32, 8, 193),
        (24, 12, 241), (20, 10, 101),  # marginal
        (20, 10, 241),                 # sparse
    ]
    rows = []
    print(f"{'tag':7s} {'(n,m,p)':14s} {'dens':6s} {'F':5s} {'θ*':6s} "
          f"{'K/Kg':7s} {'K/Kv':7s} {'K/Kp':7s} {'N̄/pois':7s}  L4win?")
    for n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        r = probe(p, n, m)
        rows.append(r)
        tag = "LIQUID" if r["dens"] >= 6 else ("MARG" if r["dens"] >= 1.5 else "SPARSE")
        # L4 window vs Poisson-Gaussian (var λ): the stated bound
        win = "YES" if (r["dens"] >= 6 and r["below_gauss"]) else (
            "soft" if (r["dens"] >= 6 and r["max_K_over_gauss"] <= 1.40) else "no")
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['dens']:6.2f} {r['fano']:5.2f} "
              f"{r['theta_star']:6.3f} "
              f"{r['max_K_over_gauss']:7.3f} {r['max_K_over_var']:7.3f} "
              f"{r['max_K_over_pois']:7.3f} {r['Nbar_over_pois']:7.3f}  {win}")

    liq = [r for r in rows if r["dens"] >= 6]
    print("\nLIQUID WINDOW SUMMARY")
    if liq:
        print(f"  K/K_gauss(var=λ) : {[round(r['max_K_over_gauss'], 3) for r in liq]}")
        print(f"  K/K_gauss(var=κ2): {[round(r['max_K_over_var'], 3) for r in liq]}")
        print(f"  K/K_pois         : {[round(r['max_K_over_pois'], 3) for r in liq]}")
        print(f"  ≤1.02 vs λ-gauss? {all(r['below_gauss'] for r in liq)}  "
              f"≤1.40 vs λ-gauss? {all(r['max_K_over_gauss']<=1.40 for r in liq)}")
        print(f"  ≤1.05 vs κ2-gauss (true sub-Gaussian)? {all(r['below_var'] for r in liq)}")
        print(f"  mean N̄/poisMax  = {np.mean([r['Nbar_over_pois'] for r in liq]):.3f}")

    print("\nINTERPRETATION")
    print("  L4 as stated: K ≤ θ²λ/2 on [0,θ*] (Poisson-Gaussian). Supportive if YES/soft.")
    print("  True sub-Gaussian: K ≤ θ²κ₂/2. Can fail even when L4-vs-λ holds (F≪1 helps L4).")
    print("  Marginal/sparse exceeding = outside C1 regime (expected).")
    print(f"\nDone in {time.time()-t0:.1f}s")
