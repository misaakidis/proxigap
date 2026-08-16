#!/usr/bin/env python3
"""ROUND 140 -- the two-level (fold-factorized) Theorem A at rung 4, exact.

RUNG 4 (t = 4): sets S, |S| = s = k-1+t, with p_1(S) AND p_2(S) pinned.

DECOMPOSITION (to verify exactly).  With pairs {+-alpha^i}, i = 0..h-1:
   u_i = [alpha^i in S] - [-alpha^i in S]  in {-1,0,1}   (ternary, level 1)
   f_i = 1 iff BOTH of +-alpha^i in S                     (binary, on Z(u))
   |S| = k(u) + 2|f|,   p_1(S) = sum u_i alpha^i,
   p_2(S) = sum_i |u_i| beta^i + 2 sum_{i in Z(u)} f_i beta^i,   beta = alpha^2.
So, exactly:
   N(lam1, lam2) = sum_{u ternary, syn_alpha(u) = lam1}
                     #{ f binary on Z(u), |f| = (s-k(u))/2,
                        sum f_i beta^i = (lam2 - sum|u_i|beta^i)/2 mod p }.
The inner count is a LEVEL-DOWN fixed-weight class count over the beta-domain
(the prime p_2 of Z[zeta_{n/2}]); its own antipodal structure is the pairing
i <-> i + h/2  (beta^{i+h/2} = -beta^i).

This script verifies the decomposition cell-by-cell at n = 16 against brute
force, evaluates the two-level bound against the measured max, and computes
the prize-scale certificate-kill for the level-2 and the two-prime (p*p_3)
lattices from exact shell counts of Z^64 and Z^128.
"""
import sys
import itertools
from math import comb, log2
from collections import defaultdict

import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup


# ---------------------------------------------------- exact verification ----
def brute(n, k, s, p, alpha):
    mu = [pow(int(alpha), i, p) for i in range(n)]
    N = defaultdict(int)
    for S in itertools.combinations(mu, s):
        p1 = sum(S) % p
        p2 = sum(v * v for v in S) % p
        N[(p1, p2)] += 1
    return N


def decomposed(n, k, s, p, alpha):
    h = n // 2
    beta = pow(int(alpha), 2, p)
    apow = [pow(int(alpha), i, p) for i in range(h)]
    bpow = [pow(beta, i, p) for i in range(h)]
    inv2 = pow(2, p - 2, p)
    N = defaultdict(int)
    for kk in range(s % 2, min(h, s) + 1, 2):
        W = (s - kk) // 2
        for supp in itertools.combinations(range(h), kk):
            zset = [i for i in range(h) if i not in supp]
            if W > len(zset):
                continue
            base2 = sum(bpow[i] for i in supp) % p
            for signs in itertools.product((-1, 1), repeat=kk):
                lam1 = sum(sg * apow[i] for sg, i in zip(signs, supp)) % p
                for F in itertools.combinations(zset, W):
                    lam2 = (base2 + 2 * sum(bpow[i] for i in F)) % p
                    N[(lam1, lam2)] += 1
    return N


def main():
    print("=" * 100)
    print("140. TWO-LEVEL THEOREM A AT RUNG 4 -- exact decomposition, verified")
    print("=" * 100)
    n, k = 16, 8
    s = k - 1 + 4                               # rung t = 4  ->  s = 11
    for p in (17, 97, 113):
        if not (is_prime(p) and (p - 1) % n == 0):
            continue
        alpha, _ = setup(n, p)
        A = brute(n, k, s, p, alpha)
        B = decomposed(n, k, s, p, alpha)
        same = (A == B)
        mx = max(A.values())
        print(f"  n=16, s={s}, p={p:4d}: decomposition == brute force: {same};"
              f"  max class = {mx}  (R129-era measured: 17/4/3 at 17/97/113)")
        assert same

    # -------------------------------------------------- prize-scale inputs --
    print()
    print("=" * 100)
    print("PRIZE SCALE: certificate-kill of the deeper-level lattices, from exact shell counts")
    print("=" * 100)
    M = 700
    t = [0] * (M + 1)
    j = 0
    while j * j <= M:
        t[j * j] += 1 if j == 0 else 2
        j += 1

    def pm(a, b, M):
        c = [0] * (M + 1)
        for i, ai in enumerate(a):
            if ai:
                for jj in range(min(M - i, len(b) - 1) + 1):
                    if b[jj]:
                        c[i + jj] += ai * b[jj]
        return c

    def polpow(base, e, M):
        P = [1] + [0] * M
        b = base[:]
        while e:
            if e & 1:
                P = pm(P, b, M)
            e >>= 1
            if e:
                b = pm(b, b, M)
        return P

    for dim, name, cert in ((64, "p_2 in Z[zeta_128]  (det p,   cert p^{2/64})", 2 ** (2 * 255 / 64)),
                            (128, "p*p_3 in Z[zeta_256] (det p^2, cert (p^2)^{2/128})", 2 ** (2 * 2 * 255 / 128))):
        N = polpow(t, dim, M)
        c = int(cert)
        for lq in (0.98507, 0.5):               # log2(1/q) per unit norm
            tot = None
            for m in range(c, M + 1):
                if N[m] == 0:
                    continue
                v = log2(N[m]) - lq * m
                tot = v if tot is None else max(tot, v) + log2(1 + 2 ** (min(tot, v) - max(tot, v)))
            print(f"  {name}")
            print(f"     certificate = {c};  nome with log2(1/q) = {lq}:"
                  f"  sum_(m>=cert) N_m q^m  <=  2^{tot:8.2f}"
                  f"   {'(KILLED)' if tot < 0 else '(NOT killed at this nome)'}")
    print()
    print("  (Upper bounds: they use ALL Z^dim vectors above the certificate norm --")
    print("   no arithmetic input beyond the certificate itself, which is Theorem 132-A's")
    print("   rank-1 case for the respective ideal.)")

    # -------------------------------------------------- the relaxed targets --
    print()
    print("=" * 100)
    print("THE BACKTRACKING TABLE -- what unconditional bound closes each rung")
    print("=" * 100)
    # rung 3: N3 <= C(128,65) * rho_q(p),   need <= 2^127
    r3 = 127 - log2(comb(128, 65))
    # rung 4: N4 <= g(1) * rho-type factor;  g(1) = max_k inner-crystal at k=1
    g1 = comb(63, 32)
    r4 = 127 - log2(g1)
    print(f"  rung 3 (delta = 125/256): N3 <= C(128,65)*rho_q(p);       need rho_q(p)      <= 2^{r3:6.2f}   (proved 2^102.46)")
    print(f"  rung 4 (delta = 124/256): N4 <= C(63,32)*rho-factor;      need rho-factor    <= 2^{r4:6.2f}   (proved: nome-dependent)")
    print(f"      inner level-2 factor is certificate-killed (above);  the whole gap is the OUTER ternary sum.")


if __name__ == "__main__":
    main()
