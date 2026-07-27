#!/usr/bin/env python3
"""Lambda_max at the ALIGNED points (d0 | m), where the condensate is maximal.

Suggested by the Lean formalization: `Proxigap/Domain/Condensate.lean` proves
`C(B, m/d0) <= Lambda_max(m, w)` with NO characteristic hypothesis, so the
condensate is largest exactly when `d0 | m`, and largest of all at `m = n/2`
(which is also the fixed point of the complement duality
`Proxigap/Domain/Duality.lean`).  `notes/MILESTONE_B4_FIRST_MEASUREMENT.md`
sweeps the strip but its n=32 rows are m = 21, 22 -- not aligned -- so the
maximal-condensate point was never measured.

Findings (see Proxigap/Domain/INSIGHTS.md #10):

  n=16, w=2 (d0=4, B=4), m=8 aligned, Lambda_0 = C(4,2) = 6:
      p=97 -> 8 (+2), p=113 -> 7 (+1), p>=193 -> 6 (+0)
  n=16, w=2, non-aligned m=7, Lambda_0 = 3:
      p=97 -> 6 (+3)   -- a FACTOR TWO over the condensate
  n=32, w=4 (d0=8, B=4), m=8 aligned, Lambda_0 = C(4,1) = 4:
      p in {97,193,257,353} -> 4 (+0) at every prime

So the w=2 gas is prime-dependent and DECREASING in p, not "a +1 at one
prime"; and it does not survive to w=4.  Consistent with NEG.D2.DEGENERATE
(w=2 is the degenerate corner) -- but it means `CondensateExact` is false as
an unrestricted statement and must carry the strip and large-p conditions.

Not run here: n=32, w=4, m=16 (aligned, self-dual, Lambda_0 = C(4,2) = 6).
C(32,16) = 6.0e8, and it needs p >= 257 or the counting bound
C(n,m) <= Lambda_max * p^w (Proxigap/Domain/Energy.lean) already forces
Lambda_max >= 6.8 at p=97 for free.  That is the open check.
"""
from itertools import combinations
from collections import Counter
import sys


def generator(p, n):
    """Least x of exact multiplicative order n mod p."""
    for x in range(2, p):
        o, y = 1, x % p
        while y != 1:
            y = y * x % p
            o += 1
        if o == n:
            return x
    return None


def lambda_max(p, n, m, w):
    g = generator(p, n)
    if g is None:
        return None
    tab = [tuple(pow(pow(g, i, p), r, p) for r in range(1, w + 1)) for i in range(n)]
    c = Counter()
    for S in combinations(range(n), m):
        acc = [0] * w
        for i in S:
            t = tab[i]
            for r in range(w):
                acc[r] += t[r]
        c[tuple(x % p for x in acc)] += 1
    return max(c.values())


def choose(a, b):
    from math import comb
    return comb(a, b)


def main():
    print("n=16, w=2, d0=4, B=4 -- aligned m=8, condensate C(4,2)=6")
    for p in [97, 113, 193, 241, 257, 337, 353]:
        L = lambda_max(p, 16, 8, 2)
        print(f"  p={p:4d}  m= 8  Lambda_max={L:2d}  gas={L-6:+d}")
    print()
    print("n=16, w=2 -- non-aligned neighbours, condensate C(3, floor(m/4))")
    for m in [6, 7, 9, 10]:
        lam0 = choose(3, m // 4)
        row = " ".join(f"p={p}:{lambda_max(p,16,m,2)}" for p in [97, 193, 257])
        print(f"  m={m:2d}  Lambda_0={lam0}  {row}")
    print()
    if "--n32" in sys.argv:
        print("n=32, w=4, d0=8, B=4 -- aligned m=8, condensate C(4,1)=4  (10.5M subsets)")
        for p in [97, 193, 257, 353]:
            if (p - 1) % 32:
                continue
            L = lambda_max(p, 32, 8, 4)
            print(f"  p={p:4d}  m= 8  Lambda_max={L:2d}  gas={L-4:+d}", flush=True)
    else:
        print("(pass --n32 for the n=32 aligned rows; ~10 min)")


if __name__ == "__main__":
    main()
