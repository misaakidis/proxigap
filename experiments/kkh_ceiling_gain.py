#!/usr/bin/env python3
"""How much the KKH family (ABF26 Cor. C.6 / C.7) moves the per-code ceiling.

Formalized in `Proxigap/Domain/Tower.lean`.  The ceiling from a useful family is

    delta*_C  <  (n - m*r)/n,        list = |F_family|,  constraint  e*m < k

with e = r-1 for q=0 (Cor. C.6, F = all r-subsets, list C(s,r)) and e = r-2 for
q=1 (Cor. C.7, antipodal, list C(s/2, r/2) if r even, C(s/2-1, (r-1)/2) if odd).

The gain over PerCode.isDeltaStarGrid_lt_capacity (which gives delta* < (n-k)/n)
is (m*r - k)/n grid steps.  This script measures it at the prize rates.
"""
from math import lgamma, log2

LOG2 = 0.6931471805599453

def lchoose(n, k):
    if k < 0 or k > n or n < 0:
        return float("-inf")
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / LOG2

def sweep(v, rho_den, log2_field=256, log2_eps=-128):
    n = 2 ** v
    k = n // rho_den
    budget = log2_field + log2_eps          # log2(eps* * |F|)
    rows = []
    for a in range(0, v + 1):
        m = 2 ** a
        s = n // m
        if s < 2:
            continue
        # q = 0 : largest r with (r-1)*m < k
        r0 = (k - 1) // m + 1
        l0 = lchoose(s, r0)
        g0 = m * r0 - k
        # q = 1 : largest r with (r-2)*m < k
        r1 = (k - 1) // m + 2
        if r1 % 2 == 0:
            l1 = lchoose(s // 2, r1 // 2)
        else:
            l1 = lchoose(s // 2 - 1, (r1 - 1) // 2)
        g1 = m * r1 - k
        rows.append((a, s, r0, g0, l0, r1, g1, l1))
    return n, k, budget, rows

print("Prize regime: |F| = 2^256, eps* = 2^-128, so the list must beat 2^128.")
print("gain = (m*r - k) grid steps below (n-k)/n = 1 - rho.\n")
for v in (20, 30):
    for rho_den in (2, 4):
        n, k, budget, rows = sweep(v, rho_den)
        ok0 = [r for r in rows if r[4] > budget]
        ok1 = [r for r in rows if r[7] > budget]
        b0 = max(ok0, key=lambda r: r[3]) if ok0 else None
        b1 = max(ok1, key=lambda r: r[6]) if ok1 else None
        print(f"n = 2^{v}, rho = 1/{rho_den}  (k = {k})")
        if b0:
            print(f"   q=0 (Cor C.6) best: m=2^{b0[0]}, s={b0[1]}, r={b0[2]}, "
                  f"log2 list={b0[4]:.0f}, GAIN = {b0[3]}")
        if b1:
            gap = b1[6] / n
            print(f"   q=1 (Cor C.7) best: m=2^{b1[0]}, s={b1[1]}, r={b1[5]} "
                  f"({'odd' if b1[5]%2 else 'even'}), log2 list={b1[7]:.0f}, "
                  f"GAIN = {b1[6]} = 2^{int(log2(b1[6]))}")
            print(f"       => delta*_C < {1/rho_den} - {gap:.6g}  (= 1/{round(1/gap)} below 1-rho)")
        print()

# --- coset family (Tower.lean section 10): q = c-1, m = 1 ---------------------
print("=" * 72)
print("COSET FAMILY (Tower.lean section 10): m = 1, blocks = cosets of mu_c.")
print("  r = t*c + (c-1),  e = t*c - 1,  q = c-1;  gain = c-1 grid steps.")
print("  list = C(n/c - 1, t) with t = k/c.\n")
for v in (20, 30):
    for rho_den in (2, 4):
        n = 2 ** v
        k = n // rho_den
        budget = 128.0
        best = None
        a = 1
        while 2 ** a <= n:
            c = 2 ** a
            if k % c == 0:
                t = k // c
                u = n // c                      # number of cosets
                l = lchoose(u - 1, t)
                if l > budget and (best is None or c - 1 > best[0]):
                    best = (c - 1, c, t, u, l)
            a += 1
        if best:
            gain, c, t, u, l = best
            print(f"n = 2^{v}, rho = 1/{rho_den}: best c = {c} (= 2^{int(log2(c))}), "
                  f"t = {t}, cosets u = {u}, log2 list = {l:.0f}")
            print(f"    gain = c-1 = {gain}  =>  delta*_C < {1/rho_den} - {gain/n:.6g} "
                  f"(= 1/{round(n/gain)} below 1-rho)")
        print()
print("Antipodal (section 9) gives 1/512; the coset family gives 1/256 -- a")
print("factor 2, and it saturates there because the list C(u-1, u/2) must beat")
print("2^128, which needs u >= 256 (C(127,64) is about 2^123, just short).\n")

print("Conclusion: at the prize rates n, k and m are all powers of two, so m | k,")
print("hence q=0 forces r = k/m and the gain is exactly 0 -- Cor. C.6 is no")
print("stronger than the Singleton/capacity bound there.  Only q=1 (the ODD")
print("antipodal branch, since r = k/m + 1 is odd at rho = 1/2) moves the ceiling.")
