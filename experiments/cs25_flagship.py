#!/usr/bin/env python3
"""CS25 applied to the flagship, with the CORRECT theorem.

Yesterday's phase diagram used the prize paper's Thm 4.18 = CS25 Thm 3, which
lives in CS25 section 5 ("Extension Fields and When the Domain is in a
Subfield") with q_ext = q_sub^d, d >= 2. The flagship is a PRIME field (d = 1),
so that application was outside the stated hypothesis.

CS25 Theorem 1 and Corollary 1 are SINGLE-FIELD statements -- RS(F_q, D, k),
D subset F_q arbitrary -- and apply to the flagship directly.

  Thm 1 (verbatim): Suppose f < n-k and Delta(u1, RS(F_q,D,k)) > f. Then there
    exists u0 such that at least  C(n,f) / (C(n,f) + q^{n-f-k} g(f(n-f)/q))
    [as a FRACTION of] lambda in F_q satisfy Delta(u0 + lambda u1, RS) <= f.

  Cor 1 (verbatim): Given n, q with q >= 10, q >= n, if
      n(1 - H_q(f/n)) + 2 + sqrt(n H_q(f/n) - f)  <=  k  <=  n - f - 2,
    then there exist u0, u1 with Delta(u1, RS) > f and for EVERY lambda in F_q,
    Delta(u0 + lambda u1, RS) <= f.   [eps_ca = 1 exactly]

Note Thm 1 carries ONE fewer factor of q than Thm 3 (no extension-field union
bound), so it is strictly stronger in the single-field case.
"""
from math import lgamma, log, log2, sqrt, pi, exp

LN2 = log(2)
n, k = 2**20, 2**19


def l2C(a, b):
    return (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / LN2


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def Hq(x, l2q):
    """q-ary entropy, exact: x log_q(q-1) - x log_q x - (1-x) log_q(1-x)."""
    if x <= 0 or x >= 1:
        return 0.0
    q = 2.0 ** l2q
    return (x * log2(q - 1) + H2(x)) / l2q


def l2g(x):
    if x <= 1.5:
        return x / LN2
    return 2 * sqrt(x) / LN2 - 0.5 * log2(2 * pi * max(1, int(sqrt(x))))


def thm1_deficit(f, l2q):
    """log2 of B/A, where eps_ca >= A/(A+B); eps_ca >= 1 - 2^deficit."""
    b = n - f - k
    x = f * (n - f) / 2.0 ** l2q
    return b * l2q + l2g(x) - l2C(n, f)


def cor1_applies(f, l2q):
    """Cor 1: n(1-Hq) + 2 + sqrt(n Hq - f) <= k <= n - f - 2  -> eps_ca = 1."""
    hq = Hq(f / n, l2q)
    lo = n * (1 - hq) + 2 + sqrt(max(0.0, n * hq - f))
    return lo <= k <= n - f - 2


def main():
    print("FLAGSHIP: n = 2^20, k = 2^19, rho = 1/2, prime field F_p, D = mu_n")
    print("corpus conjectured safe point: j = 520191 (delta* = 1/2 - 1/256 - 1/n)\n")

    print("(A) CS25 Thm 1 at the conjectured safe point")
    print(f"  {'log2 p':>9} {'b':>6} {'eps_ca >=':>22}")
    for l2p in (251.171, 252.15, 254.0, 255.0, 255.955, 256.0):
        d = thm1_deficit(520191, l2p)
        s = f"1 - 2^{d:,.0f}" if d < 0 else f"(vacuous, 2^{d:.0f})"
        print(f"  {l2p:9.3f} {n-520191-k:>6} {s:>22}")

    print("\n(B) CS25 Cor 1 -- where eps_ca = 1 EXACTLY (no epsilon at all)")
    print(f"  {'log2 p':>9} {'max f with Cor1':>16} {'gap b':>7} {'vs conj j=520191':>18}")
    for l2p in (251.171, 252.15, 254.0, 256.0):
        best = None
        for f in range(519000, 524287):
            if cor1_applies(f, l2p):
                best = f if best is None else min(best, f)
        if best is None:
            print(f"  {l2p:9.3f} {'none':>16}")
            continue
        print(f"  {l2p:9.3f} {best:>16} {n-best-k:>7} "
              f"{best - 520191:>+18} grid pts")

    print("\n(C) the Thm 1 break radius (eps_ca >= 1 - 2^-128) vs the crystal")
    print(f"  {'log2 p':>9} {'gas break j':>12} {'crystal j':>10} {'binding':>9}")
    for l2p in (251.171, 252.15, 254.0, 255.0, 255.955, 256.0):
        lo, hi = 1, n - k - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if thm1_deficit(n - k - mid, l2p) <= -128:
                lo = mid
            else:
                hi = mid - 1
        jgas = n - k - lo
        print(f"  {l2p:9.3f} {jgas:>12} {520192:>10} "
              f"{'GAS' if jgas <= 520192 else 'CRYSTAL':>9}")

    print("\n(D) rate table at log2 p = 252.15 (Thm 1)")
    for rho, kk, ustar in ((0.5, 2**19, 256), (0.25, 2**18, 256),
                           (0.125, 2**17, 256), (1/16, 2**16, 512)):
        def defk(f, l2q=252.15, kk=kk):
            b = n - f - kk
            x = f * (n - f) / 2.0 ** l2q
            return b * l2q + l2g(x) - l2C(n, f)
        lo, hi = 1, n - kk - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if defk(n - kk - mid) <= -128:
                lo = mid
            else:
                hi = mid - 1
        bgas, bcry = lo, n // ustar
        print(f"  rho={rho:<7} gas gap={bgas:>6}  crystal gap={bcry:>6}  "
              f"binding: {'GAS' if bgas > bcry else 'CRYSTAL':<8} "
              f"corpus delta* {'REFUTED' if bgas > bcry else 'stands'}")


if __name__ == "__main__":
    main()
