#!/usr/bin/env python3
r"""(B★) — A_c = Σ_j B(j)B(m-j) and sharp Cauchy on the worst coset.

Checks: coset-max |A|, K(j) profile, sign pattern of B(c,j), and
L = |A|/√(Cp) vs Σ K(j)K(m-j)√(c_j c_{m-j}/(Cp)).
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


def mu(p: int, n: int) -> list[int]:
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def subset_B(p: int, Gamma: list[int], m: int):
    dp = [np.zeros(p, dtype=np.float64) for _ in range(m + 1)]
    dp[0][0] = 1.0
    for g in Gamma:
        new = [a.copy() for a in dp]
        for j in range(m):
            nz = np.nonzero(dp[j])[0]
            for k in nz:
                new[j + 1][(k + g) % p] += dp[j][k]
        dp = new
    B = np.zeros((m + 1, p), dtype=np.complex128)
    for j in range(m + 1):
        B[j] = p * np.fft.ifft(dp[j])
    return B


def analyze(p: int, n: int, m: int) -> None:
    assert n % 2 == 0
    N = n // 2
    Gamma = mu(p, N)
    C = math.comb(n, m)
    B = subset_B(p, Gamma, m)
    g = prim_root(p)
    ncos = (p - 1) // N
    K = [0.0] * (m + 1)
    K[0] = 1.0
    for j in range(1, m + 1):
        cj = math.comb(N, j)
        K[j] = max(abs(B[j][v]) / math.sqrt(cj) for v in range(1, p))

    null = sum(math.sqrt(math.comb(N, j) * math.comb(N, m - j)) for j in range(m + 1))
    null_L = null / math.sqrt(C * p)
    maj = sum(K[j] * K[m - j] * math.sqrt(math.comb(N, j) * math.comb(N, m - j)) for j in range(m + 1))
    maj_L = maj / math.sqrt(C * p)

    best_L, best_c, best_j = -1.0, None, None
    for jr in range(ncos):
        c = pow(g, jr, p)
        Acc = sum(B[j][c] * B[m - j][c] for j in range(m + 1))
        L = abs(Acc) / math.sqrt(C * p)
        if L > best_L:
            best_L, best_c, best_j = L, c, jr

    c = best_c
    Bs = [B[j][c] for j in range(m + 1)]
    signs = [1 if b.real >= 0 else -1 for b in Bs]
    alt = all(signs[j] == (-1) ** j * signs[0] for j in range(m + 1))
    # |B(j)| vs global K
    ratio = [
        (abs(Bs[j]) / math.sqrt(math.comb(N, j)) / K[j]) if K[j] else 1.0
        for j in range(m + 1)
    ]
    mean_psi = sum(np.exp(2j * np.pi * (c * s % p) / p) for s in Gamma) / N

    print(f"({n},{m},{p}): Lmax={best_L:.3f} maj_L={maj_L:.3f} null_L={null_L:.3f} "
          f"K_eff={math.sqrt(best_L/null_L):.3f}")
    print(f"  worst c={c} (coset j={best_j}) alt_signs={alt} meanψ={mean_psi.real:+.3f}")
    print(f"  K={['%.2f'%x for x in K]}")
    print(f"  |B|/K√c ratios={['%.3f'%x for x in ratio]}")
    print(f"  sign B={signs}")


def main(argv: list[str]) -> None:
    cells = [(32, 8, 97), (24, 12, 73), (24, 12, 97), (32, 8, 193)]
    if len(argv) == 4:
        cells = [(int(argv[1]), int(argv[2]), int(argv[3]))]
    for n, m, p in cells:
        analyze(p, n, m)


if __name__ == "__main__":
    main(sys.argv)
