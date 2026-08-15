#!/usr/bin/env python3
"""PRIZE ROUND 16 -- the numbers behind the coding-theory transfer.

lgamma-exact evaluation, at the prize instance (n = 2^20, b = log2 q = 255,
eps* = 2^-128), of the quantities that decide whether a technique imported from
the list-decoding literature can possibly apply:

  F1  the entropy floor  q*mu = q C(n,t) q^{-s}     (the MCA count's mean)
  F2  the Johnson/Fisher admissibility test: the double count needs the pairwise
      witness overlap a < m^2/n (m = n-t = k+s); the covering radius of an MDS
      code forces a >= k.  Reports the factor k n / m^2 by which it fails, and
      the Johnson radius n*sqrt(rho) for comparison.
  F3  the generalized-Singleton (LD-MDS) list floor  L_S = ceil(t/(s-2))  --
      what a code achieving the list-decoding Singleton bound would give.
  F4  the gap to capacity eps = s/n and 1/eps -- the parameter every
      capacity-achieving list-decoding theorem is stated in.
  F5  the first-moment (GV-type) list size at t*: the largest L with
      q^n * C(q^k, L) * (Vol(t)/q^n)^L >= 1, i.e. the list-decoding challenge's
      own quantity at the MCA threshold.

Stdlib only.  Run:  python3 experiments/prize_round16_20260815.py
"""

from math import lgamma, log2, ceil, sqrt

LOG2E = 1.4426950408889634


def lg_binom(n, k):
    """log2 C(n,k), exact via lgamma."""
    if k < 0 or k > n:
        return float("-inf")
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) * LOG2E


def lg_fact(n):
    return lgamma(n + 1) * LOG2E


def lg_vol(n, t, b):
    """log2 of the Hamming ball volume sum_{i<=t} C(n,i)(q-1)^i, q = 2^b.

    The top term dominates by a factor 1 + O(t/((n-t)q)); with b = 255 that
    correction is below 2^-200 and is reported, not silently dropped.
    """
    top = lg_binom(n, t) + t * b  # (q-1)^t = q^t (1 - 2^-b)^t, correction below
    corr = t * log2(1 - 2.0 ** (-b))  # exact-ish: |corr| < 2^-235
    tail = t / ((n - t) * (2.0 ** b - 1))  # ratio of the next term down
    return top + corr, tail


# prize instance
n = 2 ** 20
b = 255
BANKED = {  # rate -> (k, t*, s*, banked log2(q mu) from the handoff ledger)
    "1/2": (n // 2, 520175, 4113, -40.9),
    "1/4": (n // 4, 783074, 3358, -77.3),
    "1/8": (n // 8, 915243, 2261, -25.7),
    "1/16": (n // 16, 981631, 1409, 106.6),
}


def first_moment_list_size(n, k, t, b):
    """Largest L with log2 E[#(y, L-subset of codewords within t of y)] >= 0."""
    lv, _ = lg_vol(n, t, b)
    per = k * b + lv - n * b  # cost per extra codeword, in bits
    base = n * b  # choices of y
    lo, hi = 1, 10 ** 9
    while lo < hi:
        mid = (lo + hi + 1) // 2
        val = base + mid * per - lg_fact(mid)
        if val >= 0:
            lo = mid
        else:
            hi = mid - 1
    return lo, per


print("PRIZE ROUND 16 -- transfer arithmetic at the prize instance")
print(f"n = 2^20 = {n}, b = log2 q = {b}, eps* = 2^-128, target B <= 2^127")
print()
hdr = ("rate", "k", "t*", "s*", "log2(q mu)", "banked", "m=k+s", "m^2/n",
       "k n/m^2", "L_S", "1/eps", "list@t*")
print(("{:>5} {:>8} {:>8} {:>6} {:>11} {:>8} {:>7} {:>9} {:>8} {:>6} {:>7} "
       "{:>9}").format(*hdr))
for rate, (k, t, s, banked) in BANKED.items():
    lv, tail = lg_vol(n, t, b)
    lg_qmu = lg_binom(n, t) - s * b + b  # log2( q * C(n,t) q^{-s} )
    m = n - t
    assert m == k + s, (m, k + s)
    m2n = m * m / n
    fail = k * n / (m * m)
    L_S = ceil(t / (s - 2))
    inv_eps = n / s
    L_fm, per = first_moment_list_size(n, k, t, b)
    print(("{:>5} {:>8d} {:>8d} {:>6d} {:>11.1f} {:>8.1f} {:>7d} {:>9.1f} "
           "{:>8.2f} {:>6d} {:>7.1f} {:>9d}").format(
        rate, k, t, s, lg_qmu, banked, m, m2n, fail, L_S, inv_eps, L_fm))

print()
print("F2  Johnson admissibility, rate 1/16:")
k, t, s, _ = BANKED["1/16"]
m = n - t
print(f"    needs pairwise witness overlap a < m^2/n = {m*m/n:.1f}")
print(f"    covering radius of an MDS code forces a >= k = {k}")
print(f"    the Johnson radius is n*sqrt(rho) = {n*sqrt(k/n):.0f} agreement, "
      f"vs the prize's m = {m}  (factor {n*sqrt(k/n)/m:.2f})")
print()
print("F3/F1  the sharpness barrier, rate 1/16:")
lg_qmu = lg_binom(n, t) - s * b + b
L_S = ceil(t / (s - 2))
print(f"    a code meeting the list-decoding Singleton bound would give "
      f"B <= L_S = {L_S} = 2^{log2(L_S):.1f}")
print(f"    the entropy floor is q*mu = 2^{lg_qmu:.1f}")
print(f"    so any Singleton/LD-MDS-strength bound is FALSE here by "
      f"2^{lg_qmu - log2(L_S):.1f}")
print(f"    allowance 2^127 leaves only {127 - lg_qmu:.1f} bits above the floor")
print()
print("F4  field size the capacity theorems need (gap to capacity eps = s/n):")
for rate, (k, t, s, _) in BANKED.items():
    print(f"    rate {rate:>4}: eps = {s/n:.6f}, 1/eps = {n/s:.1f}; "
          f"random-domain results need q >= 2^Omega(1/eps) = 2^Omega({n/s:.0f}) "
          f"at best, and 2^poly(1/eps) as stated;  the prize has q < 2^256")
print()
print("F5  the two grand challenges at the MCA threshold t* (rate 1/16):")
L_fm, per = first_moment_list_size(n, k, t, b)
print(f"    single-word list size (first moment): ~2^{log2(L_fm):.1f} = {L_fm}")
print(f"    MCA count floor:                       2^{lg_qmu:.1f}")
print(f"    ratio: 2^{lg_qmu - log2(L_fm):.1f}  -- the list challenge is not "
      f"binding at the MCA threshold")
print()
print("ball-volume top-term correction (next-term ratio), all rates:")
for rate, (k, t, s, _) in BANKED.items():
    _, tail = lg_vol(n, t, b)
    print(f"    rate {rate:>4}: 2^{log2(tail):.1f}")
