#!/usr/bin/env python3
r"""Criterion (A1) — quadratic-axis mass Q via Parseval on Σa² fibres.

A(0,v) = Σ_{|S|=m} ψ(v q(S)),  q(S)=Σ_{a∈S} a².
Parseval on F_p:
  Σ_v |A(0,v)|² = p Σ_k r(k)²,   r(k)=#{S: q(S)=k},
  Σ_{v≠0} |A|² = p Σ_k r(k)² − C².

Define
  Q = (1/(C p²)) Σ_{v≠0} |A(0,v)|² = Σ_k r(k)² /(C p) − C/p².

Uniform r(k)=C/p ⇒ Q=0. Excess Q is exactly the collision mass of the 1D
quadratic fibre field r. Full Fano F₀ = Q + M (M = mixed u≠0 mass).

This script measures Q, M, F₀ on liquid vs false-liquid cells and checks the
identity numerically.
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
    C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    Cnm = len(C)
    s1 = H[C].sum(1) % p
    s2 = H2[C].sum(1) % p
    # 2D hist and 1D quadratic hist
    hist2 = np.zeros((p, p), dtype=np.float64)
    np.add.at(hist2, (s1, s2), 1.0)
    r = np.zeros(p, dtype=np.float64)
    np.add.at(r, s2, 1.0)  # r(k) = #{S: Σa²=k}

    # FFT full A
    A = np.fft.fft2(hist2)
    mag2 = np.abs(A) ** 2
    triv = mag2[0, 0]
    axis_v = mag2[0, 1:].sum()          # u=0, v≠0
    axis_u = mag2[1:, 0].sum()          # u≠0, v=0
    mixed = mag2[1:, 1:].sum()
    total_nt = mag2.sum() - triv

    Q = axis_v / (Cnm * p * p)
    U = axis_u / (Cnm * p * p)
    M = mixed / (Cnm * p * p)
    F0 = total_nt / (Cnm * p * p)

    # Parseval identity for Q
    sum_r2 = float((r ** 2).sum())
    Q_from_r = sum_r2 / (Cnm * p) - Cnm / (p * p)
    # 1D Fano of r
    lam_r = Cnm / p
    var_r = float(r.var())  # population over p bins
    F_r = var_r / lam_r if lam_r else float("nan")
    # relation: sum r² = p*var_r + p*lam_r² = p var_r + C²/p
    # Q = (p var_r + C²/p)/(C p) - C/p² = var_r/(C) + C/p² - C/p² = var_r/C
    # Wait: Var as mean of squares minus square mean:
    # r.var() = (sum r²)/p - lam_r² ⇒ sum r² = p var_r + p lam_r² = p var_r + C²/p
    # Q = sum_r²/(C p) - C/p² = var_r/C + C/(p²) - C/p² = var_r / C
    Q_simple = var_r / Cnm

    dens = (Cnm / (p * p)) / (2 * math.log(p))  # approx λ₀ dens
    # fibre dens (nonzero 2D) closer to L4:
    flat = hist2.ravel().copy()
    flat[0] = 0
    sites = np.delete(flat, 0)
    dens_f = float(sites.mean()) / (2 * math.log(p))
    F_f = float(sites.var()) / float(sites.mean())

    return dict(
        p=p, n=n, m=m, Cnm=Cnm,
        Q=Q, U=U, M=M, F0=F0,
        Q_from_r=Q_from_r, Q_simple=Q_simple, F_r=F_r,
        dens=dens_f, F_f=F_f,
        Nbar_r=int(r.max()),
        axis_v_frac=float(axis_v / total_nt) if total_nt else 0.0,
        ident_err=abs(Q - Q_from_r) + abs(Q - Q_simple),
    )


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 92)
    print("CRITERION (A1): Q = Var(r)/C  where r(k)=#{S: Σa²=k}")
    print("=" * 92)

    CELLS = [
        # false liquids
        (24, 12, 193), (32, 8, 353),
        # liquids dens≥10
        (24, 12, 73), (24, 12, 97), (20, 10, 41), (20, 10, 61),
        (32, 8, 97), (32, 8, 193), (32, 8, 257),
        # edge dens 6-8 liquid
        # (already have 61)
    ]

    print(f"{'tag':7s} {'(n,m,p)':14s} {'dens':6s} {'F':5s} {'Q':7s} {'U':7s} {'M':7s} "
          f"{'Q/F0':6s} {'F_r':6s} {'err':8s}")
    rows = []
    for n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        r = analyze(p, n, m)
        rows.append(r)
        tag = "FALSE" if (r["dens"] >= 6 and r["F_f"] >= 1) else (
            "LIQUID" if r["dens"] >= 6 else "LOW")
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['dens']:6.2f} {r['F_f']:5.2f} "
              f"{r['Q']:7.3f} {r['U']:7.3f} {r['M']:7.3f} "
              f"{r['Q']/r['F0'] if r['F0'] else 0:6.2f} {r['F_r']:6.2f} "
              f"{r['ident_err']:8.1e}")

    print("\nIDENTITIES")
    print("  Q = (1/(C p²)) Σ_{v≠0}|A(0,v)|² = Var(r)/C = Σ r(k)²/(C p) − C/p²")
    print("  checked err column (should be ~0)")

    false = [r for r in rows if r["dens"] >= 6 and r["F_f"] >= 1]
    liq = [r for r in rows if r["dens"] >= 10 and r["F_f"] < 1]
    print("\nVERDICT")
    if false and liq:
        print(f"  FALSE mean Q={np.mean([r['Q'] for r in false]):.3f}  "
              f"Q/F0={np.mean([r['Q']/r['F0'] for r in false]):.2f}")
        print(f"  LIQUID dens≥10 mean Q={np.mean([r['Q'] for r in liq]):.3f}  "
              f"Q/F0={np.mean([r['Q']/r['F0'] for r in liq]):.2f}")
        print(f"  FALSE mean F_r={np.mean([r['F_r'] for r in false]):.2f}  "
              f"LIQUID mean F_r={np.mean([r['F_r'] for r in liq]):.2f}")
        print("  (A1) target: bound Var(r)/C = Q uniformly for dens≥10.")
    print(f"\nDone in {time.time()-t0:.1f}s")
