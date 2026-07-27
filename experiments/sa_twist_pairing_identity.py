#!/usr/bin/env python3
"""Which paired sum has the closed form 6N/d^3 -- and the exact correction to the other.

sa_twist_diag_closed_form.py derives, from the collapse Sum_j rho^j(x) = d*1[x in mu_n],

    Sum_{j in (Z/d)^3} F(j; j o sigma)  =  d^3 * N   for EVERY sigma in S_3,          (L)
    N = #{ (a,g) in (F_p^x)^3 x mu_n^3 : Sum a_i(g_i-1) = 0, Sum a_i^2(g_i^2-1) = 0 }.

Summing (L) over the six sigma counts an ordered pair (j,l) once per sigma with l = j o sigma,
which is 6 times for every j -- but the number of ORDERED pairs (j,l) sharing a multiset J
is m(J)^2, and 6 m(J) = m(J)^2 only when m(J) = 6. So

    diag* := d^-6 Sum_J 6 m(J) F(J;J)  =  6N/d^3          has the closed form,
    diag  := d^-6 Sum_J m(J)^2 F(J;J)  =  diag* - d^-6 Sum_J m(J)(6-m(J)) F(J;J)

and it is DIAG, not diag*, that appears in R_3 = diag + off. For k = 3 the multiplicity
m(J) is 1 (all three twists equal, d multisets), 3 (exactly two equal, d(d-1)) or 6 (all
distinct), so the correction is 5*Sum_{m=1} + 9*Sum_{m=3}, over only O(d^2) of the d^3
multisets. This script measures every one of those pieces, and checks (L) against a brute
force count of N -- so the identity, the overcount, and the correction are each falsifiable.

Usage:
    python3 experiments/sa_twist_pairing_identity.py --n 4 8
"""

import argparse
import itertools
import math
import sys

import numpy as np

from sa_twist_decomposition import isprime, primitive_root, direct_R3, twist_gram
from sa_twist_diag_closed_form import count_N


def run(n, pmax_mult=4.0):
    D3 = 6 * n ** 3 - 9 * n ** 2 + 4 * n
    print(f"\n--- n = {n},  D_3 = {D3} ---")
    print(f"{'p':>6} {'d':>5} {'6N/d^3':>12} {'diag*':>12} {'(L) err':>9} "
          f"{'diag':>12} {'correction':>12} {'m=1 part':>11} {'m=3 part':>11} "
          f"{'delta':>10} {'off':>11} {'Exc':>8}")
    for p in range(n * n, int(pmax_mult * n * n) + 1):
        if not (isprime(p) and (p - 1) % n == 0):
            continue
        d = (p - 1) // n
        if math.comb(d + 2, 3) > 900 or (p - 1) ** 2 * n ** 3 > 4e8:
            continue
        g = primitive_root(p)
        R3d, _ = direct_R3(p, n, g)
        mss, G, mult = twist_gram(p, d, 3)
        Fd = np.real(np.diag(G))
        diag = float((mult ** 2 * Fd).sum()) / d ** 6
        dstar = float((6 * mult * Fd).sum()) / d ** 6
        m1 = float((Fd[mult == 1]).sum()) / d ** 6
        m3 = float((Fd[mult == 3]).sum()) / d ** 6
        corr = 5 * m1 + 9 * m3
        N = sum(count_N(p, n).values())
        cf = 6 * N / d ** 3
        off = R3d - diag
        print(f"{p:>6} {d:>5} {cf:>12.4f} {dstar:>12.4f} "
              f"{abs(cf - dstar)/max(cf,1):>9.1e} {diag:>12.4f} {corr:>12.4f} "
              f"{5*m1:>11.4f} {9*m3:>11.4f} {diag - D3:>10.4f} {off:>11.4f} "
              f"{R3d - D3:>8.2f}")
        sys.stdout.flush()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[4, 8])
    args = ap.parse_args()
    print("=" * 118)
    print("(L): Sum_j F(j; j o sigma) = d^3 N  =>  diag* = 6N/d^3.   diag = diag* - correction.")
    print("=" * 118)
    for n in args.n:
        run(n)
    print("\n'(L) err' must be at machine precision, and diag* - correction must equal diag.")


if __name__ == "__main__":
    main()
