#!/usr/bin/env python3
"""ROUND 84b -- is the most populated subset-sum class the CRYSTAL class?

R83 section 4 reduced the next rung of the attack ladder to a single question:

    max_lambda #{ S subset mu_n, |S| = r : sum_{a in S} a = lambda }  >=  eps* |F| ?

with the antipodal (crystal) class at lambda = 0 supplying C(n/2, r/2).  Over Q,
Lam-Leung for mu_{2^a} says unions of antipodal pairs are the ONLY vanishing 0/1
sums, so lambda = 0 should be the unique over-populated class -- but that is
characteristic zero, and KKH's resultant certificate needs p > n^{n/2}, which
the prize's p ~ 2^255 does NOT satisfy at n = 256.  So: measure it.

Exact, by a dynamic program over F_p (counts by (size, sum)); no sampling.
"""
from math import comb

import numpy as np


def isprime(m):
    if m < 2:
        return False
    i = 2
    while i * i <= m:
        if m % i == 0:
            return False
        i += 1
    return True


def primitive_nth_root(p, n):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n // 2, p) != 1:
            return z
    raise RuntimeError


def class_counts(n, r, p):
    """dp[j][v] = # of j-subsets of mu_n whose sum is v mod p.  Exact."""
    z = primitive_nth_root(p, n)
    vals = [pow(z, i, p) for i in range(n)]
    dp = np.zeros((r + 1, p), dtype=np.int64)
    dp[0, 0] = 1
    for v in vals:
        for j in range(min(r, n), 0, -1):
            dp[j] += np.roll(dp[j - 1], v)
    assert dp[r].sum() == comb(n, r), "dp lost mass"
    return dp[r]


def exceptional_scan(n, r, npr=60):
    """how often does count(0) EXCEED the crystal, i.e. how often does a
    non-antipodal subset sum vanish mod p?  Those p are the exceptional primes
    of ORCH_exceptional_primes_analysis; everywhere else Lam-Leung's
    characteristic-zero rigidity survives verbatim."""
    crystal = comb(n // 2, r // 2)
    total = comb(n, r)
    print(f"\n  ---- exceptional-prime scan, n={n} r={r} "
          f"(crystal={crystal:,}, C(n,r)={total:,}) ----")
    print(f"  {'p':>9} {'avg=C/p':>10} {'count(0)':>10} {'excess':>9} "
          f"{'2nd largest':>12} {'max/2nd':>9}")
    k, seen, exc = 1, 0, 0
    while seen < npr and k < 400000:
        p = k * n + 1
        k += 1
        if not isprime(p) or p < total // max(crystal, 1):
            continue
        cnt = class_counts(n, r, p)
        c0 = int(cnt[0])
        cnt2 = cnt.copy()
        cnt2[0] = -1
        second = int(cnt2.max())
        seen += 1
        exc += (c0 > crystal)
        if seen <= 12 or c0 > crystal:
            print(f"  {p:>9} {total/p:>10.2f} {c0:>10,} "
                  f"{c0 - crystal:>9,} {second:>12,} "
                  f"{c0/max(second,1):>9.2f}"
                  + ("   <-- EXCEPTIONAL" if c0 > crystal else ""))
    print(f"  -> {exc}/{seen} primes exceptional; on the other "
          f"{seen-exc} the max class is EXACTLY the crystal.")


def main():
    print("=" * 96)
    print("ROUND 84b -- the most populated subset-sum class of mu_n in F_p")
    print("=" * 96)
    print(f"  {'n':>4} {'r':>4} {'p':>8} {'C(n,r)':>14} {'average':>12} "
          f"{'crystal C(n/2,r/2)':>19} {'MAX':>12} {'argmax':>8} "
          f"{'max/crystal':>12} {'verdict':>22}")
    for n, r in ((16, 10), (16, 8), (32, 18), (32, 16)):
        crystal = comb(n // 2, r // 2)
        total = comb(n, r)
        # sweep p upward past the point where the crystal beats the average
        ps = []
        k = 1
        while len(ps) < 4 and k < 200000:
            q = k * n + 1
            k += 1
            if isprime(q) and q > total // max(crystal, 1):
                ps.append(q)
        for p in ps:
            cnt = class_counts(n, r, p)
            mx = int(cnt.max())
            am = int(cnt.argmax())
            at0 = int(cnt[0])
            verdict = ("CRYSTAL is the max" if am == 0 and mx == crystal
                       else f"max at lambda={am}" if am != 0
                       else "lambda=0 but != crystal")
            print(f"  {n:>4} {r:>4} {p:>8} {total:>14,} {total/p:>12.2f} "
                  f"{crystal:>19,} {mx:>12,} {am:>8} "
                  f"{mx/max(crystal,1):>12.4f} {verdict:>22}"
                  + ("" if at0 == crystal else f"  [count(0)={at0:,}]"))
        print()


if __name__ == "__main__":
    main()
    exceptional_scan(16, 8)
    exceptional_scan(16, 10)
