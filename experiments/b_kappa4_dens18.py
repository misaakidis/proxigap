#!/usr/bin/env python3
r"""(B) probe on dens≥18 liquids — κ₄ vs headroom after floor raise.

After strategic review: dens≥18 has 0 F≥1 fails in enumerable census.
Live L4 obstruction is (B)/κ₄, especially ⋆(32,8,97).

For each dens≥18 liquid cell: F, δ=1−F, λ, κ₄/λ, θ*²≈2log(p²)/λ,
Taylor remainder proxy T=|κ₄|θ*²/(24λ) vs headroom H=δ/2
(normalized so need T≲H for Taylor-(B) at θ*).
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


def fibre_cumulants(p: int, n: int, m: int):
    H = mu_n(p, n)
    H2 = (H * H) % p
    combs = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    C = len(combs)
    s1 = H[combs].sum(1) % p
    s2 = H2[combs].sum(1) % p
    hist = np.zeros((p, p), dtype=np.float64)
    np.add.at(hist, (s1, s2), 1.0)
    flat = hist.ravel().copy()
    flat[0] = 0
    x = np.delete(flat, 0)
    lam = float(x.mean())
    # central moments
    xc = x - lam
    m2 = float(np.mean(xc ** 2))
    m3 = float(np.mean(xc ** 3))
    m4 = float(np.mean(xc ** 4))
    # cumulants
    k2 = m2
    k3 = m3
    k4 = m4 - 3 * m2 ** 2
    F = k2 / lam
    dens = lam / (2 * math.log(p))
    Nz = p * p - 1
    theta2 = 2 * math.log(Nz) / lam
    delta = 1.0 - F
    head = delta / 2.0  # of θ²λ factor cancelled: compare κ₄/(24λ) vs δ/2
    # need |κ₄| θ² / (24 λ) ≤ δ/2  i.e. |κ₄|/λ ≤ 12 δ / θ²
    need_k4 = 12.0 * delta / theta2 if theta2 > 0 else float("inf")
    ratio = abs(k4) / lam
    return dict(
        p=p, n=n, m=m, C=C, dens=dens, lam=lam, F=F, delta=delta,
        k3_over=k3 / lam, k4_over=ratio, theta2=theta2,
        need_k4=need_k4, slack=need_k4 - ratio,
        Nbar=int(x.max()),
        holds_taylor=ratio <= need_k4 and F < 1,
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 100)
    print("(B) κ₄ vs headroom on dens≥18 liquids (+ known ⋆ and boundary)")
    print("=" * 100)

    # dens≥18 liquids from census + ⋆ + a few near-floor
    CELLS = [
        # prior core
        (24, 12, 73), (24, 12, 97), (20, 10, 41),
        (32, 8, 97), (32, 8, 193),  # ⋆ and liquid; 257 dens=14.3 <18
        (24, 8, 73), (24, 9, 73), (24, 10, 73), (24, 11, 73),
        (22, 9, 23), (22, 10, 23), (22, 11, 23),
        (26, 10, 53), (26, 11, 53), (28, 8, 29), (28, 8, 113),
        (30, 7, 31), (30, 8, 31), (30, 8, 61),
        # new false at dens 12–17 — expect F>1, skip Taylor
        (28, 9, 197), (30, 8, 211),
        # below new floor but was "liquid" under dens≥10
        (32, 8, 257),
    ]

    print(f"{'tag':7s} {'(n,m,p)':14s} {'dens':6s} {'F':5s} {'κ4/λ':8s} "
          f"{'need':8s} {'slack':8s} {'θ*²':6s} {'B?':3s}")

    rows = []
    for n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        print(f"# ({n},{m},{p})...", flush=True)
        t1 = time.time()
        r = fibre_cumulants(p, n, m)
        rows.append(r)
        if r["F"] >= 1:
            tag = "FALSE"
        elif r["dens"] >= 18 and r["holds_taylor"]:
            tag = "LIQUID"
        elif r["dens"] >= 18:
            tag = "LIQ⋆" if not r["holds_taylor"] else "LIQUID"
        else:
            tag = "LOWdns"
        if (n, m, p) == (32, 8, 97):
            tag = "STAR"
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['dens']:6.1f} {r['F']:5.2f} "
              f"{r['k4_over']:8.1f} {r['need_k4']:8.1f} {r['slack']:8.1f} "
              f"{r['theta2']:6.3f} {'Y' if r['holds_taylor'] else 'N':3s}  "
              f"[{time.time()-t1:.1f}s]")

    print("\nNOTES")
    print("  need = 12(1−F)/θ*² = max |κ₄|/λ for Taylor-(B) at θ*.")
    print("  slack = need − |κ₄|/λ; positive ⇒ Taylor-(B) holds.")
    print("  dens floor 18 from expanded finite census (a1_strategic_review.md).")

    dens18 = [r for r in rows if r["dens"] >= 18 and r["F"] < 1]
    ok = [r for r in dens18 if r["holds_taylor"]]
    bad = [r for r in dens18 if not r["holds_taylor"]]
    print("\nVERDICT")
    print(f"  dens≥18 & F<1: {len(dens18)}; Taylor-(B) OK {len(ok)}; fail {len(bad)}")
    for r in bad:
        print(f"  FAIL (B): ({r['n']},{r['m']},{r['p']}) dens={r['dens']:.1f} "
              f"F={r['F']:.2f} κ4/λ={r['k4_over']:.1f} need={r['need_k4']:.1f}")

    print(f"\nDone in {time.time()-t0:.1f}s")
