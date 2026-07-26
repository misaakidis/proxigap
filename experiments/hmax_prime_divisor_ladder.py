#!/usr/bin/env python3
"""Does h_max track the SMALLEST ODD PRIME DIVISOR of n?  (PENDING_INSIGHTS P1)

Lam-Leung: a vanishing sum of n-th roots of unity has length in N*q1 + ... + N*qk,
where the qi are the primes dividing n.  The truncated syndrome (e1, p2) loses e3,
so the minimal relation of length q (a full mu_q orbit {x, x*w, ..., x*w^{q-1}})
would give a large fibre -- but only for q = 3, where the orbit has size 3 and the
multiset has size 3.  For q >= 5 a mu_q orbit is too long to be a 3-element multiset.

So P1's framing predicts a SHARP DICHOTOMY, not a ladder:

    3 | n    ->  h_max = n/3      (the {x, xw, xw^2} orbit)
    3 !| n   ->  h_max = O(1)     (only the antipodal relation survives; 5,7 are useless)

which is a STRONGER and more falsifiable claim than "h_max ~ n/q".  Test it on
n = 5*2^v and n = 7*2^v: if h_max stays small there, the mechanism is 3-specific,
i.e. it really is the Eisenstein/hexagonal automorphism group and not "odd divisors".

Usage: python3 experiments/hmax_prime_divisor_ladder.py
"""
import sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general, hmax_fast


def window(n, cap=None):
    W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
    return W[:cap] if cap else W


def run(n, cap=None):
    U = mu_general(n, n * n + 1) if False else None
    W = window(n, cap)
    worst, wp, ncoll = 0, None, 0
    for p in W:
        U = mu_general(n, p)
        h, _ = hmax_fast(n, p, U)
        ncoll += (h > 1)
        if h > worst:
            worst, wp = h, p
    return worst, wp, len(W), ncoll


def main():
    smallest_odd = lambda n: next((q for q in (3, 5, 7, 11, 13) if n % q == 0), None)
    for n in (24, 48, 96, 20, 40, 80, 28, 56, 112, 44, 88):
        cap = 40 if n >= 80 else None
        worst, wp, nw, ncoll = run(n, cap)
        q = smallest_odd(n)
        print(f"  n={n:4d}  (smallest odd prime divisor {q})  window {nw} primes"
              f"{' (capped)' if cap and nw == cap else ''}"
              f"   h_max = {worst:4d}   n/3 = {n/3:6.1f}   n/{q} = {n/q:6.1f}"
              f"   worst at p={wp}   primes-with-collision={ncoll}")


if __name__ == "__main__":
    main()
