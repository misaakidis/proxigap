#!/usr/bin/env python3
r"""Newton–Girard + Gauss-sum formula for B(j) / A_c on μ_N-cosets.

  π_k = S(k v) = Σ_{s∈μ_N} ψ(k v s)
  j e_j = Σ_{k=1}^j (-1)^{k-1} e_{j-k} π_k ,   e_j = B(v,j)
  A_v = Σ_j e_j e_{m-j}

  S(a) = μ^{-1} ( -1 + Σ_{r=1}^{μ-1} χ̄_{rN}(a) G(χ_{rN}) )
  with μ=(p-1)/N, G(χ)=Σ_{x≠0} χ(x)ψ(x).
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


def mu_n(p: int, n: int) -> list[int]:
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def S_direct(p: int, Gamma: list[int], a: int) -> complex:
    return sum(np.exp(2j * np.pi * ((a * s) % p) / p) for s in Gamma)


def gauss_G(p: int, chi_exp: int, g: int) -> complex:
    sm = 0j
    x = 1
    for k in range(p - 1):
        sm += np.exp(2j * np.pi * chi_exp * k / (p - 1)) * np.exp(2j * np.pi * x / p)
        x = x * g % p
    return sm


def S_gauss(p: int, N: int, a: int) -> complex:
    g = prim_root(p)
    mu = (p - 1) // N
    x, dloga = 1, None
    for k in range(p - 1):
        if x == a % p:
            dloga = k
            break
        x = x * g % p
    assert dloga is not None
    sm = -1 + 0j
    for r in range(1, mu):
        chibar_a = np.exp(-2j * np.pi * r * dloga / mu)
        sm += chibar_a * gauss_G(p, r * N, g)
    return sm / mu


def newton_e(pi: list[complex], jmax: int) -> list[complex]:
    e: list[complex] = [1 + 0j]
    for j in range(1, jmax + 1):
        sm = sum((-1) ** (k - 1) * e[j - k] * pi[k] for k in range(1, j + 1))
        e.append(sm / j)
    return e


def analyze(p: int, n: int, m: int) -> None:
    N = n // 2
    Gamma = mu_n(p, N)
    C = math.comb(n, m)
    g = prim_root(p)
    ncos = (p - 1) // N
    mu = ncos
    # verify Gauss on one coset
    errG = max(abs(S_direct(p, Gamma, pow(g, j, p)) - S_gauss(p, N, pow(g, j, p))) for j in range(min(3, ncos)))
    best = None
    for jr in range(ncos):
        v = pow(g, jr, p)
        pi = [0j] * (m + 1)
        for k in range(1, m + 1):
            pi[k] = S_direct(p, Gamma, (k * v) % p)
        e = newton_e(pi, m)
        Acc = sum(e[j] * e[m - j] for j in range(m + 1))
        L = abs(Acc) / math.sqrt(C * p)
        if best is None or L > best[0]:
            best = (L, v, jr, pi, e)
    L, v, jr, pi, e = best
    Smax = max(abs(S_direct(p, Gamma, pow(g, j, p))) for j in range(ncos))
    print(
        f"({n},{m},{p}): Lmax={L:.3f} μ={mu} |S|max/√p={Smax/math.sqrt(p):.3f} "
        f"Gauss_err={errG:.1e} worst_v={v}"
    )
    print(f"  π_1..{min(m,6)} Re={[round(pi[k].real, 3) for k in range(1, min(m, 6) + 1)]}")
    K = [abs(e[j]) / math.sqrt(math.comb(N, j)) for j in range(m + 1)]
    print(f"  K={['%.2f' % x for x in K]}")


def main(argv: list[str]) -> None:
    cells = [(32, 8, 97), (24, 12, 73), (24, 12, 97), (32, 8, 193)]
    if len(argv) == 4:
        cells = [(int(argv[1]), int(argv[2]), int(argv[3]))]
    for n, m, p in cells:
        analyze(p, n, m)


if __name__ == "__main__":
    main(sys.argv)
