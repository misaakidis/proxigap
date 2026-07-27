#!/usr/bin/env python3
"""Where the Corvaja-Zannier exponent actually binds: the large-values curve, measured.

THE LADDER, UNIFIED.  Write the per-fibre bound as  h_max << n^alpha  and the large-values bound
as  N(lambda) := #{xi : |P(xi)| >= lambda}  <=  p^2 (n/lambda^2)^k .  Integrating,
R_3 ~ n^{6-k}; and R_3 <= h_max * Sum_z h(z) ~ n^{3+alpha}.  So

        alpha  =  3 - k ,

and the two ladders in this corpus are ONE ladder:

    k = 2      alpha = 1      R_3 << n^4        the exact 4th moment R_2 = 2n^2-n  [PROVED]
    k = 7/3    alpha = 2/3    R_3 << n^{11/3}   pointwise Corvaja-Zannier / Voloch  [PROVED]
    k = 2.4    alpha = 3/5    R_3 << n^{18/5}   two-condition Stepanov  [banked, mod referee]
    k = 3      alpha = 0      R_3 ~ 6 n^3       Conj:SA  [OPEN]

>>> So "improve Corvaja-Zannier at the critical exponent" and "raise the large-values exponent k"
>>> are the same request, and our banked n^{18/5} IS an improvement of CZ's 2/3 to 3/5.

WHAT THIS MEASURES.  The true N(lambda), the local exponent k(lambda) = -d log N / d log(lambda^2/n),
and which lambda carries the mass of R_3 -- i.e. WHERE a Stepanov bound would have to be improved
to move the exponent, as opposed to where it is already slack.

Usage:
    python3 experiments/large_values_exponent.py --n 32 64 128
"""

import argparse
import math
import sys

import numpy as np


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def amplitudes(p, n):
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    mu = np.array([pow(h, t, p) for t in range(n)], dtype=np.int64)
    x = np.arange(p)
    E1 = np.exp(2j * np.pi * np.outer(mu, x) / p)
    E2 = np.exp(2j * np.pi * np.outer((mu * mu) % p, x) / p)
    return np.abs(E1.T @ E2)


def run(ns):
    print("=" * 104)
    print("Large-values curve.  N(lambda) = #{xi : |P| >= lambda};  bound N <= p^2 (n/lambda^2)^k.")
    print("alpha = 3 - k is the per-fibre Corvaja-Zannier exponent.  k=7/3 -> n^{11/3}; "
          "k=2.4 -> n^{18/5}.")
    print("=" * 104)
    for n in ns:
        p = next(q for q in range(n * n, 4 * n * n) if isprime(q) and (q - 1) % n == 0)
        A = amplitudes(p, n)
        R3 = float(((A ** 2) ** 3).sum() / p ** 2)
        D3 = 6 * n ** 3 - 9 * n ** 2 + 4 * n
        print(f"\n--- n = {n}, p = {p}  (p/n^2 = {p/n**2:.3f});  R_3 = {R3:.6g}, "
              f"D_3 = {D3}, Exc = {R3-D3:.6g} ---")
        print(f"{'lambda/sqrt(n)':>15} {'N(lambda)':>12} {'N/p^2':>11} "
              f"{'implied k':>11} {'mass of R_3 above':>18} {'k=2.4 bound/N':>15}")
        flat = A.ravel()
        flat6 = flat ** 6
        tot6 = flat6.sum()
        for c in (1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0):
            lam = c * math.sqrt(n)
            sel = flat >= lam
            N = int(sel.sum())
            if N == 0:
                print(f"{c:>15.2f} {0:>12} {0.0:>11.3g} {'-':>11} {0.0:>18.4f} {'-':>15}")
                continue
            # implied k from N = p^2 (n/lambda^2)^k
            r = n / lam ** 2
            kimp = math.log(N / p ** 2) / math.log(r) if r < 1 else float("nan")
            mass = float(flat6[sel].sum() / tot6)
            bd = p ** 2 * r ** 2.4
            print(f"{c:>15.2f} {N:>12} {N/p**2:>11.3g} {kimp:>11.3f} {mass:>18.4f} "
                  f"{bd/N:>15.4g}")
            sys.stdout.flush()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[32, 64])
    args = ap.parse_args()
    run(args.n)


if __name__ == "__main__":
    main()
