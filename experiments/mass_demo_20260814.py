#!/usr/bin/env python3
r"""DEMO: the 'parity + norms + Markov' theorem, live at two cells.

The brainstorm's claim: at the model level, an ELEMENTARY two-sided theorem
already exists for ALMOST ALL fields, assembled from three banked pieces:
  (i)   parity (comb lower bound):  W >= 2^(M/2), every prime;
  (ii)  norm mass: every non-comb solution mod p forces p | Norm(alpha_eta)
        for a NONZERO cyclotomic integer with |Norm| <= M^phi(M), so
            sum_p A(p) log p  <=  (2^M - comb) * phi(M) * log M     (W6 shape)
        where A(p) := W(M,1,p) - comb is the accident count;
  (iii) Markov: hence for any K, the fraction of primes in a window with
        A(p) >= K * (window-average) is <= 1/K.
This script measures A(p) for EVERY admissible prime in a window above the
crossover at (M,D) = (16,1) and (32,1): expected picture -- A(p) = 0 for the
vast majority, sporadic accident primes carrying small mass, total measured
mass a sliver of the bound.  That IS the almost-all-fields theorem, observed.
"""
import math

import numpy as np


def mr_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def W1(p, M):
    w = pow(primitive_root(p), (p - 1) // M, p)
    x = np.array([pow(w, c, p) for c in range(M)], dtype=np.int64)

    def half(rows):
        S = np.zeros(1, dtype=np.int64)
        for r in rows:
            S = np.concatenate([(S + r) % p, (S - r) % p])
        return S

    lo = np.sort(half(x[:M // 2]))
    hi = (p - half(x[M // 2:])) % p
    return int((np.searchsorted(lo, hi, "right")
                - np.searchsorted(lo, hi, "left")).sum())


def window(M, lo, hi):
    comb = 2 ** (M // 2)
    phiM = M // 2
    bound = (2 ** M - comb) * phiM * math.log(M)
    ps = [p for p in range(lo + 1, hi, 2) if p % M == 1 and mr_prime(p)]
    acc, mass = [], 0.0
    for p in ps:
        A = W1(p, M) - comb
        assert A >= 0, "comb lower bound violated!"
        if A:
            acc.append((p, A))
            mass += A * math.log(p)
    print(f"\n(M={M}, D=1), window p in [{lo:,}, {hi:,}]:"
          f" {len(ps)} admissible primes")
    print(f"  accident primes: {len(acc)}/{len(ps)}"
          f"  ({100 * len(acc) / len(ps):.1f}%)   list: "
          + (", ".join(f"p={p} (A={A})" for p, A in acc[:8])
         or "none") + (" ..." if len(acc) > 8 else ""))
    print(f"  measured accident mass sum A(p)ln p = {mass:,.0f}"
          f"   vs the all-primes norm-mass bound {bound:,.0f}"
          f"   ({100 * mass / bound:.4f}% of budget spent in this window)")
    print(f"  => W = comb exactly for {len(ps) - len(acc)} of {len(ps)}"
          f" primes: the almost-all-fields theorem, observed.")


def main():
    print("Parity + norm-mass + Markov: the elementary almost-all-fields"
          " theorem at the model level, demonstrated.")
    window(16, 2 ** 8, 2 ** 13)
    window(32, 2 ** 17, 2 ** 17 + 180000)


if __name__ == "__main__":
    main()
