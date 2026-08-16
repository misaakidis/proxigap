#!/usr/bin/env python3
"""ROUND 117b -- what actually makes the top rung work: multiplicativity, or just
the involution?

The top rung of the ladder needs one pinned condition and a family of s-subsets
of the domain L with a common value of  sum_{v in S} v.  So the measurable object
is
        M(L, s) := max_lambda #{ S subset L : |S| = s, sum_{v in S} v = lambda }.

READING_THE_BAND says L = mu_n wins because it is a subgroup.  But the crystal
C(n/2, s/2) comes from the ANTIPODAL pairing v <-> -v, which needs only
-1 in L.  So compare three domains at the same (n, s, p):

    (a) mu_n            -- multiplicative subgroup (has -1, and the whole chain)
    (b) A u (-A)        -- random but closed under negation (involution only)
    (c) random L        -- generic

If (b) matches (a), the top rung is bought by the involution alone, and the
subgroup chain only buys the deeper rungs.
"""
import sys
from math import comb, log2
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, primitive_root


def maxclass(L, s, p):
    """max_lambda #{S subset L, |S|=s, sum S = lambda}, exact, by DP over F_p."""
    dp = np.zeros((s + 1, p), dtype=np.int64)
    dp[0, 0] = 1
    for v in L:
        for kk in range(min(s, len(L)) - 1, -1, -1):
            if dp[kk].any():
                dp[kk + 1] += np.roll(dp[kk], int(v) % p)
    return int(dp[s].max()), int(dp[s][0])


def main():
    rng = np.random.default_rng(117)
    print("=" * 104)
    print("117b. WHAT BUYS THE TOP RUNG: multiplicativity, or just -1 in the domain?")
    print("=" * 104)
    for n in (16, 24, 32):
        s = n // 2 + 1 if (n // 2) % 2 == 0 else n // 2
        s = n // 2                      # even s so the antipodal crystal exists
        crystal = comb(n // 2, s // 2)
        print(f"\n  n={n}, s={s}:   antipodal crystal C({n//2},{s//2}) = {crystal};"
              f"   C(n,s) = {comb(n,s):,}")
        print(f"{'p':>8} {'C(n,s)/p':>10} {'mu_n':>10} {'sym A u -A':>22}"
              f" {'generic L':>22}")
        ps = [q for q in range(n * 40, n * 40 + 40 * n, n) if is_prime(q + 1)]
        ps = [q + 1 for q in range(n, 200000, n) if is_prime(q + 1)]
        picks = [ps[len(ps) // 8], ps[len(ps) // 3], ps[2 * len(ps) // 3], ps[-1]]
        for p in picks:
            g = primitive_root(p)
            a = pow(g, (p - 1) // n, p)
            mu = [pow(a, i, p) for i in range(n)]
            m_mu, _ = maxclass(mu, s, p)
            sym, gen = [], []
            for _ in range(6):
                A = rng.choice(np.arange(1, p), size=n // 2, replace=False)
                while len(set(list(A) + [(-int(x)) % p for x in A])) < n:
                    A = rng.choice(np.arange(1, p), size=n // 2, replace=False)
                Ls = [int(x) for x in A] + [(-int(x)) % p for x in A]
                sym.append(maxclass(Ls, s, p)[0])
                Lg = [int(x) for x in rng.choice(np.arange(1, p), size=n, replace=False)]
                gen.append(maxclass(Lg, s, p)[0])
            print(f"{p:8d} {comb(n,s)/p:10.1f} {m_mu:10d}"
                  f" {f'{min(sym)}..{max(sym)} (med {int(np.median(sym))})':>22}"
                  f" {f'{min(gen)}..{max(gen)} (med {int(np.median(gen))})':>22}")
    print()
    print("  If the 'sym' column tracks mu_n and the 'generic' column tracks C(n,s)/p,")
    print("  then the top rung is bought by the INVOLUTION alone, not by the subgroup.")


if __name__ == "__main__":
    main()
