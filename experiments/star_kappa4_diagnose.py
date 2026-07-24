#!/usr/bin/env python3
r"""Diagnose ★(32,8,97) κ₄ — spike-driven or bulk?

Compares ★ to dens≥18 controls. Asks:
  1. Is κ₄ dominated by a few macroscopic occupation spikes?
  2. Where do the heaviest syndromes sit (near 0 / axis / bulk)?
  3. Leave-top-k: κ₄ after zeroing the k heaviest nonzero sites.
  4. N̄/λ, N̄ vs Poisson-max baseline, top-mass share of Σ(G−λ)⁴.

If top spikes explain κ₄, ★ is Exc-like condensation for (B), not a bulk
failure of windowed L4.
"""
from __future__ import annotations

import itertools
import math
import sys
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


def occupation_hist(p: int, n: int, m: int) -> np.ndarray:
    H = mu_n(p, n)
    H2 = (H * H) % p
    C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    s1 = H[C].sum(1) % p
    s2 = H2[C].sum(1) % p
    hist = np.zeros((p, p), dtype=np.float64)
    np.add.at(hist, (s1, s2), 1.0)
    return hist


def cumulants(x: np.ndarray):
    lam = float(x.mean())
    xc = x - lam
    m2 = float(np.mean(xc ** 2))
    m3 = float(np.mean(xc ** 3))
    m4 = float(np.mean(xc ** 4))
    k2, k3, k4 = m2, m3, m4 - 3 * m2 ** 2
    return dict(lam=lam, F=k2 / lam, k3=k3 / lam, k4=k4 / lam, m4=m4)


def analyze(p: int, n: int, m: int, top_report: int = 8):
    hist = occupation_hist(p, n, m)
    # nonzero fibre
    flat = hist.ravel().copy()
    g0 = flat[0]
    flat[0] = 0
    idx = np.arange(p * p)
    mask = idx != 0
    sites = flat[mask]
    ids = idx[mask]
    cum = cumulants(sites)
    dens = cum["lam"] / (2 * math.log(p))
    Nz = p * p - 1
    pois_max = cum["lam"] + math.sqrt(2 * cum["lam"] * math.log(Nz))
    Nbar = float(sites.max())

    # top spikes
    order = np.argsort(-sites)
    tops = []
    xc = sites - cum["lam"]
    fourth = xc ** 4
    total4 = float(fourth.sum())
    cum4 = 0.0
    for rank, j in enumerate(order[:top_report]):
        g = float(sites[j])
        z = int(ids[j])
        s1, s2 = divmod(z, p) if False else (z // p, z % p)
        # hist indexed (s1,s2) with flat = s1*p+s2
        s1, s2 = z // p, z % p
        share4 = float(fourth[j] / total4) if total4 else 0.0
        cum4 += share4
        tops.append(dict(
            rank=rank, s1=s1, s2=s2, G=g, excess=g - cum["lam"],
            share4=share4, cum4=cum4,
            on_axis=(s1 == 0 or s2 == 0),
            near0=(min(s1, p - s1) + min(s2, p - s2)) <= 2,
        ))

    # leave-top-k κ₄
    leave = []
    for k in [0, 1, 2, 4, 8, 16, 32]:
        y = sites.copy()
        if k:
            y[order[:k]] = cum["lam"]  # neutralize to mean (remove spike excess)
        c2 = cumulants(y)
        leave.append(dict(k=k, k4=c2["k4"], F=c2["F"], Nbar=float(y.max())))

    # m4 contribution: how many sites for 50%/90% of Σ(G−λ)⁴
    shares = fourth[order] / total4 if total4 else fourth
    csum = np.cumsum(shares)
    n50 = int(np.searchsorted(csum, 0.50) + 1)
    n90 = int(np.searchsorted(csum, 0.90) + 1)

    return dict(
        p=p, n=n, m=m, dens=dens, g0=g0, **cum,
        Nbar=Nbar, pois_max=pois_max, R=Nbar / cum["lam"],
        Nbar_over_pois=Nbar / pois_max,
        tops=tops, leave=leave, n50=n50, n90=n90, Nz=Nz,
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 96)
    print("★(32,8,97) κ₄ diagnosis vs dens≥18 controls")
    print("=" * 96)

    CELLS = [
        ("STAR", 32, 8, 97),
        ("LIQ", 32, 8, 193),
        ("LIQ", 24, 12, 73),
        ("LIQ", 24, 12, 97),
        ("LIQ", 28, 8, 113),
        ("LOWdns", 32, 8, 257),
    ]

    rows = []
    for tag, n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        print(f"\n# {tag} ({n},{m},{p})...", flush=True)
        t1 = time.time()
        r = analyze(p, n, m)
        r["tag"] = tag
        rows.append(r)
        print(f"  dens={r['dens']:.1f} λ={r['lam']:.1f} F={r['F']:.3f} κ4/λ={r['k4']:.1f} "
              f"N̄={r['Nbar']:.0f} poisMax={r['pois_max']:.1f} N̄/pois={r['Nbar_over_pois']:.2f} "
              f"R=N̄/λ={r['R']:.2f}")
        print(f"  m4 concentration: top sites for 50%={r['n50']}, for 90%={r['n90']} "
              f"(of {r['Nz']} nonzero)")
        print(f"  top spikes (s1,s2) G  share4  cum4  axis? near0?")
        for t in r["tops"][:6]:
            print(f"    ({t['s1']:3d},{t['s2']:3d}) {t['G']:7.1f}  {t['share4']:6.3f}  "
                  f"{t['cum4']:6.3f}  {t['on_axis']!s:5s}  {t['near0']!s}")
        print(f"  leave-top-k → κ4/λ: " +
              ", ".join(f"k={L['k']}:{L['k4']:.1f}" for L in r["leave"]))
        print(f"  [{time.time()-t1:.1f}s]")

    print("\nVERDICT")
    star = next(r for r in rows if r["tag"] == "STAR")
    liqs = [r for r in rows if r["tag"] == "LIQ"]
    print(f"  ★ m4 top50% needs {star['n50']} sites; liquids: "
          f"{[r['n50'] for r in liqs]}")
    print(f"  ★ N̄/poisMax={star['Nbar_over_pois']:.2f}; liquids: "
          f"{[round(r['Nbar_over_pois'],2) for r in liqs]}")
    # spike-driven if removing ≤8 tops kills most of κ4
    k4_0 = star["leave"][0]["k4"]
    k4_8 = next(L["k4"] for L in star["leave"] if L["k"] == 8)
    print(f"  ★ κ4/λ: full={k4_0:.1f}, after neutralize top-8={k4_8:.1f} "
          f"(frac left={k4_8/k4_0 if k4_0 else float('nan'):.3f})")
    if star["n50"] <= 16 or (k4_8 / k4_0 if k4_0 else 1) < 0.25:
        print("  → κ₄ looks SPIKE-DRIVEN (Exc-like condensation candidate).")
    else:
        print("  → κ₄ looks BULK-heavy (genuine (B) analytic debt).")

    print(f"\nDone in {time.time()-t0:.1f}s")
