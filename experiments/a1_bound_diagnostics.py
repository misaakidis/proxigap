#!/usr/bin/env python3
r"""(A1) bound diagnostics — |A(0,v)| sizes and pair form of Var(r).

Var(r) = C·Q = (1/p) Σ_{v≠0} |A(0,v)|² / p   [from Parseval]
       = (1/p) Σ_k r(k)² − (C/p)²
       = (1/p) #{(S,T): q(S)=q(T)} − (C/p)²
       = (C/p) + (1/p) #{S≠T: q(S)=q(T)} − (C/p)².

Correct target is (A1★): Q ≤ (1−δ)−M−U, not Q≤1/2. See a1_headroom_budget.py.

This script reports, on liquid vs false cells:
  - max_v |A(0,v)| / √(C p)   (normalized Weil-style)
  - true RMS = √(mean |A|²/(C p)) ≈ √Q   (use this, not L¹ meanW)
  - L¹ meanW (legacy; optimistic)
  - pair collision rate κ = #{S≠T: q equal} / C²
  - implied Q from pairs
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


def analyze(p, n, m):
    H = mu_n(p, n)
    H2 = (H * H) % p
    combs = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    C = len(combs)
    q = H2[combs].sum(1) % p  # quadratic sums
    r = np.bincount(q, minlength=p).astype(np.float64)
    # A(0,v) via 1D FFT of r
    A = np.fft.fft(r)
    mag = np.abs(A)
    mag2 = mag ** 2
    # nontrivial
    mag2_nt = mag2.copy()
    mag2_nt[0] = 0
    # Weil-normalized: |A|/√(C p)
    weil = mag[1:] / math.sqrt(C * p)
    rms = float(np.sqrt((mag[1:] ** 2).mean() / (C * p)))
    # pairs
    sum_r2 = float((r ** 2).sum())
    off = sum_r2 - C
    kappa = off / (C * C)  # ordered pairs S≠T with equal q, / C²
    Q = float(r.var()) / C
    dens = (C / (p * p)) / (2 * math.log(p))
    return dict(
        p=p, n=n, m=m, C=C, dens=dens, Q=Q,
        max_weil=float(weil.max()),
        med_weil=float(np.median(weil)),
        mean_weil=float(weil.mean()),  # L¹ — not RMS
        rms=rms,
        p90_weil=float(np.quantile(weil, 0.90)),
        kappa=kappa,
        off_pairs=off,
        Q_from_pairs=(off / p + C / p - (C / p) ** 2) / C,
    )


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 92)
    print("(A1) |A(0,v)|/√(Cp) AND PAIR COLLISION RATE")
    print("=" * 92)

    CELLS = [
        (24, 12, 193), (32, 8, 353),  # false
        (24, 12, 73), (24, 12, 97), (20, 10, 41), (20, 10, 61),
        (32, 8, 97), (32, 8, 193), (32, 8, 257),
        (16, 8, 17),
    ]

    print(f"{'tag':7s} {'(n,m,p)':14s} {'dens':6s} {'Q':6s} {'maxW':6s} "
          f"{'RMS':6s} {'L1':6s} {'κ·p':7s}")
    rows = []
    for n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        r = analyze(p, n, m)
        r["dens"] = (r["C"] / (p * p)) / (2 * math.log(p))
        rows.append(r)
        if (n, m, p) in [(24, 12, 193), (32, 8, 353)]:
            tag = "FALSE"
        elif r["dens"] >= 10:
            tag = "LIQUID"
        else:
            tag = "EDGE"
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['dens']:6.2f} {r['Q']:6.3f} "
              f"{r['max_weil']:6.2f} {r['rms']:6.2f} {r['mean_weil']:6.2f} "
              f"{r['kappa']*p:7.3f}")

    print("\nNOTES")
    print("  maxW = max |A|/√(Cp); RMS=√(mean|A|²/(Cp))≈√Q; L1=mean|A|/√(Cp) (not RMS).")
    print("  κ·p = p·#{S≠T:q(S)=q(T)}/C² ; →1 under independent-uniform null (heuristic).")
    print("  Goalpost is (A1★) Q≤(1−δ)−M−U — see a1_headroom_budget.py — not Q≤1/2.")
    liq = [r for r in rows if r["dens"] >= 10]
    false = [r for r in rows if (r["n"], r["m"], r["p"]) in [(24, 12, 193), (32, 8, 353)]]
    if liq:
        print(f"\n  LIQUID dens≥10: maxW∈[{min(r['max_weil'] for r in liq):.2f},"
              f"{max(r['max_weil'] for r in liq):.2f}]  "
              f"RMS∈[{min(r['rms'] for r in liq):.2f},{max(r['rms'] for r in liq):.2f}]  "
              f"κp∈[{min(r['kappa']*r['p'] for r in liq):.2f},"
              f"{max(r['kappa']*r['p'] for r in liq):.2f}]")
    if false:
        print(f"  FALSE: maxW∈[{min(r['max_weil'] for r in false):.2f},"
              f"{max(r['max_weil'] for r in false):.2f}]  "
              f"RMS∈[{min(r['rms'] for r in false):.2f},{max(r['rms'] for r in false):.2f}]  "
              f"κp∈[{min(r['kappa']*r['p'] for r in false):.2f},"
              f"{max(r['kappa']*r['p'] for r in false):.2f}]")

    print(f"\nDone in {time.time()-t0:.1f}s")
