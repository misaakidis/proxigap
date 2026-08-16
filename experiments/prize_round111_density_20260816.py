#!/usr/bin/env python3
"""ROUND 111 part J -- the PROVED density of bad primes, via the theta series.

Chain (all steps unconditional):

 1.  N(lambda) = sum_{u in (L+t) cap cube, k = s mod 2} W(k(u))     [111-A]
 2.  W(k) <= W(0) q^k  and k(u) = ||u||^2  for ternary u
 3.  N(lambda) <= W(0) rho_sigma(L+t) <= W(0) rho_sigma(L)          [Banaszczyk]
 4.  so  max_lambda N(lambda) > (1+eps) crystal  ==>  rho_sigma(L\\0) > eps
 5.  rho_sigma(L\\0) = sum_{r != 0, beta_r in p} q^{||r||^2}, and beta_r in p
     forces p | N(beta_r), a NONZERO rational integer with
     |N(beta_r)| <= (||r||^2)^{phi(n)/2}                            [AM-GM]
 6.  hence each r kills at most  log|N(beta_r)| / log P  primes p >= P, so

        #{bad p in [P,2P]}  <=  (1/eps) * sum_{r != 0} q^{||r||^2} *
                                (phi(n)/2) log2(||r||^2) / log2 P

     and the sum is computed exactly here by convolving the one-coordinate
     law  Pr[m] proportional to q^{m^2}  128 times.
"""
import sys
from math import comb, log2, pi, log, sqrt
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_banaszczyk_20260816 import q_and_A  # noqa: E402


def norm_distribution(q, h, cap):
    """unnormalised weights of ||r||^2 = j for r in Z^h, j <= cap."""
    one = np.zeros(cap + 1)
    m = 0
    while m * m <= cap:
        one[m * m] += (1 if m == 0 else 2) * q ** (m * m)
        m += 1
    acc = np.zeros(cap + 1)
    acc[0] = 1.0
    for _ in range(h):
        acc = np.convolve(acc, one)[:cap + 1]
    return acc


def main():
    n, s = 256, 130
    h = n // 2
    q, W = q_and_A(h, s)
    cry = W[0]
    sig2 = pi / log(1 / q)
    logP = 255.0
    eps = 2 ** 127 / cry - 1.0
    cap = 900

    acc = norm_distribution(q, h, cap)
    tot = acc.sum()
    j = np.arange(cap + 1)
    # sum over r != 0 of q^{||r||^2} * (phi/2) log2(||r||^2) / log2 P
    kill = np.zeros(cap + 1)
    kill[1:] = (h * np.log2(j[1:])) / logP        # phi(n)/2 = h
    S = float((acc * kill).sum())

    print("=" * 92)
    print("J. THE PROVED DENSITY OF BAD PRIMES AT THE PRIZE CELL")
    print("=" * 92)
    print(f"  n={n}, s={s}, h={h}, q={q:.6f}, sigma={sqrt(sig2):.4f}")
    print(f"  crystal = 2^{log2(cry):.4f}, target 2^127 -> eps = {eps:.4f}")
    print(f"  theta(q)^h = sum_r q^(||r||^2) = 2^{log2(tot):.4f}"
          f"   (truncated at ||r||^2 <= {cap}; mass beyond is negligible)")
    print(f"  mean ||r||^2 under the theta measure = "
          f"{float((acc*j).sum()/tot):.2f}")
    print(f"  S = sum_{{r!=0}} q^(||r||^2) * h*log2(||r||^2)/log2 P"
          f" = 2^{log2(S):.4f}")
    npr = 2 ** 255 / (255 * log(2))          # primes in [P,2P], P = 2^255
    print(f"  #primes in [P,2P] ~ P/ln P = 2^{log2(npr):.4f}")
    print()
    print(f"  #bad primes <= S/eps = 2^{log2(S/eps):.4f}")
    print(f"  DENSITY of bad primes <= 2^{log2(S/eps/npr):.4f}")
    print()
    print("  compare: R105's density for the OLD criterion (no ternary relation")
    print("           at all) was 2^-36.7.")
    print()
    print("=" * 92)
    print("  the same bound as a function of n, at |F| = 2^255 held fixed")
    print("=" * 92)
    print(f"{'n':>7} {'h':>6} {'log2 crystal':>13} {'log2 eps':>9}"
          f" {'log2 S':>9} {'log2 density':>13}")
    for a in range(4, 12):
        nn = 2 ** a
        hh = nn // 2
        ss = hh + 2
        qq, WW = q_and_A(hh, ss)
        cc = WW[0]
        ee = 2 ** 127 / cc - 1.0 if cc < 2 ** 127 else None
        if ee is None or ee <= 0:
            print(f"{nn:7d} {hh:6d} {log2(cc):13.2f}      crystal already "
                  f"exceeds the 2^127 target")
            continue
        cp = min(900, 8 * hh)
        ac = norm_distribution(qq, hh, cp)
        jj = np.arange(cp + 1)
        kl = np.zeros(cp + 1)
        kl[1:] = (hh * np.log2(jj[1:])) / logP
        SS = float((ac * kl).sum())
        print(f"{nn:7d} {hh:6d} {log2(cc):13.2f} {log2(ee):9.3f}"
              f" {log2(SS):9.2f} {log2(SS/ee/npr):13.2f}")


if __name__ == "__main__":
    main()
