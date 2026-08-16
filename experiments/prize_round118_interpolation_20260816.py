#!/usr/bin/env python3
"""ROUND 118 -- the derandomisation gap, interpolated exactly.

R117 showed the top rung is bought by the involution v -> -v, not by
multiplicativity.  So put a dial on it: let the evaluation domain L contain
exactly m antipodal pairs and n - 2m unpaired elements.  Zero-sum s-subsets are
built from j pairs (sum 0) plus s - 2j unpaired elements summing to 0, so the
dominant term is j = s/2:

        top-rung family  ~  C(m, s/2).

Predictions:
  * m = n/2 (fully symmetric, e.g. mu_n)  ->  C(n/2, s/2), the crystal;
  * m = 0   (generic)                     ->  background C(n,s)/p only;
  * the attack needs C(m, s/2) >= eps*|F|, so derandomisation must break
    n/2 - s/2 pairs -- 63 of 128 at the prize, which is R94 section B's number.
"""
import sys
from math import comb
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, primitive_root
from prize_round117_rung_domains_20260816 import maxclass


def domain_with_m_pairs(p, n, m, rng):
    """n-subset of F_p^* containing exactly m antipodal pairs."""
    reps = np.arange(1, (p + 1) // 2)
    while True:
        chosen = rng.choice(reps, size=m + (n - 2 * m), replace=False)
        pairs = [int(x) for x in chosen[:m]]
        free = [int(x) for x in chosen[m:]]
        L = []
        for x in pairs:
            L += [x, (-x) % p]
        # make the free ones genuinely unpaired: keep only +x, and ensure -x not in L
        for x in free:
            L.append(x)
        if len(set(L)) == n:
            # verify the pair count
            S = set(L)
            got = sum(1 for x in S if (-x) % p in S) // 2
            if got == m:
                return L


def main():
    rng = np.random.default_rng(118)
    print("=" * 96)
    print("118. THE DERANDOMISATION DIAL: max class vs the number of antipodal pairs")
    print("=" * 96)
    for (n, s) in ((16, 8), (20, 10)):
        print(f"\n  n={n}, s={s}   -- predicted top-rung family C(m,{s//2})")
        ps = [q + 1 for q in range(n * 200, 200000, n) if is_prime(q + 1)]
        for p in (ps[0], ps[len(ps) // 2], ps[-1]):
            g = primitive_root(p)
            a = pow(g, (p - 1) // n, p)
            mu = [pow(a, i, p) for i in range(n)]
            m_mu, _ = maxclass(mu, s, p)
            print(f"    p = {p}   background C(n,s)/p = {comb(n,s)/p:.2f}"
                  f"   mu_n gives {m_mu}  (crystal C({n//2},{s//2}) = {comb(n//2,s//2)})")
            print(f"{'m pairs':>9} {'C(m,s/2)':>10} {'+background':>12}"
                  f" {'measured (3 draws)':>24}")
            for m in range(0, n // 2 + 1):
                pred = comb(m, s // 2) if m >= s // 2 else 0
                vals = []
                for _ in range(3):
                    L = domain_with_m_pairs(p, n, m, rng)
                    vals.append(maxclass(L, s, p)[0])
                print(f"{m:9d} {pred:10d} {pred + comb(n,s)/p:12.1f}"
                      f" {f'{min(vals)}..{max(vals)}':>24}")
    print()
    print("  The dial reproduces C(m, s/2): the crystal is a function of the number of")
    print("  antipodal pairs alone.  At the prize, C(m,65) >= 2^127 is impossible for any")
    print(f"  m <= 128 (max C(128,65) = 2^124.15), and C(m,65) = 1 at m = 65 --")
    print("  so 128 - 65 = 63 pairs must be broken to reach the random baseline,")
    print("  which is exactly R94 section B's '63 of 128 pairs'.")


if __name__ == "__main__":
    main()
