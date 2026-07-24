#!/usr/bin/env python3
r"""Finite dens≥10 census for prize-range (A).

For fixed (n,m), dens=C/(p²·2log p)≥10 forces p ≲ O(√C) — finitely many
primes with n|(p−1). This script enumerates them for even n≤32 and reports
F,Q,M,U and whether F≤0.76 (empirical (A) floor).

Strategic point: asymptotic (A1)/Weil chase is the wrong tool for closing (A)
in the prize range; the dens≥10 band is a finite checklist.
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
    if N < 2:
        return []
    sieve = bytearray(b"\x01") * (N + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * (((N - i * i) // i) + 1)
    return [i for i in range(2, N + 1) if sieve[i]]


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


def p_max_for_dens(C: int, dens_min: float = 10.0) -> int:
    target = C / (2 * dens_min)
    lo, hi = 3, max(4, int(target ** 0.5) + 2000)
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
    C = len(combs)
    s1 = H[combs].sum(1) % p
    s2 = H2[combs].sum(1) % p
    hist = np.zeros((p, p), dtype=np.float64)
    np.add.at(hist, (s1, s2), 1.0)
    A = np.fft.fft2(hist)
    mag2 = np.abs(A) ** 2
    triv = mag2[0, 0]
    Q = float(mag2[0, 1:].sum()) / (C * p * p)
    U = float(mag2[1:, 0].sum()) / (C * p * p)
    M = float(mag2[1:, 1:].sum()) / (C * p * p)
    F0 = float(mag2.sum() - triv) / (C * p * p)
    flat = hist.ravel().copy()
    flat[0] = 0
    sites = np.delete(flat, 0)
    dens = float(sites.mean()) / (2 * math.log(p))
    F_f = float(sites.var()) / float(sites.mean())
    return dict(
        p=p, n=n, m=m, C=C, dens=dens, F_f=F_f, F0=F0, Q=Q, U=U, M=M,
        Nbar=int(sites.max()),
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 100)
    print("FINITE dens≥10 census — prize even n≤32")
    print("=" * 100)

    # candidate (n,m): even n, m≤n/2, C small enough to enumerate
    MAX_C = 12_000_000
    pairs = []
    for n in range(8, 33, 2):
        for m in range(1, n // 2 + 1):
            C = math.comb(n, m)
            if C < 1000 or C > MAX_C:
                continue
            pm = p_max_for_dens(C, 10)
            if pm < n + 1:
                continue
            pairs.append((n, m, C, pm))

    print(f"# candidate (n,m) with C≤{MAX_C} and possible dens≥10: {len(pairs)}")
    for n, m, C, pm in pairs:
        print(f"  ({n},{m}) C={C} p_max~{pm}")
    rows = []
    for n, m, C, pm in pairs:
        primes = [p for p in primes_upto(pm + 50) if (p - 1) % n == 0]
        hits = []
        for p in primes:
            dens_approx = (C / (p * p)) / (2 * math.log(p))
            if dens_approx < 9:  # cheap prefilter
                continue
            # full dens uses fibre mean ≈ C/p²
            if dens_approx < 10 and dens_approx < 9.5:
                continue
            r = analyze(p, n, m)
            if r["dens"] >= 10:
                hits.append(r)
                rows.append(r)
        if hits:
            print(f"\n(n,m)=({n},{m}) C={C}  dens≥10 primes: {[h['p'] for h in hits]}")
            for h in hits:
                tag = "OK" if h["F_f"] < 1 and h["F0"] <= 0.76 else (
                    "FANO⋆" if h["F_f"] < 1 else "FAIL")
                print(f"  p={h['p']:4d} dens={h['dens']:6.1f} F={h['F_f']:5.2f} "
                      f"F0={h['F0']:5.2f} Q={h['Q']:5.2f} M={h['M']:5.2f} "
                      f"N̄={h['Nbar']:5d} {tag}")

    print("\n" + "=" * 100)
    print("SUMMARY")
    ok = [r for r in rows if r["F_f"] < 1 and r["F0"] <= 0.76]
    soft = [r for r in rows if r["F_f"] < 1 and r["F0"] > 0.76]
    bad = [r for r in rows if r["F_f"] >= 1]
    print(f"  total dens≥10 cells: {len(rows)}")
    print(f"  F<1 and F0≤0.76: {len(ok)}")
    print(f"  F<1 but F0>0.76 (soft): {len(soft)}  {[ (r['n'],r['m'],r['p']) for r in soft]}")
    print(f"  F≥1 (false liquid at dens≥10): {len(bad)}  {[ (r['n'],r['m'],r['p']) for r in bad]}")
    print(f"\nDone in {time.time()-t0:.1f}s")
