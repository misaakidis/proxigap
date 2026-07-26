#!/usr/bin/env python3
"""Isolating the factor n in sum_z C(h,2): the whole difficulty is the h > H TAIL MASS.

TARGET (SA.OBLIG.CORRECTED):  sum_z C(h(z),2) = O(n^3).
Provable today: <= n^4/12, because  sum_z C(h,2) <= (h_max/2) * sum_z h = (h_max/2) * M  and
h_max <= n by e_3-indexing.  The whole factor n is h_max.

THE SPLIT.  For any constant threshold H, split the fibres:

    sum_z C(h,2)  =  sum_{h <= H} C(h,2)  +  sum_{h > H} C(h,2)
                  <= (H/2) * sum_{h<=H} h  +  (h_max/2) * sum_{h>H} h
                  <= (H/2) * M             +  (h_max/2) * T_H ,      T_H := sum_{z: h(z)>H} h(z) .

The FIRST term is (H/2)*M = O(n^3) FOR FREE -- no arithmetic input at all.  So:

    Conj:SA  <==  there is a constant H with   T_H  =  O(n^3 / h_max) .

With the unconditional Corvaja-Zannier h_max <= C n^{2/3} this reads

    Conj:SA  <==  T_H  =  O(n^{7/3})   for some constant H.

That is a bound on the MASS in the large-fibre tail, not on the max, and it has n^{2/3} of room
out of the n^3 total mass.  This script measures T_H.

Usage: python3 experiments/tail_mass_reduction.py [n ...]
"""
import sys, os
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu   # correct primitive root for ANY n
#  (window_sum_numpy.mu tests order-not-dividing-n/2, valid only for n = 2^v)


def fibre_sizes(n, p):
    """h(z) for every syndrome z, over MULTISETS"""
    U = mu(n, p).tolist()
    d = defaultdict(int)
    for i in range(n):
        for j in range(i, n):
            sij, qij = U[i] + U[j], U[i] ** 2 + U[j] ** 2
            for k in range(j, n):
                d[((sij + U[k]) % p, (qij + U[k] ** 2) % p)] += 1
    return d


def main(ns):
    print(f"{'n':>5} {'p':>7} {'M':>10} {'sum C(h,2)':>11} {'/n^3':>8} "
          f"{'h_max':>6} {'T_2':>8} {'T_3':>8} {'n^{7/3}':>10}  free term (M/2)/n^3")
    for n in ns:
        W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
        worst = None
        for p in W:
            d = fibre_sizes(n, p)
            M = sum(d.values())
            K = sum(v * (v - 1) // 2 for v in d.values())
            hmax = max(d.values())
            T2 = sum(v for v in d.values() if v > 2)
            T3 = sum(v for v in d.values() if v > 3)
            if worst is None or K > worst[3]:
                worst = (n, p, M, K, hmax, T2, T3)
        n_, p_, M, K, hmax, T2, T3 = worst
        print(f"{n_:5d} {p_:7d} {M:10d} {K:11d} {K/n**3:8.4f} "
              f"{hmax:6d} {T2:8d} {T3:8d} {n**(7/3):10.0f}  {(M/2)/n**3:.4f}")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [16, 32, 64])
