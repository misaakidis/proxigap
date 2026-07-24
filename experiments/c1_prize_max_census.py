#!/usr/bin/env python3
r"""Prize-range C1 max census — full enumerable band dens≥6.

For even n∈[12,32], m∈[n/4,n/2], C≤1.2e7, primes p with n|(p−1), dens≥6:
report F, Taylor-(B), N̄/poisMax. No skips.

Output: Exc_max := cells with N̄ > poisMax, and whether the predicate
F<1 separates them (i.e. F<1 ⇒ N̄≤poisMax, with explicit exceptions).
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
    hist = np.zeros((p, p), dtype=np.float64)
    # chunked to bound memory on large C
    CH = 2_000_000
    buf1, buf2 = [], []
    cnt = 0
    for S in itertools.combinations(range(n), m):
        s1 = 0
        s2 = 0
        for i in S:
            s1 += H[i]
            s2 += H2[i]
        buf1.append(s1 % p)
        buf2.append(s2 % p)
        cnt += 1
        if cnt % CH == 0:
            np.add.at(hist, (np.array(buf1), np.array(buf2)), 1.0)
            buf1, buf2 = [], []
    if buf1:
        np.add.at(hist, (np.array(buf1), np.array(buf2)), 1.0)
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
    holdsB = F < 1 and abs(k4 / lam) <= need
    Nbar = float(x.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    return dict(
        n=n, m=m, p=p, dens=dens, F=F, k4_over=k4 / lam,
        holdsB=holdsB, Nbar=Nbar, pois=pois, Nbar_pois=Nbar / pois,
    )


def main() -> None:
    CMAX = int(1.2e7)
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
                if (C / (p * p)) / (2 * math.log(p)) >= 5.5:
                    cells.append((n, m, p))
    cells = sorted(set(cells))
    print(f"candidates dens≳6: {len(cells)}")
    rows = []
    for n, m, p in cells:
        t1 = time.time()
        r = analyze(p, n, m)
        if r["dens"] < 6:
            continue
        rows.append(r)
        tag = "FALSE" if r["F"] >= 1 else ("SOFT_B" if not r["holdsB"] else "OK")
        cond = ">" if r["Nbar_pois"] > 1 else " "
        print(
            f"{tag:6s} ({n:2d},{m:2d},{p:4d}) dens={r['dens']:6.1f} F={r['F']:5.2f} "
            f"κ4/λ={r['k4_over']:8.1f} N̄/pois={r['Nbar_pois']:.3f}{cond} "
            f"[{time.time()-t1:.0f}s]",
            flush=True,
        )
    print("\n" + "=" * 70)
    print("PRIZE-RANGE MAX CERTIFICATE (dens≥6, C≤1.2e7, even n∈[12,32])")
    cond_cells = [r for r in rows if r["Nbar_pois"] > 1]
    fano_ok = [r for r in rows if r["F"] < 1]
    fano_ok_cond = [r for r in fano_ok if r["Nbar_pois"] > 1]
    print(f"  total cells: {len(rows)}")
    print(f"  Exc_max (N̄>poisMax): {len(cond_cells)}")
    for r in sorted(cond_cells, key=lambda z: -z["Nbar_pois"]):
        print(
            f"    ({r['n']},{r['m']},{r['p']}) dens={r['dens']:.1f} F={r['F']:.2f} "
            f"N̄/pois={r['Nbar_pois']:.3f} {'F<1!' if r['F']<1 else ''}"
        )
    print(f"  F<1 cells: {len(fano_ok)}; of those N̄>poisMax: {len(fano_ok_cond)}")
    print(f"  predicate 'F<1 ⇒ max OK' exceptions: "
          f"{[(r['n'],r['m'],r['p']) for r in fano_ok_cond]}")
    softB = [r for r in fano_ok if not r["holdsB"]]
    print(f"  SOFT_B (F<1, ¬Taylor-B): {[(r['n'],r['m'],r['p']) for r in softB]}")
    print(f"Done in {time.time()-t0:.0f}s")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
