#!/usr/bin/env python3
"""
degree_capacity_check.py -- verify the Fourier/coefficient-extraction lemma and the
(w, n, k) parameter geometry of the degree-vs-capacity dichotomy.

(1) LEMMA to verify (exact, brute force):
    #{M subset mu_n : |M|=m, p_j(M)=c_j for j=1..w}
      = p^{-w} sum_{t in F_p^w} e_p(-t.c) * [T^m] prod_{a in mu_n} (1 + T e_p(f_t(a))),
    f_t(a) = sum_{j=1..w} t_j a^j,  p_j(M) = sum_{a in M} a^j  (POWER sums).
(2) parameter table: w/n = 1 - delta - rho across the interior band.
(3) the completed-Weil check at n ~ sqrt(p): bound (w+1)sqrt(p) vs trivial n.
"""
import numpy as np
from itertools import combinations, product
from sympy import isprime


def subgroup(p, n):
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if pow(h, n, p) == 1 and all(pow(h, n // d, p) != 1 for d in range(2, n + 1) if n % d == 0):
            return [pow(h, k, p) for k in range(n)]
    raise RuntimeError


def verify_lemma(p, n, m, w, c):
    mu = subgroup(p, n)
    # direct count
    direct = 0
    for M in combinations(mu, m):
        ps = [sum(pow(a, j, p) for a in M) % p for j in range(1, w + 1)]
        if all(ps[j] == c[j] % p for j in range(w)):
            direct += 1
    # Fourier side
    w_ = np.exp(2j * np.pi / p)
    total = 0.0 + 0.0j
    for t in product(range(p), repeat=w):
        # coefficient [T^m] of prod (1 + T z_a)
        coeffs = np.zeros(n + 1, dtype=np.complex128); coeffs[0] = 1.0
        for a in mu:
            fa = sum(t[j] * pow(a, j + 1, p) for j in range(w)) % p
            z = w_ ** fa
            coeffs[1:] = coeffs[1:] + z * coeffs[:-1]
        phase = w_ ** ((-sum(t[j] * c[j] for j in range(w))) % p)
        total += phase * coeffs[m]
    fourier = total / p ** w
    return direct, fourier


def main():
    print("=== (1) LEMMA verification (direct fibre count vs Fourier coefficient extraction) ===")
    cases = [(17, 8, 3, 1, (5,)), (17, 8, 3, 2, (5, 3)), (17, 8, 4, 2, (0, 0)),
             (13, 6, 3, 2, (4, 7)), (17, 8, 2, 2, (9, 2))]
    for (p, n, m, w, c) in cases:
        if (p - 1) % n or not isprime(p):
            continue
        d, f = verify_lemma(p, n, m, w, c)
        ok = abs(f.real - d) < 1e-6 and abs(f.imag) < 1e-6
        print(f"  p={p:>3} n={n:>2} m={m} w={w} c={c}: direct={d:>4}  fourier={f.real:>10.6f}"
              f"{f.imag:+.1e}i   [{'OK' if ok else 'FAIL'}]")

    print()
    print("=== (2) parameter geometry: w/n = 1 - delta - rho ===")
    print("   rho   Johnson d_J   w/n at J = sqrt(r)(1-sqrt(r))   capacity   w/n at cap")
    for rho in [0.0625, 0.125, 0.25, 0.5]:
        J = 1 - rho ** 0.5; cap = 1 - rho
        print(f"  {rho:5.4f}   {J:9.4f}   {rho**0.5*(1-rho**0.5):24.4f}   {cap:8.4f}   {0.0:10.1f}")
    print()
    print("   w/n across the interior band (rho=0.25: J=0.5, cap=0.75):")
    for delta in [0.50, 0.55, 0.60, 0.65, 0.70, 0.74, 0.749, 0.7499]:
        print(f"     delta={delta:6.4f}  w/n = {1-delta-0.25:8.5f}   "
              f"w at n=2^20: {(1-delta-0.25)*2**20:12.0f}")
    print()
    print("   the KKH strip delta = cap - c/log2(n)  vs  the method's need w=O(1):")
    for n in [2**10, 2**20, 2**30]:
        lg = np.log2(n)
        w_kkh = n * 1.0 / lg          # w = c*n/log n with c=1
        print(f"     n=2^{int(lg):<2}  KKH strip (cap-1/log2 n): w = n/log2(n) = {w_kkh:12.0f}"
              f"   |  w=O(1) needs delta = cap - O(1/n)")

    print()
    print("=== (3) completed-Weil over mu_n at n ~ sqrt(p): (w+1)sqrt(p) vs trivial n ===")
    for n in [2**10, 2**15, 2**20]:
        p = n * n
        print(f"   n={n:>8} p~n^2={p:>14}: trivial bound n={n:>8}, "
              f"completed Weil (w+1)sqrt(p) at w=1 = {2*np.sqrt(p):>10.0f}  "
              f"=> {'VACUOUS' if 2*np.sqrt(p) >= n else 'useful'}")


if __name__ == "__main__":
    main()
