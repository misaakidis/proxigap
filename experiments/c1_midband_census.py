#!/usr/bin/env python3
r"""Mid-band dens∈[6,18) census — Fano, Taylor-(B), N̄/poisMax.

Complements dense-band Exc_B certificate: here condensation (N̄>poisMax) occurs.
"""
from __future__ import annotations

import itertools
import math
import sys
import time

import numpy as np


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


def p_max_for_dens(C: int, dens_min: float) -> int:
    target = C / (2 * dens_min)
    lo, hi = 3, max(4, int(target**0.5) + 5000)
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
    hist = np.zeros((p, p), dtype=np.float64)
    np.add.at(hist, (H[combs].sum(1) % p, H2[combs].sum(1) % p), 1.0)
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
    need = 12 * (1 - F) / (2 * math.log(Nz) / lam) if F < 1 else float("nan")
    holds = F < 1 and abs(k4 / lam) <= need
    Nbar = float(x.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    return dict(
        n=n, m=m, p=p, dens=dens, F=F, k4_over=k4 / lam, need=need,
        holds=holds, Nbar=Nbar, pois=pois, Nbar_pois=Nbar / pois,
    )


def main() -> None:
    CMAX = int(1.2e7)
    extra = [(32, 8, 257), (32, 8, 353), (30, 8, 211)]
    t0 = time.time()
    cells: list[tuple[int, int, int]] = []
    for n in range(12, 33, 2):
        for m in range(max(1, n // 4), n // 2 + 1):
            C = math.comb(n, m)
            if C > CMAX or C < 100:
                continue
            for p in primes_upto(p_max_for_dens(C, 6)):
                if p <= n or (p - 1) % n:
                    continue
                dens_a = (C / (p * p)) / (2 * math.log(p))
                if 5.5 <= dens_a < 18.5:
                    cells.append((n, m, p))
    cells = sorted(set(cells) | set(extra))
    falseF, softB, ok, cond = [], [], [], []
    for n, m, p in cells:
        dens_a = (math.comb(n, m) / (p * p)) / (2 * math.log(p))
        if dens_a < 6 or dens_a >= 18:
            if (n, m, p) not in extra:
                continue
        r = analyze(p, n, m)
        if not (6 <= r["dens"] < 18):
            continue
        if r["F"] >= 1:
            falseF.append(r)
            tag = "FALSE"
        elif not r["holds"]:
            softB.append(r)
            tag = "SOFT_B"
        else:
            ok.append(r)
            tag = "OK"
        if r["Nbar_pois"] > 1:
            cond.append(r)
        print(
            f"{tag:7s} ({n:2d},{m:2d},{p:4d}) dens={r['dens']:5.1f} F={r['F']:5.2f} "
            f"N̄/pois={r['Nbar_pois']:.3f}"
        )
    print("\nCONDENSATION N̄>poisMax:")
    for r in sorted(cond, key=lambda z: -z["Nbar_pois"]):
        print(
            f"  ({r['n']},{r['m']},{r['p']}) dens={r['dens']:.1f} F={r['F']:.2f} "
            f"N̄/pois={r['Nbar_pois']:.3f}"
        )
    print(
        f"\nOK={len(ok)} FALSE={len(falseF)} SOFT_B={len(softB)} "
        f"condense={len(cond)}  [{time.time()-t0:.1f}s]"
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
