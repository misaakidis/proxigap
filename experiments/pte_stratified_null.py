#!/usr/bin/env python3
"""The stratified null, with the strata counted correctly -- and it tracks the data.

CORRECTS A FALSE IMPLICATION.  pte_vanishing_stratum.py asserted that f_2 == 0 implies f_4 == 0,
and built the expectation on the nesting L2 subset L4.  That is FALSE.  In the F-framing, writing
F(X) = sum_i delta_i X^i with delta = 1_A - 1_B,

     f_r == 0 in Z[zeta_32]   <=>   Phi_{32/gcd(r,32)}  divides  F ,
     so   f_2 == 0 <=> Phi_16 | F      and      f_4 == 0 <=> Phi_8 | F ,

and Phi_16, Phi_8 are COPRIME -- no implication either way.  Concretely v8_j = (#{j}+#{j+8}) -
(#{j+4}+#{j+12}) while v16_j - v16_{j+4} = #{j} - #{j+8} - #{j+4} + #{j+12}: different signs, so v8
is not a linear function of v16.  Counted exactly, at size 10, |L2| = 334551392 but
|L2 n L4| = 6927008 -- only 2 percent of L2 lies in L4.

THE CORRECT STRATIFICATION.  Four disjoint strata, by which conditions are free:

     L2 n L4      f_2, f_4 both identities   ->  2 genuine conditions (r=1,3)   ->  p^-2
     L2 \ L4      only f_2                   ->  3 genuine conditions          ->  p^-3
     L4 \ L2      only f_4                   ->  3 genuine conditions          ->  p^-3
     rest         none                       ->  4 genuine conditions          ->  p^-4

Solutions come in dilation orbits of size n (or n/2), so the observable to compare against is the
expected number of ORBITS, = expected pairs / n.

WHY THIS IS THE ANSWER TO THE NON-DECAY.  The dominant term at large p is |L4 \ L2| / p^3 with
|L4| ~ 3.4e10, which is O(1) across the whole window and decays as p^-3, not p^-4.  The uniform
null's p^-4 decay was never the right rate because most of the solution mass sits on a stratum where
one condition is free.

Usage:  python3 experiments/pte_stratified_null.py
"""

import itertools
import math
import sys
from collections import defaultdict

N = 32
MEASURED_M = {1153: 752, 1217: 5040, 1249: 31152, 1409: 960, 1601: 720, 1697: 720,
              1889: 736, 2017: 720, 2081: 720, 2113: 4560, 2273: 4592, 2593: 752,
              2657: 1168, 2689: 752}
# directly measured D(a') accidents (non-coset), from pte_collision_decomposition.py
MEASURED_D = {(1153, 5): 0, (1153, 6): 0, (1153, 7): 0, (1153, 8): 0, (1153, 9): 0, (1153, 10): 32,
              (1217, 5): 0, (1217, 6): 0, (1217, 7): 0, (1217, 8): 32, (1217, 9): 32, (1217, 10): 32,
              (1601, 5): 0, (1601, 6): 0, (1601, 7): 0, (1601, 8): 0, (1601, 9): 0, (1601, 10): 0}


def strata_counts(a):
    """Exact |L2 n L4|, |L2|, |L4| for unordered disjoint a+a pairs in Z/32.

    fold-8 group j = fold-16 group j  union  fold-16 group (j+4), so one DP over 4 blocks of 8
    elements computes every stratum at once."""
    tabs = []
    for j in range(4):
        g16a = [(j, 1), (j + 16, 1), (j + 8, -1), (j + 24, -1)]
        g16b = [(j + 4, 1), (j + 20, 1), (j + 12, -1), (j + 28, -1)]
        w8 = [1, 1, 1, 1, -1, -1, -1, -1]
        t = {"l2": defaultdict(int), "l4": defaultdict(int), "both": defaultdict(int),
             "all": defaultdict(int)}
        for lab in itertools.product((0, 1, 2), repeat=8):
            al = sum(1 for x in lab if x == 1)
            be = sum(1 for x in lab if x == 2)
            if al > a or be > a:
                continue
            sa = [sum(w for (_, w), x in zip(g, l) if x == 1)
                  for g, l in ((g16a, lab[:4]), (g16b, lab[4:]))]
            sb = [sum(w for (_, w), x in zip(g, l) if x == 2)
                  for g, l in ((g16a, lab[:4]), (g16b, lab[4:]))]
            s8a = sum(w for w, x in zip(w8, lab) if x == 1)
            s8b = sum(w for w, x in zip(w8, lab) if x == 2)
            l2 = sa == sb
            l4 = s8a == s8b
            t["all"][(al, be)] += 1
            if l2:
                t["l2"][(al, be)] += 1
            if l4:
                t["l4"][(al, be)] += 1
            if l2 and l4:
                t["both"][(al, be)] += 1
        tabs.append(t)

    def conv(key):
        dp = {(0, 0): 1}
        for t in tabs:
            nd = defaultdict(int)
            for (al, be), c in dp.items():
                for (da, db), v in t[key].items():
                    if al + da <= a and be + db <= a:
                        nd[(al + da, be + db)] += c * v
            dp = nd
        return dp.get((a, a), 0) // 2

    return conv("both"), conv("l2"), conv("l4"), conv("all")


def main():
    w, amax = 4, 10
    print("=" * 104)
    print("Stratified null at n = 32, w = 4.  Strata by which f_r vanish IDENTICALLY in Z[zeta_32].")
    print("=" * 104)
    S = {}
    hdr = "|L2 \\ L4| (p^-3)"
    hdr2 = "|L4 \\ L2| (p^-3)"
    print(f"{'size':>5} {'|L2 n L4| (p^-2)':>17} {hdr:>18} {hdr2:>18} {'rest (p^-4)':>16}")
    for m in range(w + 1, amax + 1):
        both, l2, l4, alln = strata_counts(m)
        assert alln == math.comb(N, m) * math.comb(N - m, m) // 2, (m, alln)
        S[m] = (both, l2 - both, l4 - both, alln - l2 - l4 + both)
        print(f"{m:>5} {S[m][0]:>17} {S[m][1]:>16} {S[m][2]:>16} {S[m][3]:>16}")

    def expected_pairs(p, m):
        b, a2, a4, r = S[m]
        return b / p ** 2 + (a2 + a4) / p ** 3 + r / p ** 4

    print()
    print("Expected ORBITS (= expected pairs / n, since solutions come in dilation orbits of size n)")
    print(f"{'p':>6} " + " ".join(f"{'m=' + str(m):>8}" for m in range(w + 1, amax + 1))
          + f" {'total':>8} {'obs orbits':>11} {'uniform p^-4':>13}")
    tot_e = tot_o = 0.0
    ps = []
    for p in sorted(MEASURED_M):
        es = [expected_pairs(p, m) / N for m in range(w + 1, amax + 1)]
        eu = sum(math.comb(N, m) * math.comb(N - m, m) / 2 / p ** 4
                 for m in range(w + 1, amax + 1)) / N
        obs = 1 if MEASURED_M[p] > 720 else 0
        tot_e += sum(es)
        tot_o += obs
        ps.append(1 - math.exp(-sum(es)))
        print(f"{p:>6} " + " ".join(f"{e:>8.3f}" for e in es)
              + f" {sum(es):>8.3f} {obs:>11} {eu:>13.3f}")
        sys.stdout.flush()
    dist = [1.0]
    for q in ps:
        nd = [0.0] * (len(dist) + 1)
        for i, v in enumerate(dist):
            nd[i] += v * (1 - q)
            nd[i + 1] += v * q
        dist = nd
    k = int(tot_o)
    print()
    print(f"  E[# primes with an accident] stratified = {sum(ps):.2f} of 14      observed = {k}")
    print(f"  P(X >= {k}) under the stratified null   = {sum(dist[k:]):.3f}")
    print(f"  (the uniform p^-4 null gave 2.20 and P = 1.9e-7)")

    print()
    print("Per-size check against directly measured D(a') accidents:")
    print(f"{'p':>6} {'m':>3} {'expected pairs':>15} {'measured':>9}")
    for (p, m), d in sorted(MEASURED_D.items()):
        print(f"{p:>6} {m:>3} {expected_pairs(p, m):>15.2f} {d:>9}")


if __name__ == "__main__":
    main()
