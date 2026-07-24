#!/usr/bin/env python3
r"""Criterion (A) Fano census — map F=κ₂/λ vs density; find false liquids.

Exact identity (banked in the companion note):
  sum_z G(z)^2 = p^{-2} sum_{u,v} |A(u,v)|^2,
  A(u,v) = sum_{|S|=m} ψ(u Σ_{a∈S} a + v Σ a²),
  Var_all = p^{-4} sum_{(u,v)≠0} |A|^2,   λ₀=C(n,m)/p²,
  F_all = Var_all/λ₀ = (1/(C p²)) sum_{(u,v)≠0} |A|^2.

This script measures the fibre Fano used in L4 (nonzero syndromes, z=0 removed)
across a grid of (n,m,p), and flags:
  liquid     = dens≥6 and F<1
  false-liq  = dens≥6 and F≥1   ← criterion (A) counterexamples in-range
  marginal   = 1.5≤dens<6
  sparse     = dens<1.5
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


def fano_cell(p: int, n: int, m: int) -> dict:
    H = mu_n(p, n)
    H2 = (H * H) % p
    Cnm = math.comb(n, m)
    C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    hist = np.zeros(p * p, dtype=np.int64)
    np.add.at(hist, (H[C].sum(1) % p) * p + (H2[C].sum(1) % p), 1)
    # fibre L4 convention: drop z=0
    g0 = int(hist[0])
    sites = np.delete(hist, 0).astype(np.float64)
    lam = float(sites.mean())          # (Cnm-g0)/(p²-1)
    var = float(sites.var())
    F = var / lam if lam > 0 else float("nan")
    dens = lam / (2 * math.log(p))
    Nbar = int(sites.max())
    # also all-site Fano for the identity check (incl z=0)
    lam0 = Cnm / (p * p)
    var0 = float(hist.astype(np.float64).var())
    F0 = var0 / lam0 if lam0 > 0 else float("nan")
    return dict(
        p=p, n=n, m=m, Cnm=Cnm, g0=g0,
        lam=lam, F=F, dens=dens, Nbar=Nbar,
        lam0=lam0, F0=F0,
        R=Nbar / lam if lam else float("nan"),
    )


def tag(r):
    if r["dens"] >= 6 and r["F"] < 1:
        return "LIQUID"
    if r["dens"] >= 6 and r["F"] >= 1:
        return "FALSE"
    if r["dens"] >= 1.5:
        return "MARG"
    return "SPARSE"


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 92)
    print("CRITERION (A) FANO CENSUS — liquid vs false-liquid")
    print("=" * 92)

    # designs: 2-power n with m=n/2 or m=n/4; primes with n|p-1; C(n,m)≤3e6
    designs = [(16, 8), (20, 10), (24, 12), (32, 8)]
    cells = []
    for n, m in designs:
        lim = 12_000_000 if n >= 32 else 3_000_000
        if math.comb(n, m) > lim:
            continue
        pmax = 400 if n < 32 else 360  # keep n=32 runtime modest
        for p in range(n + 1, pmax):
            if is_prime(p) and (p - 1) % n == 0:
                cells.append((n, m, p))

    rows = []
    print(f"{'tag':7s} {'(n,m,p)':14s} {'dens':7s} {'F':6s} {'F0':6s} {'R':6s}")
    for n, m, p in cells:
        r = fano_cell(p, n, m)
        rows.append(r)
        print(f"{tag(r):7s} ({n:2d},{m:2d},{p:4d}) {r['dens']:7.2f} {r['F']:6.2f} "
              f"{r['F0']:6.2f} {r['R']:6.2f}")

    liq = [r for r in rows if tag(r) == "LIQUID"]
    false = [r for r in rows if tag(r) == "FALSE"]
    marg = [r for r in rows if tag(r) == "MARG"]
    print("\nSUMMARY")
    print(f"  cells={len(rows)}  LIQUID={len(liq)}  FALSE-liq={len(false)}  MARG={len(marg)}")
    if liq:
        Fs = [r["F"] for r in liq]
        print(f"  LIQUID F: min={min(Fs):.3f} med={np.median(Fs):.3f} max={max(Fs):.3f}")
        print(f"  LIQUID dens: min={min(r['dens'] for r in liq):.2f} "
              f"max={max(r['dens'] for r in liq):.2f}")
    if false:
        print("  FALSE-LIQUID cells (dens≥6, F≥1) — criterion (A) in-range counterexamples:")
        for r in false:
            print(f"    (n={r['n']},m={r['m']},p={r['p']}) dens={r['dens']:.2f} F={r['F']:.2f} "
                  f"R={r['R']:.2f}")
    else:
        print("  FALSE-LIQUID: none in this census window")

    # (A) empirical δ: 1 - max F over liquid
    if liq:
        delta = 1 - max(r["F"] for r in liq)
        print(f"\n  Empirical δ from LIQUID only: 1-max F = {delta:.3f}")
        print("  (If FALSE exists, uniform δ>0 on dens≥6 alone is FALSE.)")

    print(f"\nDone in {time.time()-t0:.1f}s")
