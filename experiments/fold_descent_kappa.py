#!/usr/bin/env python3
"""The fold-descent identity  R_3 = sum_{(w,w') in V} kappa(w,w')  -- verify and profile kappa.

Split mu_n by the fold: R = {g^i : 0 <= i < n/2} is a set of representatives, mu_n = R u (-R),
and squaring is a bijection R -> mu_{n/2}.  Every x in mu_n is uniquely eps*w with w in R,
eps = +-1, and x^2 = w^2 depends ONLY on w.  Hence for a 6-tuple (x;y) = (eps.w ; delta.w'):

    sum x_j^2 = sum y_j^2   <=>   sum w_j^2 = sum w'_j^2       (level-1 condition FOLDS, signless)
    sum x_j   = sum y_j     <=>   sum eps_j w_j = sum delta_j w'_j   (signs are the only freedom)

giving the EXACT identity

    R_3 = sum_{(w,w') in V} kappa(w,w') ,
      V       = {(w,w') in R^3 x R^3 : sum w_j^2 = sum w'_j^2}
      kappa   = #{(eps,delta) in {+-1}^3 x {+-1}^3 : sum eps_j w_j = sum delta_j w'_j}  in {0,2,...,64}

This converts a TWO-condition count at tower level v into a ONE-condition count at level v-1,
weighted by a bounded local factor -- a signed-subset-sum (Erdos-Littlewood-Offord) quantity.

The DIAGONAL of V (w' a permutation of w) has kappa >= 2 for free (all-plus signing), and that is
exactly the D_3 main term.  Exc is the OFF-DIAGONAL contribution.  So Conj:SA becomes:

    sum over OFF-DIAGONAL (w,w') in V of kappa(w,w')  =  O(n^3) .

This script (1) verifies the identity against R_3 computed directly, and (2) profiles kappa on and
off the diagonal, which is what decides whether the anticoncentration route is worth pursuing.

Usage: python3 experiments/fold_descent_kappa.py [n ...]
"""
import sys, os
from collections import defaultdict
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from window_sum_numpy import isprime, mu, R3

SIGNS3 = list(product((1, -1), repeat=3))


def profile(n, p, verbose=True):
    U = mu(n, p)
    Rrep = [int(U[i]) for i in range(n // 2)]          # representatives
    m = n // 2

    # group triples of representatives by sum of squares
    buckets = defaultdict(list)
    for i in range(m):
        for j in range(i, m):
            for k in range(j, m):
                s = (Rrep[i] ** 2 + Rrep[j] ** 2 + Rrep[k] ** 2) % p
                buckets[s].append((i, j, k))

    total = 0
    diag_total = 0
    off_total = 0
    off_pairs = 0
    off_nonzero = 0
    hist = defaultdict(int)

    for s, lst in buckets.items():
        for a in range(len(lst)):
            for b in range(len(lst)):
                Ta, Tb = lst[a], lst[b]
                wa = [Rrep[t] for t in Ta]
                wb = [Rrep[t] for t in Tb]
                # kappa: count sign pairs.  ORDERED triples: each unordered triple (i<=j<=k)
                # stands for o(T) ordered ones; weight accordingly.
                oa = 6 if len(set(Ta)) == 3 else (3 if len(set(Ta)) == 2 else 1)
                ob = 6 if len(set(Tb)) == 3 else (3 if len(set(Tb)) == 2 else 1)
                k = 0
                for e in SIGNS3:
                    lhs = (e[0] * wa[0] + e[1] * wa[1] + e[2] * wa[2]) % p
                    for d in SIGNS3:
                        rhs = (d[0] * wb[0] + d[1] * wb[1] + d[2] * wb[2]) % p
                        k += (lhs == rhs)
                contrib = k * oa * ob
                total += contrib
                if Ta == Tb:
                    diag_total += contrib
                else:
                    off_total += contrib
                    off_pairs += oa * ob
                    off_nonzero += (k > 0) * oa * ob
                    hist[k] += oa * ob

    if verbose:
        D3 = 6 * n ** 3 - 9 * n ** 2 + 4 * n
        direct = R3(n, p)
        print(f"  n={n:4d} p={p:7d}   identity: sum_V kappa = {total:12d}   R_3 direct = {direct:12d}"
              f"   {'MATCH' if total == direct else 'MISMATCH'}")
        print(f"        D_3 = {D3:12d}   Exc = {direct-D3:10d}")
        print(f"        same-multiset part (w'=w) = {diag_total:12d}"
              f"   off-part = {off_total:12d}")
        print(f"        off-diagonal ordered pairs in V = {off_pairs:12d}"
              f"   with kappa>0 : {off_nonzero} ({100*off_nonzero/max(1,off_pairs):.4f} %)")
        print(f"        kappa histogram (off-diagonal, weighted): "
              f"{dict(sorted((k,v) for k,v in hist.items() if k))}")
        # heuristic: a random 6-tuple admits a vanishing signing with prob ~ 64/p
        print(f"        heuristic P(kappa>0) = 64/p = {64/p:.6f} ; "
              f"measured = {off_nonzero/max(1,off_pairs):.6f} ; "
              f"ratio = {(off_nonzero/max(1,off_pairs))/(64/p):.2f}")
    return total


def main(ns):
    for n in ns:
        p = next(q for q in range(n * n + 1, 4 * n * n, n) if isprime(q))
        profile(n, p)
        # a second prime, ideally one with nonzero Exc
        for q in range(p + n, 4 * n * n, n):
            if isprime(q) and R3(n, q) - (6 * n**3 - 9 * n**2 + 4 * n) > 0:
                profile(n, q)
                break


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [32])
