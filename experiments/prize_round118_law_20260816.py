#!/usr/bin/env python3
"""ROUND 118b -- the exact law for the top-rung family as a function of the number
of antipodal pairs in the evaluation domain.

An s-subset of a domain with m antipodal pairs and n-2m unpaired elements splits
as: j FULL pairs (sum 0) plus s-2j elements drawn from the unpaired part and the
broken halves.  The full-pair part is free; the rest fixes the class.  So a class
contains at least C(m, j) subsets, for every admissible j, and

    maxclass(m) = max { C(m,j) : max(0, (s-n+2m)/2) <= j <= min(m, s/2) }  +  O(background)

The lower limit is "there must be enough non-full-pair elements to fill s-2j
slots": s - 2j <= n - 2m.  At m = n/2 the range collapses to j = s/2 and the law
returns the crystal C(n/2, s/2).
"""
import sys
from math import comb, log2
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, primitive_root
from prize_round117_rung_domains_20260816 import maxclass
from prize_round118_interpolation_20260816 import domain_with_m_pairs


def law(n, s, m):
    lo = max(0, (s - n + 2 * m + 1) // 2)
    hi = min(m, s // 2)
    if lo > hi:
        return 0
    return max(comb(m, j) for j in range(lo, hi + 1))


def main():
    rng = np.random.default_rng(1188)
    print("=" * 88)
    print("118b. THE LAW  maxclass(m) = max_j C(m,j)  OVER THE ADMISSIBLE RANGE")
    print("=" * 88)
    ok = bad = 0
    for (n, s, p) in ((16, 8, 199921), (16, 8, 95633), (20, 10, 97001), (24, 12, 90001)):
        if not is_prime(p) or (p - 1) % n:
            continue
        print(f"\n  n={n} s={s} p={p}   background C(n,s)/p = {comb(n,s)/p:.3f}")
        print(f"{'m':>4} {'law':>10} {'measured (4 draws)':>22} {'match?':>8}")
        for m in range(0, n // 2 + 1):
            pred = law(n, s, m)
            vals = []
            for _ in range(4):
                L = domain_with_m_pairs(p, n, m, rng)
                vals.append(maxclass(L, s, p)[0])
            lo, hi = min(vals), max(vals)
            hit = (lo == pred) or (pred <= hi and pred >= lo)
            near = abs(lo - pred) <= max(2, comb(n, s) / p * 3)
            mark = "exact" if lo == pred else ("ok" if near else "MISS")
            if mark == "MISS":
                bad += 1
            else:
                ok += 1
            print(f"{m:4d} {pred:10d} {f'{lo}..{hi}':>22} {mark:>8}")
    print(f"\n  cells matching the law (exact or within the background): {ok}, misses: {bad}")

    print()
    print("=" * 88)
    print("  AT THE PRIZE: how much de-symmetrisation does derandomisation need?")
    print("=" * 88)
    n, s = 256, 130
    print(f"{'pairs broken t':>15} {'m = 128-t':>10} {'maxclass(m)':>16} {'log2':>9}")
    for t in (0, 1, 2, 32, 63, 64, 96, 120, 126, 127, 128):
        m = n // 2 - t
        v = law(n, s, m)
        print(f"{t:15d} {m:10d} {('%.4g' % v):>16} {log2(v) if v else 0:9.2f}")
    print()
    print("  R94 section B counted only the whole-pair term C(m, s/2), which hits 1 at")
    print("  m = s/2 = 65, i.e. after breaking 63 pairs.  The law says the MIXED subsets")
    print("  keep the family at 2^61.3 there -- so 63 broken pairs does NOT reach the")
    print("  random baseline.  Essentially every pair must be broken.")
    print()
    pn, lp = 256, 255.0
    print(f"  And a random n-subset of F_p^*: E[#antipodal pairs] = n^2/(4(p-1))"
          f" = 2^{2*log2(pn) - 2 - lp:.1f} -- so m = 0 with probability 1 - 2^-{lp - 2*log2(pn) + 2:.0f}.")
    print("  [GGSW26] Thm 1.2 ('RS codes with random evaluation points') therefore holds on")
    print("  a set of domains that excludes every FRI domain, for this one structural reason.")


if __name__ == "__main__":
    main()
