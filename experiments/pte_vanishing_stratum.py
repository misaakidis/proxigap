#!/usr/bin/env python3
"""The accident residual explained: solutions live where some conditions are CYCLOTOMIC IDENTITIES.

THE OBSERVATION THAT FORCED THIS.  Accidental (non-coset) PTE solutions on mu_32 at w=4 occur at
10 of 14 window primes against an all-sizes uniform expectation of 2.20, and their rate does not
decay where the null decays as p^-4.  A non-decaying rate under a p^-w null is the signature of
solutions living on a locus of LOWER CODIMENSION than w.  Computing the object rather than guessing:

  For a pair (A,B) the r-th condition is  f_r(X) := sum_{i in A} X^{ri} - sum_{i in B} X^{ri}  ==  0
  in Z[zeta_32] = Z[X]/(X^16+1).  Factoring the norms N(f_r) of the solutions actually found:

     found at p=1153, |A|=10 :  f_2 == 0 and f_4 == 0 IDENTICALLY   -> only r=1,3 are mod-p conditions
     found at p=1217, |A|= 8 :  f_2 == 0 and f_4 == 0 IDENTICALLY
     found at p=1217, |A|= 9 :  f_4 == 0 IDENTICALLY
     found at p=2113, |A|= 8 :  f_4 == 0 IDENTICALLY

  So these are not codimension-4 accidents at all.  They sit on a p-INDEPENDENT combinatorial locus
  where the even conditions are free, and only 2 or 3 conditions are genuine.  Null p^-2 or p^-3.

THE LOCUS, DERIVED.  f_2 = 0 asks  sum_{i in A} zeta_16^i = sum_{i in B} zeta_16^i  in Z[zeta_16],
where zeta_16^8 = -1.  So it is NOT plain multiset equality mod 16 -- the relation folds with a sign.
Group the 32 exponents into 8 classes j = 0..7, class j being {j, j+16} with weight +1 and
{j+8, j+24} with weight -1.  Writing a_j(S) for S's signed count in class j,

     f_2 == 0   <=>   a_j(A) = a_j(B)  for all j = 0..7        [8 independent group conditions]
     f_4 == 0   <=>   the same with 4 classes of 8 (mod 8 folding)   [implied by f_2 == 0]

Because the classes are disjoint blocks of the 32 exponents, the count of pairs on the locus factors
over groups and is computable EXACTLY by a small dynamic program -- no enumeration of C(32,10).

WHAT THIS SCRIPT DOES.  Counts |L2| and |L4| exactly, forms the corrected expectation

     E[accidents]  =  |L2| / p^2  +  (|L4| - |L2|) / p^3  +  (all pairs - |L4|) / p^4

and compares it with the measured accident counts M - 720 at all fourteen window primes.  If the
stratum is the mechanism, the corrected null tracks the data and the p^-4 null does not.

Usage:  python3 experiments/pte_vanishing_stratum.py
"""

import argparse
import itertools
import math
import sys
from collections import defaultdict


def groups(n, fold):
    """Partition Z/n into classes with signs: class j = {i : i = j mod fold} weight +1,
    {i : i = j+fold/2 mod fold} weight -1.  Returns list of (elements, signs)."""
    half = fold // 2
    out = []
    for j in range(half):
        elems, sgn = [], []
        for i in range(n):
            if i % fold == j:
                elems.append(i)
                sgn.append(+1)
            elif i % fold == j + half:
                elems.append(i)
                sgn.append(-1)
        out.append((elems, sgn))
    return out


def count_locus(n, a, fold):
    """Exact # of UNORDERED pairs {A,B} of disjoint a-subsets of Z/n with equal signed profile."""
    gs = groups(n, fold)
    # per group: dict (alpha, beta) -> count of labellings with signed A-count == signed B-count
    tables = []
    for elems, sgn in gs:
        k = len(elems)
        t = defaultdict(int)
        for lab in itertools.product((0, 1, 2), repeat=k):   # 0 none, 1 A, 2 B
            al = sum(1 for x in lab if x == 1)
            be = sum(1 for x in lab if x == 2)
            sa = sum(s for x, s in zip(lab, sgn) if x == 1)
            sb = sum(s for x, s in zip(lab, sgn) if x == 2)
            if sa == sb:
                t[(al, be)] += 1
        tables.append(t)
    dp = {(0, 0): 1}
    for t in tables:
        nd = defaultdict(int)
        for (al, be), c in dp.items():
            for (da, db), v in t.items():
                if al + da <= a and be + db <= a:
                    nd[(al + da, be + db)] += c * v
        dp = nd
    ordered = dp.get((a, a), 0)
    return ordered // 2          # unordered; A != B is automatic since they are disjoint and a >= 1


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


MEASURED_M = {1153: 752, 1217: 5040, 1249: 31152, 1409: 960, 1601: 720, 1697: 720,
              1889: 736, 2017: 720, 2081: 720, 2113: 4560, 2273: 4592, 2593: 752,
              2657: 1168, 2689: 752}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=32)
    ap.add_argument("--w", type=int, default=4)
    ap.add_argument("--a", type=int, default=10)
    args = ap.parse_args()
    n, w, a = args.n, args.w, args.a

    print("=" * 100)
    print(f"The vanishing stratum at n = {n}, w = {w}.  |L2| : f_2 == 0 identically (fold 16);  "
          f"|L4| : f_4 == 0 (fold 8).")
    print("=" * 100)
    print(f"{'size':>5} {'all disjoint pairs':>19} {'|L4| (f_4 free)':>17} {'|L2| (f_2,f_4 free)':>21}"
          f" {'|L2|/all':>10}")
    L2, L4, ALL = {}, {}, {}
    for m in range(w + 1, a + 1):
        ALL[m] = math.comb(n, m) * math.comb(n - m, m) // 2
        L4[m] = count_locus(n, m, 8)
        L2[m] = count_locus(n, m, 16)
        print(f"{m:>5} {ALL[m]:>19} {L4[m]:>17} {L2[m]:>21} {L2[m]/ALL[m]:>10.2e}")

    print()
    print("Corrected expectation, summed over sizes and weighted by the (*) multipliers")
    print("  C(n-2m, a-m):   E = sum_m [ |L2|/p^2 + (|L4|-|L2|)/p^3 + (ALL-|L4|)/p^4 ] * mult(m)")
    print()
    print(f"{'p':>6} {'measured M-720':>15} {'E uniform p^-4':>15} {'E corrected':>13} "
          f"{'corrected/uniform':>18}")
    for p in sorted(MEASURED_M):
        eu = ec = 0.0
        for m in range(w + 1, a + 1):
            mult = math.comb(n - 2 * m, a - m) if n - 2 * m >= a - m else 0
            eu += ALL[m] / p ** w * mult
            ec += (L2[m] / p ** 2 + (L4[m] - L2[m]) / p ** 3
                   + (ALL[m] - L4[m]) / p ** 4) * mult
        print(f"{p:>6} {MEASURED_M[p]-720:>15} {eu:>15.1f} {ec:>13.1f} {ec/eu:>18.1f}")
        sys.stdout.flush()

    print()
    print("Also: expected number of ORBITS (dilation orbits have size n or n/2), corrected vs uniform")
    print(f"{'p':>6} {'obs orbits*':>12} {'E orbits uniform':>17} {'E orbits corrected':>19}")
    for p in sorted(MEASURED_M):
        eu = sum(ALL[m] / p ** w for m in range(w + 1, a + 1)) / n
        ec = sum(L2[m] / p ** 2 + (L4[m] - L2[m]) / p ** 3 + (ALL[m] - L4[m]) / p ** 4
                 for m in range(w + 1, a + 1)) / n
        print(f"{p:>6} {'1' if MEASURED_M[p] > 720 else '0':>12} {eu:>17.3f} {ec:>19.3f}")
    print("\n  * 'obs orbits' is 1 if the prime carries any accident at any size, 0 otherwise.")


if __name__ == "__main__":
    main()
