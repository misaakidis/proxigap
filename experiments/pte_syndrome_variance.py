#!/usr/bin/env python3
"""The 8/14 anomaly, closed: the null was wrong, and the exact correction is the syndrome variance.

THE CHAIN, IN ORDER.

  1. The 14-prime sweep found non-block disjoint PTE pairs at 8 of 14 primes against a uniform-
     syndrome null of 1.34.  Chance refuted, universal construction refuted (6 primes have none).
  2. Cross-prime test (nonblock_pte_cross_prime.py): the solutions at different primes are DIFFERENT
     affine classes, and testing each solution at every other prime, each one works ONLY at its own
     prime.  So they are accidents -- p | Res(A,B) -- not identities over Z[zeta_n].
  3. So the uniform null should have been right.  It was not.  Therefore THE NULL IS WRONG, and
     pte_excess_is_weyl_mass.py says exactly how:

         R_a  =  sum_s N(s)^2  =  C(n,a)^2 / p^w  +  p^{-w} sum_{xi != 0} |E_a(xi)|^2
                                  \___________/      \______________________________/
                                   uniform null       nonneg -- the SYNDROME VARIANCE

     where N(s) = #{a-subsets of mu_n with syndrome s}.  Cauchy-Schwarz: any non-uniformity of the
     syndrome distribution INCREASES collisions.  The uniform null is a strict lower bound, always.

  4. So the question "what arithmetic condition on p makes the family appear?" is malformed.  The
     right question is quantitative: how big is the syndrome variance, and does it account for the
     factor ~6?  THAT is what this script measures -- exactly, at the deployed n = 32, w = 4, a = 10,
     without ever forming the p^4 xi-grid, by computing sum_s N(s)^2 from the census sort directly.

WHAT IS MEASURED, per prime:
     sum_s N(s)^2            the exact left-hand side of (2)
     M       = sum_s C(N(s),2)          exact # unordered colliding pairs
     M_null  = (C(n,a)^2 - C(n,a)) / (2 p^w)     the uniform model
     M / M_null                          the true inflation factor
     M_disj                              the subcount the sweep reported

If M/M_null is a smooth factor of the same size at ALL fourteen primes -- including the six with no
disjoint pair -- then "8/14" is ordinary fluctuation around a correctly normalised mean and there is
no conditional family, no arithmetic condition, nothing left to explain.

Usage:  python3 experiments/pte_syndrome_variance.py [--n 32 --w 4 --a 10]
"""

import argparse
import itertools
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from pte_on_mu_n import primitive_root  # noqa: E402


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def syndrome_stats(n, p, w, a):
    """Exact sum_s N(s)^2 and sum_s C(N,2).

    Memory-lean by design: the whole census is ONE packed uint64 key array (p^w < 2^63 for the
    parameters here), sorted in place.  The earlier lexsort-on-three-arrays path peaked near 4 GB at
    n=32,a=10 and was killing the container; this peaks at one 516 MB array.
    """
    assert p ** w < (1 << 62), "syndrome key would overflow uint64 packing"
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    mus = [pow(h, t, p) for t in range(n)]
    pw = np.array([[pow(x, r, p) for x in mus] for r in range(1, w + 1)], dtype=np.int64)
    ncomb = math.comb(n, a)
    key = np.empty(ncomb, dtype=np.uint64)
    pos, it, CH = 0, itertools.combinations(range(n), a), 1 << 20
    while True:
        blk = list(itertools.islice(it, CH))
        if not blk:
            break
        idx = np.array(blk, dtype=np.int64)
        acc = np.zeros(len(idx), dtype=np.int64)
        for r in range(w):
            acc = acc * p + pw[r][idx].sum(axis=1) % p
        key[pos:pos + len(idx)] = acc.astype(np.uint64)
        pos += len(idx)
        del idx, acc
    key.sort()
    brk = np.flatnonzero(np.diff(key)) + 1
    sizes = np.diff(np.concatenate(([0], brk, [ncomb]))).astype(np.int64)
    sumsq = int((sizes * sizes).sum())
    M = int((sizes * (sizes - 1) // 2).sum())
    return sumsq, M, int(sizes.size), int(sizes.max())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=32)
    ap.add_argument("--w", type=int, default=4)
    ap.add_argument("--a", type=int, default=10)
    ap.add_argument("--nprimes", type=int, default=14)
    args = ap.parse_args()
    n, w, a = args.n, args.w, args.a
    C = math.comb(n, a)
    ps = [q for q in range(n * n, 4 * n * n) if isprime(q) and (q - 1) % n == 0][: args.nprimes]

    print("=" * 108)
    print(f"Syndrome variance at n = {n}, w = {w}, a = {a}.   C(n,a) = {C}")
    print("R_a = sum_s N(s)^2 = C(n,a)^2/p^w  +  (syndrome variance).  Uniform null is a STRICT "
          "lower bound.")
    print("=" * 108)
    print(f"{'p':>6} {'sum N(s)^2':>14} {'uniform':>11} {'M (true)':>10} {'M_null':>9} "
          f"{'M/M_null':>9} {'#syndromes':>11} {'maxN':>5}")
    tot_M = tot_null = 0.0
    for p in ps:
        sumsq, M, nsyn, big = syndrome_stats(n, p, w, a)
        unif = C ** 2 / p ** w
        Mnull = (C ** 2 - C) / (2 * p ** w)
        tot_M += M
        tot_null += Mnull
        print(f"{p:>6} {sumsq:>14} {unif:>11.1f} {M:>10} {Mnull:>9.2f} {M/Mnull:>9.3f} "
              f"{nsyn:>11} {big:>5}")
        sys.stdout.flush()
    print(f"\n  totals over the {len(ps)} primes:  M = {tot_M:.0f}   M_null = {tot_null:.1f}   "
          f"inflation = {tot_M/tot_null:.3f}")
    print("\nREAD: if the inflation factor is the same size at every prime -- including the six with "
          "no\ndisjoint pair -- then 8/14 is fluctuation around a correctly normalised mean, and the "
          "'conditional\nfamily' reading dissolves.  If it spikes exactly at the eight, it does not.")


if __name__ == "__main__":
    main()
