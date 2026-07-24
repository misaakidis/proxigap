#!/usr/bin/env python3
r"""L4 surrogate — fibre cumulants of G vs Poisson (dense liquid).

Lemma X / L4: the fibre-field CGF stays sub-Poisson to depth ~log p, off Exc.
This script does NOT prove L4; it measures the first cumulants of the literal
occupation field G(z) in the true-liquid regime (dens≳6 from the behavior probe)
and checks whether κ_j(G) ≤ κ_j(Poisson(λ)) = λ for j=2,3,4.

Also reports the LD max check: N̄ vs λ + √(2λ log N_z).

Self-contained. w=2 enumeration only (dense cells are small-p).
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


def occupation_field(p: int, n: int, m: int) -> np.ndarray:
    """Return G over all p² syndromes as flat int64 array (incl. z=0)."""
    H = mu_n(p, n)
    H2 = (H * H) % p
    C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    s1 = H[C].sum(axis=1) % p
    s2 = H2[C].sum(axis=1) % p
    hist = np.zeros(p * p, dtype=np.int64)
    np.add.at(hist, s1 * p + s2, 1)
    return hist


def cumulants_from_samples(x: np.ndarray):
    """First cumulants of a real sample (population, not Bessel)."""
    x = x.astype(np.float64)
    m1 = float(x.mean())
    xc = x - m1
    m2 = float((xc ** 2).mean())
    m3 = float((xc ** 3).mean())
    m4 = float((xc ** 4).mean())
    k1 = m1
    k2 = m2
    k3 = m3
    k4 = m4 - 3.0 * m2 * m2
    return k1, k2, k3, k4


def probe_cell(p: int, n: int, m: int) -> dict:
    G = occupation_field(p, n, m)
    # exclude z=0 condensate from the fibre field used for C1
    Gz = G.copy()
    Gz[0] = 0
    # stats over the p²−1 nonzero syndrome sites (zeros included as empty)
    sites = np.delete(Gz, 0)
    k1, k2, k3, k4 = cumulants_from_samples(sites)
    lam = k1
    Nbar = int(sites.max())
    Nz = float(len(sites))
    pois_max = lam + math.sqrt(max(0.0, 2.0 * lam * math.log(Nz))) if lam > 0 else 0.0
    dens = lam / (2 * math.log(p))
    # Poisson cumulants all equal λ; ratios κ_j/λ should be ≤1 if sub-Poisson
    return dict(
        p=p, n=n, m=m, lam=lam, dens=dens,
        k2=k2, k3=k3, k4=k4,
        r2=k2 / lam if lam else float("nan"),
        r3=k3 / lam if lam else float("nan"),
        r4=k4 / lam if lam else float("nan"),
        F=k2 / lam if lam else float("nan"),
        Nbar=Nbar, pois_max=pois_max,
        Nbar_over_pois=Nbar / pois_max if pois_max else float("nan"),
        subP_k2=k2 <= lam * 1.01,
        subP_k4=k4 <= lam * 1.01,  # κ4_Poisson=λ; sub-Poisson often κ4≪λ or negative excess
    )


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 90)
    print("L4 SURROGATE: fibre cumulants κ_j(G) vs Poisson(λ)=λ")
    print("true-liquid cells (dens≳6) + marginal + one sparse control")
    print("=" * 90)

    CELLS = [
        # true liquid from behavior probe
        (24, 12, 73), (24, 12, 97), (20, 10, 41), (20, 10, 61),
        (32, 8, 97), (32, 8, 193),
        # marginal / crossover
        (24, 12, 241), (20, 10, 101),
        # sparse
        (20, 10, 241),
    ]
    rows = []
    print(f"{'tag':8s} {'(n,m,p)':16s} {'dens':7s} {'λ':8s} "
          f"{'κ2/λ':7s} {'κ3/λ':8s} {'κ4/λ':8s} {'N̄/pois':7s}  flags")
    for n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        r = probe_cell(p, n, m)
        rows.append(r)
        tag = "LIQUID" if r["dens"] >= 6 else ("MARG" if r["dens"] >= 1.5 else "SPARSE")
        flags = []
        if r["r2"] < 1:
            flags.append("F<1")
        if r["k4"] < 0:
            flags.append("κ4<0")
        if r["Nbar_over_pois"] <= 1.05:
            flags.append("N̄≤pois")
        print(f"{tag:8s} ({n:2d},{m:2d},{p:4d})  {r['dens']:7.2f} {r['lam']:8.2f} "
              f"{r['r2']:7.3f} {r['r3']:8.3f} {r['k4']/r['lam']:8.3f} "
              f"{r['Nbar_over_pois']:7.3f}  {','.join(flags) or '—'}")

    liq = [r for r in rows if r["dens"] >= 6]
    print("\nLIQUID SUMMARY")
    if liq:
        print(f"  mean κ2/λ (Fano) = {np.mean([r['r2'] for r in liq]):.3f}")
        print(f"  mean κ3/λ        = {np.mean([r['r3'] for r in liq]):.3f}")
        print(f"  mean κ4/λ        = {np.mean([r['k4']/r['lam'] for r in liq]):.3f}")
        print(f"  mean N̄/poisMax  = {np.mean([r['Nbar_over_pois'] for r in liq]):.3f}")
        print(f"  all F<1? {all(r['r2']<1 for r in liq)}  "
              f"all N̄≤1.05·pois? {all(r['Nbar_over_pois']<=1.05 for r in liq)}")

    print("\nINTERPRETATION")
    print("  L4 wants κ_j(G) ≲ λ (=Poisson) uniformly in p, to depth j~log p.")
    print("  This surrogate only checks j≤4 in-range. Supportive if liquid cells")
    print("  have κ2/λ<1, κ4 small/negative excess, and N̄≤poisMax.")
    print("  Does NOT prove uniformity in p or depth — that is Lemma X.")
    print(f"\nDone in {time.time()-t0:.1f}s")
