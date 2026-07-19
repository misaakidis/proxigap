#!/usr/bin/env python3
"""B4 checkable corollary: R_k / (k! s^k + N_k) at s ~ sqrt(p).

Predicts ratio -> 1 under (G)+A3. Also reports eta = |R_3-(D3+N3)|/(D3+N3)
for A3-pert. See notes/target_B4_vinogradov_w2.md, target_A3_propagation.md.
"""
import cmath
import math
from math import factorial


def powmod(b, e, m):
    r = 1
    b %= m
    while e:
        if e & 1:
            r = r * b % m
        b = b * b % m
        e >>= 1
    return r


def find_gen(p):
    n = p - 1
    f, x, q = [], n, 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f):
            return g
    return 2


def run(p, s, kmax=6):
    assert (p - 1) % s == 0
    g = find_gen(p)
    zeta = powmod(g, (p - 1) // s, p)
    MU = [powmod(zeta, i, p) for i in range(s)]
    a2 = [(a * a) % p for a in MU]
    tw = [cmath.exp(2j * math.pi * t / p) for t in range(p)]
    absk = {k: 0.0 for k in range(1, kmax + 1)}
    for x1 in range(p):
        for x2 in range(p):
            acc = 0j
            for i in range(s):
                acc += tw[(x1 * MU[i] + x2 * a2[i]) % p]
            m2 = acc.real * acc.real + acc.imag * acc.imag
            v = 1.0
            for k in range(1, kmax + 1):
                v *= m2
                absk[k] += v
    P2 = p * p
    print(f"=== μ_{s}/F_{p}  s/√p={s/p**0.5:.3f}  d={(p-1)//s} ===")
    for k in range(1, kmax + 1):
        Rk = absk[k] / P2
        Dk = factorial(k) * s ** k  # leading diagonal
        Nk = s ** (2 * k) / P2
        ratio = Rk / (Dk + Nk)
        print(f"  k={k}: R_k/(D_k+N_k)={ratio:.4f}  "
              f"R_k/s^k={Rk/s**k:.3f}  k!={factorial(k)}  N_k/s^k={Nk/s**k:.3f}")
    R3 = absk[3] / P2
    D3, N3 = factorial(3) * s ** 3, s ** 6 / P2
    eta = abs(R3 - (D3 + N3)) / (D3 + N3)
    print(f"  η(p)=|R_3-(D_3+N_3)|/(D_3+N_3)={eta:.4e}")
    print(flush=True)


if __name__ == "__main__":
    for p, s in (
        (163, 18),
        (577, 24),
        (257, 16),
        (73, 8),
        (101, 10),
    ):
        if (p - 1) % s == 0:
            run(p, s)
