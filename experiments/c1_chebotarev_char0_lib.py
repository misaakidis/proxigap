"""Shared helpers for char-0 Chebotarev probes."""
from __future__ import annotations

import math
from collections import Counter


def units(n: int) -> list[int]:
    return [c for c in range(n) if math.gcd(c, n) == 1]


def fD_of(ms: tuple[int, ...], ms2: tuple[int, ...]) -> dict[int, int]:
    f: dict[int, int] = {}
    for e in ms:
        f[e] = f.get(e, 0) + 1
    for e in ms2:
        f[e] = f.get(e, 0) - 1
    return {e: a for e, a in f.items() if a}


def double_exponents(fD: dict[int, int], n: int) -> dict[int, int]:
    g: dict[int, int] = {}
    for e, a in fD.items():
        ee = (2 * e) % n
        g[ee] = g.get(ee, 0) + a
    return {e: a for e, a in g.items() if a}


def orbit_rep_pair(ms: tuple[int, ...], ms2: tuple[int, ...], n: int) -> frozenset:
    best = None
    for c in units(n):
        a = tuple(sorted((c * x) % n for x in ms))
        b = tuple(sorted((c * x) % n for x in ms2))
        key = frozenset((a, b))
        if best is None or sorted(key) < sorted(best):
            best = key
    assert best is not None
    return best


def factor_int(m: int) -> str:
    m = abs(m)
    if m == 0:
        return "0"
    fac: list[int] = []
    while m % 2 == 0:
        fac.append(2)
        m //= 2
    d = 3
    while d * d <= m:
        while m % d == 0:
            fac.append(d)
            m //= d
        d += 2
    if m > 1:
        fac.append(m)
    ctr = Counter(fac)
    return "*".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(ctr.items()))
