#!/usr/bin/env python3
r"""μ=6 structure for (B★): Plancherel, C_μ walk, 2-angle family.

For μ=(p−1)/N=6 and p≡1 (mod 4):
  S ∈ ℝ^6,  Σ S = −1,  Σ S² = p−N,
  π_k = S_{α + dlog(k)} on C_6,
  S_j = (1/6)(−1 + (−1)^j √p + Σ_{r∈{1,2,4,5}} ω^{−rj} G_r)
with only arg(G_1), arg(G_2) free in the model family.
"""
from __future__ import annotations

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


def roots(p: int, n: int) -> list[int]:
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def coset_index(p: int, N: int, a: int, g: int) -> int:
    mu = (p - 1) // N
    x = 1
    for k in range(p - 1):
        if x == a % p:
            return k % mu
        x = x * g % p
    raise RuntimeError


def S_vector(p: int, N: int) -> np.ndarray:
    g = prim_root(p)
    Gamma = roots(p, N)
    mu = (p - 1) // N
    S = []
    for j in range(mu):
        c = pow(g, j, p)
        Sv = sum(np.exp(2j * np.pi * ((c * s) % p) / p) for s in Gamma)
        S.append(Sv.real)
    return np.asarray(S)


def analyze(p: int, n: int, m: int) -> None:
    N = n // 2
    mu = (p - 1) // N
    assert mu == 6, mu
    S = S_vector(p, N)
    g = prim_root(p)
    print(f"({n},{m},{p}): μ=6  ΣS={S.sum():.6f}  ΣS²={np.dot(S,S):.6f}  expect p−N={p-N}")
    print(f"  S={np.array2string(S, precision=3)}")
    jstar = int(np.argmin(S))
    v = pow(g, jstar, p)
    walk = [coset_index(p, N, (k * v) % p, g) for k in range(1, m + 1)]
    print(f"  worst j*={jstar} S={S[jstar]:.3f} walk={walk}")
    print(f"  π={['%.2f' % S[w] for w in walk]}")


def main(argv: list[str]) -> None:
    cells = [(32, 8, 97), (24, 12, 73), (20, 10, 61)]
    if len(argv) == 4:
        cells = [(int(argv[1]), int(argv[2]), int(argv[3]))]
    for n, m, p in cells:
        analyze(p, n, m)


if __name__ == "__main__":
    main(sys.argv)
