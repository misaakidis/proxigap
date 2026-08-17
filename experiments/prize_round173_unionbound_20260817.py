"""ROUND 173 -- Theorem 173-A: a PROVED fiber-1 range for almost all admissible fields.

Ingredients, all already established:

 (169-A)  a same-weight collision at weight m needs d in p\\0 with
          mu(d) = ||d||_1 / 2 <= m,  and  #{|d_i|=1} even.
 (170)    d in p  =>  p | Res(D, Phi_256) = prod_{j odd} D(zeta^j),  a NONZERO integer
          (deg D < 128 = deg Phi_256), and by Parseval + AM-GM
              |Res| = prod_j |D(zeta^j)| <= ( <|D|^2> )^{64} = ||d||_2^{128}.
 (Galois) alpha*p = p, so patterns come in negacyclic-shift orbits of size 2h = 256 on which
          Res is constant -- the union bound counts orbits, not patterns.

With  ||d||_1 = 2 mu  and  ||d||_2^2 = 4a + b <= 2(2a+b) = 4 mu :

        log2 |Res|  <=  128 * log2( 2 sqrt(mu) )   ==>  at most ONE prime > 2^254 divides Res
        (for every mu <= 60 the bound is < 2 * 254).

THEOREM 173-A.  Let P(M) = #{d in {-2..2}^128 \\ 0 : mu(d) <= M, #{|d_i|=1} even}.  Then the
number of admissible primes p in [2^254, 2^256], p = 1 mod 256, for which some such d lies in
some prime above p is at most P(M)/256.  Hence for all but a density  P(M) / (256 * Pi)  of
admissible primes (Pi = #admissible primes ~ 2^241.1),

        max_lambda N_m(lambda) = 1   for every   m <= M.

This script computes P(M) exactly and tabulates the resulting (M, density) trade-off.
"""
from math import comb, log2, log

H = 128
LOGP = 255.0                      # p ~ 2^255 (window [2^254, 2^256])
GAL = 2 * H                       # negacyclic-shift orbit size


def P(M):
    """#{d in {-2..2}^H, d != 0 : mu(d) = c + o/2 <= M, o even}  (exact integer)."""
    tot = 0
    for c in range(0, M + 1):
        for o in range(0, 2 * (M - c) + 1, 2):
            if c == 0 and o == 0:
                continue
            tot += comb(H, c) * comb(H - c, o) * (1 << (c + o))
    return tot


def admissible_primes():
    """#{p prime in [2^254, 2^256] : p = 1 mod 256}  by PNT/Dirichlet."""
    def pi(x_log2):
        return 2 ** x_log2 / (x_log2 * log(2))
    return (pi(256) - pi(254)) / 128


def res_prime_divisors(M):
    """max # primes > 2^254 dividing Res, from |Res| <= ||d||_2^128 <= (2 sqrt(M))^128.
    k such primes force |Res| >= 2^{254k}, so k <= floor(log2|Res| / 254)."""
    return int(H * log2(2 * M ** 0.5) // 254)


if __name__ == "__main__":
    Pi = admissible_primes()
    print(f"admissible primes in [2^254, 2^256], p = 1 mod 256:  ~2^{log2(Pi):.2f}")
    print(f"{'M':>4} {'P(M)':>12} {'orbits P/256':>14} {'#Res primes':>12} "
          f"{'bad density':>14} {'fiber-1 range':>15}")
    best = None
    for M in list(range(20, 46)):
        pm = P(M)
        nres = res_prime_divisors(M)
        bad = pm / GAL * nres
        dens = bad / Pi
        if dens < 1 and (best is None or M > best[0]):
            best = (M, dens)
        if M % 1 == 0 and (M <= 24 or M >= 28):
            print(f"{M:>4} {'2^%.1f' % log2(pm):>12} {'2^%.1f' % log2(pm / GAL):>14} "
                  f"{nres:>12} {'2^%.2f' % log2(dens):>14} {'m <= %d' % M:>15}")
    print(f"\nlargest M with a nonvacuous bound: M = {best[0]} at density 2^{log2(best[1]):.2f}")
    print("headline choices:")
    for M in (30, 35, 40):
        pm = P(M); dens = pm / GAL * res_prime_divisors(M) / Pi
        print(f"  fibers are exactly 1 for all m <= {M}"
              f"   outside a density 2^{log2(dens):.1f} of admissible primes")
    print("\nfor comparison: unconditional certificate (R166) gives m <= 3;"
          " R169's first-moment heuristic ceiling is m* = 50.")
    print("check |Res| bound stays in the 1-prime regime:")
    for M in (30, 40, 45, 60):
        print(f"  M={M:>3}: log2|Res| <= {H*log2(2*M**0.5):.1f}  -> at most "
              f"{res_prime_divisors(M)} prime(s) > 2^254")
    # validation of the counting against the h=16 measurements of R169b
    print("\nvalidation at h=16 (R169b measured min mu directly):")
    def P16(M):
        t = 0
        for c in range(0, M + 1):
            for o in range(0, 2 * (M - c) + 1, 2):
                if c == 0 and o == 0:
                    continue
                t += comb(16, c) * comb(16 - c, o) * (1 << (c + o))
        return t
    for p16, meas in ((10**6, 4.0), (10**7, 5.0), (10**8, 7.0), (10**9, 8.0)):
        pred = next(M for M in range(1, 40) if P16(M) / (p16 * 32) >= 1)
        print(f"  p~{p16:>10}: first-moment predicts min mu ~ {pred}, measured {meas}")
