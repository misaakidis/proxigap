#!/usr/bin/env python3
"""ROUND 111 part G -- the exact weighted-ternary formula for EVERY class.

Claim (111.G).  For s even (the prize has s = 130) and h = n/2,

    N(lambda) = sum over u in {-1,0,1}^h with sum_i u_i alpha^i = lambda
                and k(u) = #nonzeros(u) congruent to s mod 2,
                of   W(k(u)),   W(k) := C(h - k, (s - k)/2).

Reason: for S subset mu_n of size s, sum_S v = sum_i u_i(S) alpha^i where
u_i(S) = [alpha^i in S] - [-alpha^i in S]; the pairs with u_i = 0 are either
wholly in or wholly out of S, and exactly (s-k)/2 of the h-k of them are in.

Consequences tested here:
  * crystal = W(0) is the u=0 term and occurs only at lambda = 0;
  * ONLY weights k = s (mod 2) matter -- at the prize, only EVEN weights;
  * W(k)/W(0) decays like 2^{-k}, so a relation of weight k contributes
    2^{-k} of a crystal: the max-class law does NOT need "no relations",
    it needs "no syndrome class with weighted ternary mass > W(0)".
"""
import sys
from math import comb, log2
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import (  # noqa: E402
    is_prime, class_counts, setup)


def ternary_syndromes(h, p, alpha):
    """arrays (syndrome, weight) over all 3^h ternary vectors."""
    pw = np.array([pow(alpha, i, p) for i in range(h)], dtype=np.int64)
    syn = np.zeros(1, dtype=np.int64)
    wt = np.zeros(1, dtype=np.int8)
    for i in range(h):
        syn = np.concatenate([syn, (syn + pw[i]) % p, (syn - pw[i]) % p])
        wt = np.concatenate([wt, wt + 1, wt + 1])
    return syn, wt


def weighted_classes(h, s, p, syn, wt):
    W = np.zeros(h + 1, dtype=np.int64)
    for k in range(h + 1):
        if (k % 2) == (s % 2) and 0 <= (s - k) // 2 <= h - k:
            W[k] = comb(h - k, (s - k) // 2)
    acc = np.zeros(p, dtype=np.int64)
    np.add.at(acc, syn, W[wt])
    return acc


def main():
    print("=" * 96)
    print("G. THE WEIGHTED-TERNARY FORMULA, verified class by class")
    print("=" * 96)
    n = 16
    h, s = n // 2, n // 2
    cry = comb(h, s // 2)
    print(f"  n={n}, s={s}, crystal W(0)=C({h},{s//2})={cry};  "
          f"W(k) for k=0,2,..: "
          + " ".join(str(comb(h - k, (s - k) // 2)) for k in range(0, s + 1, 2)))
    print()
    print(f"{'p':>7} {'exact?':>7} {'N(0)':>8} {'maxN':>8} {'argmax':>8}"
          f" {'maxN/cry':>9} {'max_{l!=0}/cry':>15} {'#relations':>11}"
          f" {'min wt':>7} {'parities':>10}")
    ps = [q for q in range(17, 4000, 16) if is_prime(q)]
    n_law_fail = 0
    for p in ps:
        alpha, _ = setup(n, p)
        syn, wt = ternary_syndromes(h, p, alpha)
        acc = weighted_classes(h, s, p, syn, wt)
        N = class_counts(n, s, p, alpha)
        ok = bool(np.array_equal(acc, N))
        mx = int(N.max())
        arg = int(N.argmax())
        nz = N.copy()
        nz[0] = 0
        rel = (syn == 0) & (wt > 0)
        wts = sorted(set(wt[rel].tolist()))
        if not ok:
            n_law_fail += 1
        print(f"{p:7d} {str(ok):>7} {int(N[0]):8d} {mx:8d} {arg:8d}"
              f" {mx/cry:9.4f} {int(nz.max())/cry:15.4f} {int(rel.sum()):11d}"
              f" {(min(wts) if wts else 0):7d} {str(wts[:5]):>10}")
    print(f"\n  formula mismatches: {n_law_fail} of {len(ps)}")
    print("  (argmax = 0 in every row means the max-class law holds even at"
          " the exceptional primes.)")


if __name__ == "__main__":
    main()
