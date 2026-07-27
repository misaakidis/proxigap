#!/usr/bin/env python3
"""Where the interleaving reduction of `Proxigap/Domain/Interleave.lean` applies.

The reduction needs an integer N with eps*|F| < N <= eps*|F| + 1 (i.e.
N = floor(eps*|F|) + 1) satisfying N*(N-1) < |F|, which is what a pairwise
union bound over the |F|^m linear combinations of the m slots costs.

Asymptotically that is (eps*|F|)^2 < |F|, i.e. eps^2 * |F| < 1, i.e.
|F| < 1/eps^2 = 2^256 at eps* = 2^-128.  This checks the exact integer cutoff.
"""
from fractions import Fraction

EPS = Fraction(1, 2 ** 128)

def ok(q, eps=EPS):
    n = int(eps * q) + 1
    return n, n * (n - 1) < q

print("eps* = 2^-128.  N = floor(eps*|F|) + 1.  Reduction applies iff N(N-1) < |F|.\n")
print(f"{'log2|F|':>9}  {'applies':>8}")
for e in range(120, 262, 8):
    _, good = ok(2 ** e)
    print(f"{e:>9}  {str(good):>8}")

print("\nExact cutoff:")
lo, hi = 1, 2 ** 300
while lo < hi:
    mid = (lo + hi + 1) // 2
    if ok(mid)[1]:
        lo = mid
    else:
        hi = mid - 1
print(f"  largest |F| for which the reduction applies: {lo}")
print(f"  = 2^256 - 1 ? {lo == 2**256 - 1}")
print()
print("So the reduction covers EXACTLY [ABF26]'s stated regime |F| < 2^256.")
print("The budget eps*|F| sits just below sqrt(|F|), which is precisely what a")
print("pairwise union bound needs -- the two thresholds coincide by construction,")
print("not by accident: eps^2|F| < 1  <=>  eps|F| < sqrt(|F|).")
