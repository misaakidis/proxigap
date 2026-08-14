#!/usr/bin/env python3
r"""THE UNSAFE ENVELOPE AT THE PRIZE INSTANCE -- instantiating Cho26's graded
prefix floor (Prop 10.8) + self-contained deep-point conversion (Thm 2.6,
eta = 1/2) at the prize's actual parameters: PRIME field p ~ 2^255 (so the
subfield pigeonhole pays beta = 255 bits per slot), n = 2^20, K = k+1,
scale c = 2, N = n/2 = 2^19.

The certified-unsafe condition (their Cor 10.9(i) pattern, one inequality):

    log2 C(N, m) > w * 255 + log2(q/k + 1),   m = ceil((k+1)/2) + w,

which certifies eps_ca (and hence eps_mca, by Fact 2.4 + monotonicity)
    > (1/2k)(1 - n/q) ~ 2^{-(log2 k + 1)}  >> 2^{-128}
for every delta in [1 - mc/n, 1 - rho).  The capacity gap reached is
g = (mc - k)/n ~ 2w/n.  This script finds the maximal admissible w per rate
(binary search, exact lgamma arithmetic), checks every side condition
(m <= N, integer radius f <= n-k-1, q > n), and compares the reached gap
with (i) Cho26's printed universal caps (2^-9 / 2^-10), (ii) the entropy
envelope H2(rho)/255, (iii) the season's delta_comb gap 1/log2 p = 1/255.

PRE-REGISTERED: at rho = 1/2, H2 = 1 exactly, so the envelope is 1/255 =
the delta_comb gap -- the certified unsafe frontier should land on
delta_comb to within the finite-size correction ~2^-11 relative.
"""
import math
from math import lgamma, log2


def lg_binom(a, b):
    if b < 0 or b > a:
        return -math.inf
    return (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / math.log(2)


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def main():
    n = 1 << 20
    c = 2
    N = n // c
    beta = 255.0                       # prime field, |B| = q ~ 2^255
    lg_q = 255.0
    print("=" * 110)
    print("CERTIFIED UNSAFE GAP at the prize instance"
          " (p ~ 2^255 prime, n = 2^20, scale c = 2, N = 2^19, beta = 255)")
    print("=" * 110)
    hdr = (f"    {'rate':>6} {'w_max':>7} {'gap 2w/n':>10}"
           f" {'envelope H2/255':>16} {'1/255':>9} {'Cho26 printed':>14}"
           f" {'unsafe from delta =':>20} {'margin bits':>12}")
    print(hdr)
    for r in (2, 4, 8, 16):
        rho = 1.0 / r
        k = n // r
        base = (k + 1 + 1) // 2        # ceil((k+1)/c)
        need_rhs = lambda w: w * beta + (lg_q - log2(k))  # log2(q/k+1) ~ 255 - log2 k
        lo, hi, best = 1, N - base - 1, None
        while lo <= hi:
            w = (lo + hi) // 2
            m = base + w
            lhs = lg_binom(N, m)
            rhs = need_rhs(w)
            if lhs > rhs and m <= N:
                best, lo = w, w + 1
            else:
                hi = w - 1
        w = best
        m = base + w
        gap = (m * c - k) / n
        # side conditions
        f_int = n - m * c              # errors at the certified radius
        ok_radius = f_int <= n - k - 1
        ok_q = True                    # q ~ 2^255 > n
        margin = lg_binom(N, m) - need_rhs(w)
        env = H2(rho) / 255
        printed = 2 ** -9 if r < 16 else 2 ** -10
        print(f"    {'1/' + str(r):>6} {w:>7,} {gap:>10.6f} {env:>16.6f}"
              f" {1 / 255:>9.6f} {printed:>14.6f}"
              f" {1 - rho - gap:>20.6f} {margin:>12.1f}"
              f"{'' if ok_radius else '  RADIUS FAIL'}")
    print()
    print("  reading: 'unsafe from delta =' is the new certified upper"
          " boundary of delta*(2^-128) at each rate --")
    print("  eps_mca > (1/2k)(1-n/q) ~ 2^-20..2^-17 >> 2^-128 for every"
          " delta at or above it (monotonicity).")
    print("  at rho = 1/2 the reached gap should match BOTH the envelope"
          " H2/255 = 1/255 AND the season's delta_comb gap 1/log2 p.")
    d12 = 0.5 - 1 / 255
    print(f"  delta_comb at rho=1/2:  {d12:.6f}   (compare the rho=1/2"
          f" 'unsafe from' column)")


if __name__ == "__main__":
    main()
