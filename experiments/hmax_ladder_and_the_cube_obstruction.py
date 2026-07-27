#!/usr/bin/env python3
"""Two things about h_max, both exact.

(A) THE CUBE OBSTRUCTION.  h_max = O(1) is FALSE for 3 | n, and the witness is the single syndrome
    (0,0).  e_1 = e_2 = 0 forces the cubic to be X^3 - e_3, so a multiset over (0,0) is exactly the
    set of three cube roots of some e_3 -- which lies in mu_n iff a primitive cube root of unity
    omega lies in mu_n, i.e. iff 3 | n.  Then {x, omega x, omega^2 x} has syndrome (0,0) for every
    x in mu_n, and these multisets coincide exactly under x -> omega x, so

          h(0,0)  =  n/3   if 3 | n ,          h(0,0)  =  0   if 3 does not divide n .

    So h_max >= n/3 for 3 | n.  ANY proof of h_max = O(1) must use 3 nmid n, i.e. constraint (C3).
    Verified here for both cases.

(B) THE h_max LADDER over FULL WINDOWS, exact, via the rotation-normalised evaluator (Lemma 6).
    Compared against the Poisson tail prediction

          Sum_z C(h,k)  ~  M^k / (k! p^{2k-2}) ,   M = #multisets = C(n+2,3) ,

    whose window-summed form crosses 1 at k = 4 -- which is what makes h_max = O(1) true but
    Borel-Cantelli-shaped rather than provable.

Usage:  python3 hmax_ladder_and_the_cube_obstruction.py cube
        python3 hmax_ladder_and_the_cube_obstruction.py ladder <n> [<n> ...]
        python3 hmax_ladder_and_the_cube_obstruction.py predict
"""
import sys
from math import comb, factorial, log

import numpy as np

from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu
from rotation_normalized_h3 import h_of_z, pairs


def window(n):
    return [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]


# ------------------------------------------------------------------- (A) the cube obstruction

def cube():
    print("h(0,0) at the syndrome e_1 = e_2 = 0     [predicted n/3 if 3|n, else 0]")
    print(f"{'n':>6} {'3|n':>5} {'p':>10} {'h(0,0)':>8} {'R(0,0)':>8} {'n/3':>7} {'':>4}")
    for n in [24, 48, 96, 192, 384, 16, 32, 64, 128, 256, 512]:
        for p in window(n)[:2]:
            U = np.asarray(mu(n, p), dtype=np.int64)
            lut = np.zeros(p, dtype=bool)
            lut[U] = True
            h, R, _ = h_of_z(U, lut, p, 0, 0)
            pred = n // 3 if n % 3 == 0 else 0
            ok = "OK" if h == pred else "FAIL"
            print(f"{n:6d} {str(n % 3 == 0):>5} {p:10d} {h:8d} {R:8d} {pred:7d} {ok:>4}")


# ------------------------------------------------------------------- (B) the h_max ladder

def ladder(ns):
    print(f"{'n':>6} {'#primes':>8} {'h_max':>6} {'argmax p':>10} {'sup SumC(h,2)':>14} "
          f"{'pred n^2/72':>12} {'#p with h=3':>12}")
    for n in ns:
        W = window(n)
        best = (0, 0)
        supK = 0
        n3 = 0
        for p in W:
            K, hm, _ = pairs(n, p)
            K = int(K)
            supK = max(supK, K)
            if hm >= 3:
                n3 += 1
            if hm > best[0]:
                best = (hm, p)
        print(f"{n:6d} {len(W):8d} {best[0]:6d} {best[1]:10d} {supK:14d} "
              f"{n * n // 72:12d} {n3:12d}")
        sys.stdout.flush()


# ------------------------------------------------------------------- (C) the Poisson tail ladder

def predict():
    print("Poisson tail:  Sum_z C(h,k) ~ M^k / (k! p^{2k-2}),  M = C(n+2,3),  summed over the window")
    print("(this is the SUM over all primes in the window -- the expected number of (n,p,z) with h>=k)\n")
    print(f"{'n':>8} " + " ".join(f"{'k='+str(k):>12}" for k in range(2, 7)))
    for v in range(5, 33):
        n = 1 << v
        M = comb(n + 2, 3)
        W = [n * n + 1, 4 * n * n]                     # integrate instead of enumerating primes
        row = []
        for k in range(2, 7):
            # sum over primes p == 1 mod n in (n^2, 4n^2) of M^k / (k! p^{2k-2}),
            # density of such primes is 1/(phi(n) ln p) = 2/(n * 2 ln n) = 1/(n ln n)
            # => integral_{n^2}^{4n^2} M^k/(k! x^{2k-2}) dx/(n ln n)
            e = 2 * k - 2
            a, b = float(W[0]), float(W[1])
            integ = (a ** (1 - e) - b ** (1 - e)) / (e - 1)
            row.append(M ** k / factorial(k) * integ / (n * log(n)))
        print(f"2^{v:<6} " + " ".join(f"{x:12.3e}" for x in row))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "cube":
        cube()
    elif cmd == "ladder":
        ladder([int(a) for a in sys.argv[2:]])
    elif cmd == "predict":
        predict()
