#!/usr/bin/env python3
"""NS1003 §40 — safety(4): the mass of an exact zero of e_4 is at most 57.

The j = 3 engine (O026 §77) summed the Newton relation over the H = n/2 odd embeddings and
used the L^2 Parseval identity.  At j = 4 the same scheme needs the FOURTH moment, and the
fourth moment of p_1 is the ADDITIVE ENERGY of T:

    sum_{c odd} |sigma_c(p_1)|^4 = H (E - E'),   E  = #{t1+t2 = t3+t4},
                                                 E' = #{t1+t2-t3-t4 = n/2},
and  E - E' = (1/2) sum_v (r(v) - r(v+n/2))^2 >= k^2  by Cauchy-Schwarz.

Newton-Waring:  24 e_4 = p1^4 - 6 p1^2 p2 + 3 p2^2 + 8 p1 p3 - 6 p4.  So e_4 = 0 gives,
pointwise at every odd embedding c (with F(c) = |sigma_c(p_1)|, and p_3(zeta^c) =
p_1(zeta^{3c})),

    F(c)^4 <= 6 F(c)^2 |p2(c)| + 3 |p2(c)|^2 + 8 F(c) F(3c) + 6 |p4(c)|.

Parseval inputs for pair-free T (all verified below):
    sum_c F(c)^2    = H k
    sum_c |p2(c)|^2 = H (k - D) <= H k
    sum_c |p4(c)|^2 <= 2 H k          (a class mod n/4 holds at most 2 points of a pair-free T)
    sum_c F(c)F(3c) <= H k            (Cauchy-Schwarz; c -> 3c permutes the odd residues)

Summing, with W := E - E' and Cauchy-Schwarz on the first term,
    W <= 6 sqrt(W k) + 11 k + 6 sqrt(2k),
and W >= k^2 gives  k^2 <= 6 k^{3/2} + 11 k + 6 sqrt(2k), whose largest solution is 57:

    THEOREM.  T pair-free in Z/2^m with e_4(T) = 0  =>  |T| <= 57.

With NS1002 §28(b) (binom(k,4) must be even, i.e. bit 2 of k is 0) only 26 masses survive:
8..11, 16..19, 24..27, 32..35, 40..43, 48..51, 56, 57.  And for k = 0 mod 8 the digit-1 law
binom(k-1,3) x_o = 0 mod 2 forces T to have an even number of odd elements.

Runtime: about 2 minutes.
"""
import cmath
import random
from itertools import product
from math import comb, sqrt


def moments(n, T):
    H = n // 2
    odd = [c for c in range(n) if c % 2 == 1]

    def p(r, c):
        return sum(cmath.exp(2j * cmath.pi * ((r * c * t) % n) / n) for t in T)

    F2 = sum(abs(p(1, c)) ** 2 for c in odd)
    F4 = sum(abs(p(1, c)) ** 4 for c in odd)
    P2 = sum(abs(p(2, c)) ** 2 for c in odd)
    P4 = sum(abs(p(4, c)) ** 2 for c in odd)
    F13 = sum(abs(p(1, c)) * abs(p(1, (3 * c) % n)) for c in odd)
    return H, F2, F4, P2, P4, F13


def main():
    random.seed(3)
    bad = 0
    tested = 0
    for n in (16, 32, 64):
        for _ in range(50):
            k = random.randint(1, 8)
            T = []
            while len(T) < k:
                x = random.randrange(n)
                if x not in T and (x + n // 2) % n not in T:
                    T.append(x)
            H, F2, F4, P2, P4, F13 = moments(n, T)
            E = sum(1 for a, b, c, d in product(T, repeat=4) if (a + b - c - d) % n == 0)
            Ep = sum(1 for a, b, c, d in product(T, repeat=4)
                     if (a + b - c - d) % n == n // 2)
            r = {}
            for a, b in product(T, repeat=2):
                r[(a + b) % n] = r.get((a + b) % n, 0) + 1
            W_comb = sum((r.get(v, 0) - r.get((v + n // 2) % n, 0)) ** 2
                         for v in range(n)) // 2
            D = sum(1 for a, b in product(T, repeat=2)
                    if (a - b) % (n // 4) == 0 and (a - b) % (n // 2) != 0)
            tested += 1
            checks = [
                abs(F2 - H * k) < 1e-6,                                  # mean identity
                abs(F4 - H * (E - Ep)) < 1e-5 * max(1, H * (E - Ep)),    # fourth moment
                (E - Ep) == W_comb,                                      # = half the imbalance
                abs(P2 - H * (k - D)) < 1e-6 * max(1, H * k),
                P4 <= 2 * H * k + 1e-6,
                F13 <= H * k + 1e-6,
                (E - Ep) >= k * k - 1e-9,                                # Cauchy-Schwarz
            ]
            if not all(checks):
                bad += 1
                print("FAIL", n, T, checks)
    print(f"identities: {tested} pair-free sets at n = 16, 32, 64 — failures {bad}")
    assert bad == 0

    kmax = max(k for k in range(1, 500)
               if k * k <= 6 * k ** 1.5 + 11 * k + 6 * sqrt(2 * k))
    print(f"largest k with k^2 <= 6 k^(3/2) + 11k + 6 sqrt(2k):  {kmax}")
    assert kmax == 57

    masses = [k for k in range(5, kmax + 1) if comb(k, 4) % 2 == 0]
    print(f"masses surviving binom(k,4) even: {masses}")
    print(f"count: {len(masses)}  (k <= 4 is excluded since e_4 = prod zeta^t there)")
    assert len(masses) == 26 and masses[0] == 8 and masses[-1] == 57

    # the general constant, keeping the dominant partition (2,1^{j-2}) separate
    print("\ngeneral j, dominant partition (2,1^{j-2}) with coefficient binom(j,2):")
    print(f"{'j':>3} {'~C_j = binom(j,2)^(j/2)':>24} {'exact where known':>20}")
    for j, exact in ((2, "1"), (3, "12"), (4, "57"), (5, "-"), (6, "-"), (7, "-")):
        print(f"{j:>3} {comb(j,2)**(j/2):>24.0f} {exact:>20}")
    thr = [j for j in range(2, 20) if comb(j, 2) ** (j / 2) < 2 ** 19]
    print(f"\nnon-vacuous at the prize (|T| ~ 2^19) for j <= {max(thr)}")
    assert max(thr) == 7

    print("\nPASS — NS1003 §40.  safety(4) is reduced to 26 masses, not closed. "
          "The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
