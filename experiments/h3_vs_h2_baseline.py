#!/usr/bin/env python3
"""Matched baseline: are the pairs inside an h>=3 syndrome LESS family-related than ordinary
h=2 collisions at the SAME (n, p)?

The published coverage figures (51-69%) fold the per-multiset "quadrature" flag into the family
union.  For the h>=3 question we need a like-for-like number, so this recomputes the baseline with
the IDENTICAL pair-level classifier used on the h>=3 syndromes (product / ratio / signed ratio /
negation -- quadrature reported separately because it is a property of one multiset, not a relation
between two).

For each (n, p) it reports
    h=2 collisions : how many carry a pair-level family
    h>=3 syndromes : how many of their C(h,2) internal pairs carry one
so the two rates can be compared directly.

Usage:  python3 h3_vs_h2_baseline.py <n> [<n> ...]
"""
import sys
from collections import defaultdict

import numpy as np

from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu
from h3_family_classification import classify_pair, has_quadrature


def window(n):
    return [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]


def census(n, p):
    """syndrome -> list of multisets, for every syndrome carrying >= 2."""
    U = [int(x) for x in mu(n, p)]
    d = defaultdict(list)
    for i in range(n):
        a = U[i]
        for j in range(i, n):
            b = U[j]
            ab, s = a * b % p, (a + b) % p
            for k in range(j, n):
                c = U[k]
                d[((s + c) % p, (ab + c * s) % p)].append((a, b, c))
    return {z: v for z, v in d.items() if len(v) >= 2}, set(U)


def main():
    tot = defaultdict(int)
    print(f"{'n':>5} {'p':>9} {'h2 coll':>8} {'h2 fam':>7} {'h2 %':>6} | "
          f"{'h>=3 syn':>8} {'pairs':>6} {'fam':>4} {'%':>6} {'quad mult':>10}")
    for n in [int(a) for a in sys.argv[1:]]:
        for p in window(n):
            cens, Uset = census(n, p)
            if not any(len(v) >= 3 for v in cens.values()):
                continue
            h2c = h2f = 0
            h3s = h3p = h3f = 0
            qm = qt = 0
            for z, Ms in cens.items():
                Ms = sorted(set(tuple(sorted(m)) for m in Ms))
                if len(Ms) == 2:
                    h2c += 1
                    if classify_pair(Ms[0], Ms[1], p, Uset, None):
                        h2f += 1
                elif len(Ms) >= 3:
                    h3s += 1
                    qm += sum(has_quadrature(M, p) for M in Ms)
                    qt += len(Ms)
                    for i in range(len(Ms)):
                        for j in range(i + 1, len(Ms)):
                            h3p += 1
                            if classify_pair(Ms[i], Ms[j], p, Uset, None):
                                h3f += 1
            if h3s == 0:
                continue
            print(f"{n:5d} {p:9d} {h2c:8d} {h2f:7d} {100*h2f/max(h2c,1):5.1f}% | "
                  f"{h3s:8d} {h3p:6d} {h3f:4d} {100*h3f/max(h3p,1):5.1f}% {qm:>5}/{qt:<4}")
            tot['h2c'] += h2c; tot['h2f'] += h2f
            tot['h3s'] += h3s; tot['h3p'] += h3p; tot['h3f'] += h3f
            tot['qm'] += qm; tot['qt'] += qt
            sys.stdout.flush()
    print(f"\nTOTALS   h=2 collisions {tot['h2c']}, family {tot['h2f']} "
          f"({100*tot['h2f']/max(tot['h2c'],1):.1f}%)")
    print(f"         h>=3 syndromes {tot['h3s']}, internal pairs {tot['h3p']}, "
          f"family {tot['h3f']} ({100*tot['h3f']/max(tot['h3p'],1):.1f}%)")
    print(f"         quadrature multisets inside h>=3 syndromes: {tot['qm']}/{tot['qt']} "
          f"({100*tot['qm']/max(tot['qt'],1):.1f}%)")


if __name__ == "__main__":
    main()
