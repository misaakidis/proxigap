"""ROUND 178 -- rethinking the L0 thread: can sparsity beat AM-GM?

R170 priced the l2 (AM-GM) certificate at e^gamma and closed it, the closure resting on the
measured fact that short vectors are flatness-TYPICAL.  The natural L0 counterattack is:

    a SPARSE vector cannot be flat  =>  AM-GM is never tight  =>  the certificate improves.

Half of that is a theorem.  Let A_k = sum_i d_i d_{i+k} be the negacyclic autocorrelation; then
|D(zeta^j)|^2 has Fourier coefficients A, so
        Var_j(|D|^2) = sum_{k != 0} A_k^2,      flat  <=>  A_k = 0 for all k != 0.
Since p is stable under the negacyclic shift (which acts FREELY, R173-A step 6), rotate d so its
support lies in a window not wrapping; then the EXTREME lag k* = i_max - i_min is realised by the
single pair (i_min, i_max), so A_{k*} = d_{i_min} d_{i_max} != 0.  Hence:

    LEMMA 178-A.  No d in p \\ 0 with support < h is exactly flat.

The question this script settles is the QUANTITATIVE one: is the resulting AM-GM gain usable?
It measures Var/N^2 (N = ||d||_2^2), whose value controls the deficit ~ h*Var/(2N^2) nats.
"""
import math
import random
import sys
import os
from itertools import product
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prize_round170_flatness_20260817 import (is_prime, root2h, shortest_relations, evals, H, NH)


def autocorr_var(d):
    """(N, Var, Var/N^2) with N = ||d||_2^2 and Var = variance of |D(zeta^j)|^2."""
    v = evals(d)
    a = [x * x for x in v]
    N = sum(x * x for x in d)
    mean = sum(a) / len(a)
    var = sum((x - mean) ** 2 for x in a) / len(a)
    return N, mean, var, var / (N * N) if N else 0.0


def extreme_lag_nonzero(d):
    """after rotating the support into a non-wrapping window, is the extreme-lag autocorr != 0?"""
    s = [i for i, x in enumerate(d) if x]
    if not s or len(s) >= H:
        return None
    # find the largest gap and rotate it to the end
    gaps = [(s[(i + 1) % len(s)] - s[i]) % H for i in range(len(s))]
    g = max(range(len(s)), key=lambda i: gaps[i])
    shift = (s[(g + 1) % len(s)]) % H
    r = [d[(i + shift) % H] for i in range(H)]          # rotation (signs irrelevant for !=0)
    t = [i for i, x in enumerate(r) if x]
    kstar = t[-1] - t[0]
    return r[t[0]] * r[t[-1]] != 0, kstar, max(gaps)


if __name__ == "__main__":
    rng = random.Random(5)
    print("LEMMA 178-A check + the quantitative question: is Var/N^2 small enough to help?\n")
    print(f"{'p':>12} {'min||d||^2':>11} {'N':>5} {'Var':>10} {'Var/N^2':>9} "
          f"{'deficit(bits)':>14} {'extreme lag != 0':>17}")
    for t in (10 ** 6, 10 ** 7, 10 ** 8, 10 ** 9):
        p = next(c for c in range(t, t + 200000) if c % NH == 1 and is_prime(c))
        pw = [pow(root2h(p), i, p) for i in range(H)]
        nn, rels = shortest_relations(p, pw)
        d = rels[0]
        N, mean, var, ratio = autocorr_var(d)
        ok, kstar, gap = extreme_lag_nonzero(d)
        deficit = H * math.log2(N) - 2 * sum(math.log2(x) for x in evals(d))
        print(f"{p:>12} {nn:>11} {N:>5} {var:>10.2f} {ratio:>9.3f} {deficit:>14.2f} "
              f"{str(ok) + f' (k*={kstar}, gap={gap})':>17}")

    print("\nrandom {-2..2} vectors of comparable norm, for the same statistic:")
    tries, rows = 0, []
    while len(rows) < 200 and tries < 100000:
        tries += 1
        d = [0] * H
        for i in rng.sample(range(H), rng.randint(3, 12)):
            d[i] = rng.choice([-2, -1, 1, 2])
        N, mean, var, ratio = autocorr_var(d)
        if N:
            rows.append(ratio)
    rows.sort()
    print(f"  Var/N^2 over {len(rows)} random sparse vectors: "
          f"min {rows[0]:.3f}, median {rows[len(rows)//2]:.3f}, max {rows[-1]:.3f}")
    print("\nreading: the AM-GM deficit is ~ h*Var/(2N^2) nats.  Var/N^2 of order 1 reproduces")
    print("R170's e^gamma-scale deficit (~0.83 bits/coordinate); it does NOT beat it.")
    print("Lemma 178-A rules out EXACT flatness but buys no usable margin.")
