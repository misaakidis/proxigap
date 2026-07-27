#!/usr/bin/env python3
"""Does KSV Thm 1.2's h-family ever contain more than one collision?

KSV Thm 1.2 bounds  sum_{k=1..h} #{(u,v) in G^2 : P_k(u,v)=0}  by  12mn(m+n) g h^{2/3} t^{2/3},
but eq. (1.10) FORCES the P_k to be dilates of a single P:   P_k(X,Y) = P(lam_k X, mu_k Y),
pairwise G-independent (i.e. lam_k/lam_j not in G).

For our curve  P_z(X,Y) = Y - X^3 + e1 X^2 - e2 X  the dilate P(lam X, mu Y) is proportional to
P_z' with z' = (e1/lam, e2/lam^2) -- forced mu = lam^3.  So:

    the admissible h-family through z  =  the syndromes on the line   j := e1^2/e2 = const,
    one representative per mu_n-coset of lam, i.e. one per ROTATION ORBIT.

(j is rotation-invariant: (w e1)^2/(w^2 e2) = e1^2/e2.  So a j-line is a union of ~ (p-1)/n
rotation orbits, and the KSV family picks h <= sqrt(n) of them.)

So the ONLY way the systems lever can bite is if collision syndromes CONCENTRATE on few j-lines.
This script measures that, over full windows.

Reports, per n:
  * collision rotation orbits  (g(z) >= 2, i.e. two distinct multisets share a syndrome)
  * how many distinct j-lines they occupy
  * the maximum number of collision orbits on any single j-line
  * for reference, the number of j-lines (= p-1) and orbits per line (= (p-1)/n)

Usage:  python3 ksv_dilation_line_test.py <n> [--limit K]
"""
import sys
from collections import defaultdict

import numpy as np
from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu


def window_primes(n):
    return [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]


def census(n, p):
    """All multisets {a,b,c} in mu_n -> syndrome (e1,e2).  Returns dict z -> count."""
    U = mu(n, p)
    tally = defaultdict(int)
    for i in range(n):
        a = int(U[i])
        B = U[i:]
        for jj in range(len(B)):
            b = int(B[jj])
            C = B[jj:]
            e1 = (a + b + C) % p
            e2 = (a * b + (a + b) * C) % p
            for k in range(len(C)):
                tally[(int(e1[k]), int(e2[k]))] += 1
    return tally


def main():
    n = int(sys.argv[1])
    limit = None
    if "--limit" in sys.argv:
        limit = int(sys.argv[sys.argv.index("--limit") + 1])
    primes = window_primes(n)
    if limit:
        primes = primes[:limit]
    print(f"n = {n}   primes in window: {len(primes)}")
    print(f"{'p':>10} {'coll orbits':>12} {'j-lines used':>13} {'max/line':>9} "
          f"{'orbits/line':>12} {'orbits w e2=0':>14}")
    tot_orb = tot_lines = tot_max = 0
    for p in primes:
        tally = census(n, p)
        coll = [z for z, c in tally.items() if c >= 2]
        # collapse to rotation orbits: g is constant on orbits, orbit of (e1,e2) is
        # {(w e1, w^2 e2)}.  Canonical rep: min over w in mu_n.
        U = [int(x) for x in mu(n, p)]
        seen = set()
        orbits = []
        for (e1, e2) in coll:
            if (e1, e2) in seen:
                continue
            orb = {((w * e1) % p, (w * w * e2) % p) for w in U}
            seen |= orb
            orbits.append(min(orb))
        # dilation invariant
        byline = defaultdict(int)
        degen = 0
        for (e1, e2) in orbits:
            if e2 == 0:
                degen += 1
                continue
            byline[(e1 * e1) % p * pow(e2, p - 2, p) % p] += 1
        mx = max(byline.values()) if byline else 0
        print(f"{p:>10} {len(orbits):>12} {len(byline):>13} {mx:>9} "
              f"{(p-1)//n:>12} {degen:>14}")
        tot_orb += len(orbits)
        tot_lines += len(byline)
        tot_max = max(tot_max, mx)
    print(f"\nTOTALS  collision orbits {tot_orb}   j-lines occupied {tot_lines}   "
          f"max orbits on one j-line {tot_max}")
    if tot_lines:
        print(f"orbits per occupied j-line: {tot_orb / tot_lines:.3f}   "
              f"(KSV allows h = sqrt(n) = {n**0.5:.1f} per line)")


if __name__ == "__main__":
    main()
