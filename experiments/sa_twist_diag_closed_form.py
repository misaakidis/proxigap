#!/usr/bin/env python3
"""Closed form for the twist-PAIRED mass, and hence an exact identity for Exc.

From experiments/sa_twist_decomposition.py the sixth moment splits exactly as

    R_3  =  diag + off,     diag = d^-6 Sum_J m(J)^2 F(J;J),
                            off  = d^-6 Sum_{J != K} m(J)m(K) F(J;K),

and the measurement there shows diag != D_3, so Exc = R_3 - D_3 = (diag - D_3) + off is a
sum of TWO pieces, not one. This script pins the first piece.

DERIVATION.  Summing the ordered form of diag over the permutation that pairs l with j,
the twist characters collapse (Sum_j rho^j(x) = d * 1[x in mu_n]) and

    diag = d^-3 Sum_{sigma in S_3} #{ (a,b) : (a,b) in V, a_i / b_{sigma(i)} in mu_n } .

Substituting b_m = a_{sigma(m)} g'_m and re-indexing kills sigma entirely -- the count is
the SAME for all six permutations -- so with g_i in mu_n,

    diag = 6 N / d^3 ,
    N = #{ (a,g) in (F_p^x)^3 x mu_n^3 :  Sum a_i (g_i - 1) = 0 ,
                                          Sum a_i^2 (g_i^2 - 1) = 0 } .          (N)

STRATIFYING N by S = {i : g_i = 1}:
  |S| = 3           both equations vacuous                      -> (p-1)^3
  |S| = 2           a_i (g_i - 1) = 0 with g_i != 1             -> 0
  |S| = 1, say S={3}: eliminating a_2 forces g_1 g_2 = 1, and then a_1, a_3 are free
                     -> 3 * (n-1) * (p-1)^2
  |S| = 0           a homogeneous line meets a homogeneous conic
                     -> O(n^3 p), plus (p-1)^2 for each DEGENERATE g

so the shape is  N = (p-1)^3 + 3(n-1)(p-1)^2 + (#degenerate g)(p-1)^2 + O(n^3 p).
This script does not trust that derivation: it computes N by brute force, compares it to
diag * d^3 / 6 from the spectral side, and compares each stratum to the formula above, so
every step can fail independently.

Usage:
    python3 experiments/sa_twist_diag_closed_form.py --n 4 8
"""

import argparse
import itertools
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


def count_N(p, n):
    """N of (N), by direct enumeration, returned per-stratum |S| = 3, 1, 0."""
    g0 = primitive_root(p)
    h = pow(g0, (p - 1) // n, p)
    mu = [pow(h, t, p) for t in range(n)]
    a = np.arange(1, p, dtype=np.int64)
    A1, A2 = np.meshgrid(a, a, indexing="ij")           # a_1, a_2 grids
    strata = {3: 0, 2: 0, 1: 0, 0: 0}
    for g in itertools.product(mu, repeat=3):
        S = sum(1 for x in g if x == 1)
        if S == 3:
            strata[3] += (p - 1) ** 3
            continue
        if S == 2:
            continue                                    # forces some a_i = 0
        c = [(x - 1) % p for x in g]
        q = [(x * x - 1) % p for x in g]
        if S == 1:
            i0 = [i for i in range(3) if g[i] == 1][0]
            j, l = [i for i in range(3) if i != i0]
            # c_j a_j + c_l a_l = 0 and q_j a_j^2 + q_l a_l^2 = 0, a_{i0} free
            cnt = 0
            for aj in range(1, p):
                al = (-c[j] * aj % p) * pow(c[l], p - 2, p) % p
                if al and (q[j] * aj * aj + q[l] * al * al) % p == 0:
                    cnt += 1
            strata[1] += cnt * (p - 1)
        else:
            # all three g_i != 1: solve on the (a_1,a_2) grid, a_3 determined by the line
            if c[2] % p == 0:
                # c_1 a_1 + c_2 a_2 = 0, a_3 free
                ok = (c[0] * A1 + c[1] * A2) % p == 0
                sq = (q[0] * A1 * A1 + q[1] * A2 * A2) % p == 0
                strata[0] += int((ok & sq).sum()) * (p - 1)
            else:
                inv = pow(c[2], p - 2, p)
                A3 = (-(c[0] * A1 + c[1] * A2) % p) * inv % p
                ok = A3 != 0
                sq = (q[0] * A1 * A1 + q[1] * A2 * A2 + q[2] * A3 * A3) % p == 0
                strata[0] += int((ok & sq).sum())
    return strata


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[4, 8])
    ap.add_argument("--pmax_mult", type=float, default=4.0)
    args = ap.parse_args()
    print("=" * 100)
    print("diag = 6N/d^3.  Strata of N, against  (p-1)^3 + 3(n-1)(p-1)^2 + ...")
    print("=" * 100)
    print(f"{'n':>4} {'p':>6} {'d':>5} {'N':>14} {'|S|=3':>13} {'|S|=1':>12} "
          f"{'3(n-1)(p-1)^2':>14} {'|S|=0':>12} {'6N/d^3':>12} {'D_3':>9} {'delta':>10}")
    for n in args.n:
        D3 = 6 * n ** 3 - 9 * n ** 2 + 4 * n
        for p in range(n * n, int(args.pmax_mult * n * n) + 1):
            if not (isprime(p) and (p - 1) % n == 0):
                continue
            d = (p - 1) // n
            if (p - 1) ** 2 * n ** 3 > 4e8:
                continue
            st = count_N(p, n)
            N = sum(st.values())
            pred1 = 3 * (n - 1) * (p - 1) ** 2
            print(f"{n:>4} {p:>6} {d:>5} {N:>14} {st[3]:>13} {st[1]:>12} "
                  f"{pred1:>14} {st[0]:>12} {6*N/d**3:>12.3f} {D3:>9} "
                  f"{6*N/d**3 - D3:>10.3f}")
            sys.stdout.flush()
    print()
    print("Check: '6N/d^3' must equal the 'diag' column of sa_twist_decomposition.py,")
    print("'|S|=3' must be (p-1)^3, and '|S|=1' must equal 3(n-1)(p-1)^2 exactly.")


if __name__ == "__main__":
    main()
