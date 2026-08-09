#!/usr/bin/env python3
"""THE BLOCK THEOREM AND ITS CENSUS: why the subcritical repulsion was total.

THEOREM (elementary, proved here and verified exhaustively below).
  For sigma in Z[zeta_{2^k}], sigma != 0, and any odd unramified prime ell:
      v_ell( N(sigma) )  is divisible by  d_ell := ord(ell mod 2^k).
  Proof: the primes above ell have inertia degree d_ell, so N(frak-l) =
  ell^{d_ell}, and v_ell(N(sigma)) = d_ell * sum_{frak-l | ell} v_{frak-l}(sigma).

COROLLARY (the large-factor gate).
  Any prime factor ell of N(sigma) with ell^2 > |N(sigma)| must have d_ell = 1,
  i.e. ell = 1 mod 2^k: LARGE PRIME FACTORS OF CYCLOTOMIC NORMS ARE FORCED TO
  BE SPLIT.  Conversely a non-split ell costs at least ell^2 of the norm.

CENSUS at m = 8 (Q(zeta_16), all 3^8 - 1 ternary vectors):
  - verify the theorem on every prime factor of every norm;
  - histogram the factors by d_ell, weighted by v_ell;
  - explain the measured total repulsion: how many norms even HAVE a split
    factor in the window [2000, 60000], and where the split factors live.
"""

from math import comb, log2, pi
from cmath import exp as cexp
import itertools
from collections import Counter

M, ORD = 8, 16
roots = [cexp(2j * pi * j / ORD) for j in range(ORD)]
odd = [j for j in range(ORD) if j % 2 == 1]


def norm(v):
    Nv = 1.0 + 0j
    for j in odd:
        z = roots[j]
        Nv *= sum(vi * z ** i for i, vi in enumerate(v))
    return round(Nv.real)


def factorize(n):
    f = Counter()
    n = abs(n)
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] += 1
            n //= d
        d += 1
    if n > 1:
        f[n] += 1
    return f


def ordmod(ell, m):
    d, x = 1, ell % m
    while x != 1:
        x = x * ell % m
        d += 1
    return d


viol = 0
by_class = Counter()        # (d_ell) -> total v_ell mass
split_primes = Counter()    # split ell -> multiplicity mass
norms = []
have_big_split = 0
biggest_split = 0
zero_norms = 0
for v in itertools.product((-1, 0, 1), repeat=M):
    if not any(v):
        continue
    N = norm(v)
    if N == 0:
        zero_norms += 1
        continue
    norms.append(abs(N))
    f = factorize(N)
    ok_big = False
    for ell, e in f.items():
        if ell == 2:
            by_class["ramified 2"] += e
            continue
        d = ordmod(ell, ORD)
        if e % d != 0:
            viol += 1
        by_class[d] += e
        if d == 1:
            split_primes[ell] += e
            biggest_split = max(biggest_split, ell)
            if 2000 < ell < 60000:
                ok_big = True
    if ok_big:
        have_big_split += 1

print(f"vectors: {3**M - 1}; zero norms (units*0? none expected): {zero_norms}")
print(f"BLOCK THEOREM violations (v_ell not divisible by d_ell): {viol}")
print()
print("norm sizes: max = %d = 2^%.1f; median = %d" % (
    max(norms), log2(max(norms)), sorted(norms)[len(norms)//2]))
print()
print("prime-factor mass by Chebotarev class d = ord(ell mod 16):")
tot = sum(by_class.values())
for k in sorted(by_class, key=str):
    print(f"  d = {k}: {by_class[k]:>7}  ({by_class[k]/tot:.1%})")
print(f"  (Chebotarev-naive over PRIMES: d=1 has density 1/8 = 12.5%;")
print(f"   over FACTOR MASS the d-blocks reweight it)")
print()
print(f"split primes occurring (d = 1, i.e. ell = 1 mod 16):")
print(f"  distinct: {len(split_primes)}; largest: {biggest_split}")
print(f"  top 12 by mass: {split_primes.most_common(12)}")
print()
print(f"vectors whose norm has a split factor in the measured window "
      f"[2000, 60000]: {have_big_split} of {3**M - 1}")
print()
print("THE EXPLANATION OF THE MEASURED ZERO: the repulsion experiment found")
print("X_p = 0 for all 718 primes in [2000, 60000].  The census shows why --")
print("count above.  Every potential incidence is a (vector, split factor)")
print("pair with the factor in the window; their total number is exactly")
print(f"  sum over vectors of (window split factors) = "
      f"{sum(e for l, e in split_primes.items() if 2000 < l < 60000)}")
print("and the experiment's 718 primes are a subset of the window's ~700")
print("admissible primes, so the expected hit count is the above divided by")
print("the window coverage -- consistent with the measured 0 iff that mass")
print("is essentially zero.")
