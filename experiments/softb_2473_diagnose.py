#!/usr/bin/env python3
r"""SOFT_B (24,7,73) vs controls — M-heavy off-axis μ_n-orbit max.

Checks: Fano split Q/U/M, whether max sites = one scaling orbit,
on-axis vs off-axis, N̄/poisMax.
"""
from __future__ import annotations

import itertools
import math
import sys

import numpy as np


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


def mu(p: int, n: int) -> list[int]:
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def diagnose(p: int, n: int, m: int) -> None:
    H = mu(p, n)
    H2 = [(a * a) % p for a in H]
    C = math.comb(n, m)
    hist = np.zeros((p, p), dtype=np.float64)
    for S in itertools.combinations(range(n), m):
        s1 = sum(H[i] for i in S) % p
        s2 = sum(H2[i] for i in S) % p
        hist[s1, s2] += 1
    fibre = np.delete(hist.ravel(), 0)
    lam = float(fibre.mean())
    F = float(fibre.var()) / lam
    dens = lam / (2 * math.log(p))
    Nz = p * p - 1
    Nbar = float(fibre.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    A = np.fft.fft2(hist)
    mag2 = np.abs(A) ** 2
    Q = float(mag2[0, 1:].sum()) / (C * p * p)
    M = float(mag2[1:, 1:].sum()) / (C * p * p)
    max_sites = [
        (s1, s2)
        for s1 in range(p)
        for s2 in range(p)
        if not (s1 == 0 and s2 == 0) and hist[s1, s2] == Nbar
    ]
    s1, s2 = max_sites[0]
    orb = {((lam_ * s1) % p, (lam_ * lam_ * s2) % p) for lam_ in H}
    on_axis = all(s2_ == 0 for _, s2_ in max_sites)
    print(
        f"({n},{m},{p}): dens={dens:.1f} F={F:.3f} Q={Q:.3f} M={M:.3f} "
        f"N̄/pois={Nbar/pois:.3f} #max={len(max_sites)} "
        f"orbit={len(orb)} eq={set(max_sites)==orb} axis={on_axis}"
    )


def main(argv: list[str]) -> None:
    cells = [(24, 7, 73), (24, 8, 73), (24, 12, 73), (32, 8, 97), (24, 11, 193)]
    if len(argv) == 4:
        cells = [(int(argv[1]), int(argv[2]), int(argv[3]))]
    for n, m, p in cells:
        diagnose(p, n, m)


if __name__ == "__main__":
    main(sys.argv)
