#!/usr/bin/env python3
r"""Dense-band (B) exception certificate.

Enumerate even n∈[12,32], m∈[n/4,n/2], C≤1.2e7, dens≥18:
  - F≥1 count (expect 0)
  - Taylor-(B): |κ₄|/λ ≤ 12(1−F)/θ*²
  - N̄ / poisMax with poisMax = λ + √(2λ log(p²−1))

Exc_B := dens≥18 liquids that fail Taylor-(B).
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


def primes_upto(N: int) -> list[int]:
    sieve = bytearray(b"\x01") * (N + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(N**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * (((N - i * i) // i) + 1)
    return [i for i in range(2, N + 1) if sieve[i]]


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


def mu_n(p: int, n: int) -> np.ndarray:
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return np.array(out, dtype=np.int64)


def p_max_for_dens(C: int, dens_min: float = 18.0) -> int:
    target = C / (2 * dens_min)
    lo, hi = 3, max(4, int(target**0.5) + 2000)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid * math.log(mid) <= target:
            lo = mid
        else:
            hi = mid - 1
    return lo


def analyze(p: int, n: int, m: int) -> dict:
    H = mu_n(p, n)
    H2 = (H * H) % p
    combs = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    s1 = H[combs].sum(1) % p
    s2 = H2[combs].sum(1) % p
    hist = np.zeros((p, p), dtype=np.float64)
    np.add.at(hist, (s1, s2), 1.0)
    flat = hist.ravel().copy()
    flat[0] = 0
    x = np.delete(flat, 0)
    lam = float(x.mean())
    xc = x - lam
    m2 = float(np.mean(xc**2))
    m4 = float(np.mean(xc**4))
    k4 = m4 - 3 * m2 * m2
    F = m2 / lam
    dens = lam / (2 * math.log(p))
    Nz = p * p - 1
    th2 = 2 * math.log(Nz) / lam
    need = 12 * (1 - F) / th2 if F < 1 else float("-inf")
    k4_over = k4 / lam
    holds = F < 1 and abs(k4_over) <= need
    Nbar = float(x.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    return dict(
        p=p,
        n=n,
        m=m,
        dens=dens,
        F=F,
        k4_over=k4_over,
        need=need,
        slack=need - abs(k4_over) if F < 1 else float("nan"),
        holds=holds,
        Nbar=Nbar,
        pois=pois,
        Nbar_pois=Nbar / pois,
    )


def main() -> None:
    CMAX = int(1.2e7)
    dens_min = 18.0
    t0 = time.time()
    cells: list[tuple[int, int, int]] = []
    for n in range(12, 33, 2):
        for m in range(max(1, n // 4), n // 2 + 1):
            C = math.comb(n, m)
            if C > CMAX or C < 100:
                continue
            for p in primes_upto(p_max_for_dens(C, dens_min)):
                if (p - 1) % n == 0 and p > n:
                    dens_approx = (C / (p * p)) / (2 * math.log(p))
                    if dens_approx >= dens_min - 1:
                        cells.append((n, m, p))
    cells = sorted(set(cells), key=lambda t: -math.comb(t[0], t[1]) / (t[2] ** 2 * 2 * math.log(t[2])))
    print(f"candidates≈{len(cells)}  C≤{CMAX} dens≳{dens_min}")
    liquids, fails, falseF = [], [], []
    for n, m, p in cells:
        r = analyze(p, n, m)
        if r["dens"] < dens_min:
            continue
        if r["F"] >= 1:
            falseF.append(r)
            tag = "FALSE"
        elif r["holds"]:
            liquids.append(r)
            tag = "LIQUID"
        else:
            fails.append(r)
            tag = "EXC_B"
        if (n, m, p) == (32, 8, 97):
            tag = "STAR"
        print(
            f"{tag:8s} ({n:2d},{m:2d},{p:4d}) dens={r['dens']:6.1f} F={r['F']:.2f} "
            f"κ4/λ={r['k4_over']:7.1f} need={r['need']:7.1f} "
            f"N̄/pois={r['Nbar_pois']:.3f} B={'Y' if r['holds'] else 'N'}"
        )
    print("\nCERTIFICATE")
    print(f"  dens≥{dens_min} & F<1: {len(liquids)+len(fails)}")
    print(f"  Taylor-(B) OK: {len(liquids)}")
    print(f"  Exc_B (Taylor-(B) fail): {[(r['n'],r['m'],r['p']) for r in fails]}")
    for r in fails:
        print(f"    N̄/poisMax={r['Nbar_pois']:.3f}  (need ≤1 for max certificate)")
    print(f"  F≥1 at dens≥{dens_min}: {len(falseF)}")
    print(f"Done in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
