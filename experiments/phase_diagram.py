#!/usr/bin/env python3
"""The two-phase diagram of delta*: GAS (annealed covering, CS25/Thm 4.18) vs
CRYSTAL (coset constructions, Lam-Leung).

Validation first: reproduce the prize paper's own Table 6 entry (s=1:
delta* = 0.468) from Theorem 4.18 at their KoalaBear parameters. Then apply
the same verified formula to the corpus flagship (prime field, n = 2^20).

Thm 4.18 [CS25 Thm 3], verified verbatim against 2026-680.pdf:
  eps_ca(C, delta) >= 1 - |F| * |B|^{n(1-rho-delta)} * g(d(1-d)n^2/|B|) / C(n, dn)
  g(x) = exp(x) for x <= 3/2, else exp(2 sqrt x)/sqrt(2 pi floor(sqrt x)).
"""
from math import lgamma, log, log2, sqrt, pi, exp, comb


LN2 = log(2)


def l2C(a, b):
    return (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / LN2


def l2g(x):
    if x <= 1.5:
        return x / LN2
    return (2 * sqrt(x)) / LN2 - 0.5 * log2(2 * pi * int(sqrt(x)))


def break_gap(n, k, l2F, l2B, target_bits=-128):
    """smallest agreement-gap b such that Thm 4.18's deficit
    |F| |B|^b' g / C(n,t) <= 2^target  fails -- i.e. the largest b at which
    eps_ca >= 1 - 2^target is still PROVED, scanning b downward.
    Here t = delta*n = n - k - b, and n(1-rho-delta) = b."""
    # deficit(b) increases with b; broken region is b <= b_max. Binary search b_max.
    def deficit(b):
        t = n - k - b
        x = t * (n - t) / (2.0 ** l2B)
        return l2F + b * l2B + l2g(x) - l2C(n, t)
    if deficit(1) > target_bits:
        return 0
    lo, hi = 1, n - k - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if deficit(mid) <= target_bits:
            lo = mid
        else:
            hi = mid - 1
    return lo


def main():
    print("VALIDATION -- reproduce the paper's Table 6 (s = 1 row) from Thm 4.18")
    n, k = 2**21, 2**20
    l2B = log2(2**31 - 2**24 + 1)
    l2F = 6 * l2B
    b = break_gap(n, k, l2F, l2B)
    print(f"  KoalaBear^6, n=2^21, k=2^20, |B|=2^{l2B:.2f}: CA broken (>=1-2^-128)"
          f" down to gap b={b}, delta* = {(n-k-b)/n:.4f}  (paper's Table 6: 0.468)")

    print("\nFLAGSHIP -- prime field, n = 2^20, k = 2^19, B = F = F_p")
    n, k = 2**20, 2**19
    print(f"  {'log2 p':>8} {'gas break j':>12} {'crystal j':>10} {'binding':>9} "
          f"{'corpus safe j':>13} {'eps_ca there':>13}")
    for l2p in (251.171, 252.15, 254.0, 255.0, 255.955, 256.0):
        b = break_gap(n, k, l2p, l2p)
        jgas = n - k - b
        jcry = 520192
        j = max(jgas - 1, 0)
        # eps_ca at the corpus safe point j = 520191 (t = 520191, gap 4098)
        t0 = 520191
        x = t0 * (n - t0) / (2.0 ** l2p)
        dfc = l2p + (n - k - t0) * l2p + l2g(x) - l2C(n, t0)
        stat = f"1-2^{dfc:.0f}" if dfc < 0 else "not broken"
        print(f"  {l2p:8.3f} {jgas:>12} {jcry:>10} "
              f"{'GAS' if jgas <= jcry else 'CRYSTAL':>9} {520191:>13} {stat:>13}")

    print("\nRATE TABLE -- gas gap (Thm 4.18) vs crystal gap (coset u*) at log2 p = 252.15")
    for rho, k, ustar in ((0.5, 2**19, 256), (0.25, 2**18, 256),
                          (0.125, 2**17, 256), (1/16, 2**16, 512)):
        bg = break_gap(n, k, 252.15, 252.15)
        bgas = bg if bg else -1
        bcry = n // ustar
        bind = "GAS" if bgas > bcry else "CRYSTAL"
        print(f"  rho={rho:<7} gas gap={bgas:>6}  crystal gap={bcry:>6}   binding: {bind}"
              f"   (corpus delta* = 1-rho-1/{ustar}-1/n "
              f"{'REFUTED by gas' if bgas > bcry else 'stands (crystal-ruled)'})")


if __name__ == "__main__":
    main()
