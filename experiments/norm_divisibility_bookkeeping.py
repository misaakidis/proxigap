#!/usr/bin/env python3
"""
norm_divisibility_bookkeeping.py -- verify the exact norm-map divisibility identity.

Signed sum over mu_{2^v}:  alpha = sum_{i} zeta^{a_i} - sum_{j} zeta^{b_j}  (kappa plus, kappa minus).
Relative norm (fold Q(zeta_s)/Q(zeta_{s/2})): N(alpha) = alpha * conj(alpha),  conj: zeta -> -zeta.
Banked (norm_fold.py): N(alpha) mod p = 0  <=>  alpha=0 or conj(alpha)=0  mod p.

Counting corollary to verify:
   #{alpha : p | N(alpha)} = #{p|alpha} + #{p|conj} - #{p|alpha AND p|conj}
                           = 2*E - Cond,   E=#{p|alpha}=#{p|conj},  Cond=#{p|alpha and p|conj}.
(conj is an involution on tuples, so #{p|alpha}=#{p|conj}.)
Cond = both components vanish = the antipodal condensate (p|alpha_0 and p|alpha_1).
This is the exact rung norm-bookkeeping (level v -> level v-1 via N).
"""
import numpy as np
from sympy import isprime
from itertools import product


def zroot(p, s):
    # primitive s-th root of unity in F_p (s | p-1)
    for g in range(2, p):
        z = pow(g, (p - 1) // s, p)
        if pow(z, s, p) == 1 and all(pow(z, s // q, p) != 1 for q in [2]):
            # order exactly s
            if all(pow(z, s // d, p) != 1 for d in range(2, s) if s % d == 0):
                return z
    raise RuntimeError


def check(p, v, kappa=3):
    s = 2 ** v
    z = zroot(p, s)
    zpow = [pow(z, k, p) for k in range(s)]           # zeta^k
    neg1 = pow(z, s // 2, p)                            # -1 = zeta^{s/2}
    E = 0; Econj = 0; both = 0; Nzero = 0
    # alpha = sum zeta^{a_i} - sum zeta^{b_j}; conj: zeta^k -> (-1)^k zeta^k
    for a in product(range(s), repeat=kappa):
        for b in product(range(s), repeat=kappa):
            al = (sum(zpow[k] for k in a) - sum(zpow[k] for k in b)) % p
            # conj(alpha): zeta^k -> (-zeta)^k = (-1)^k zeta^k
            cj = (sum((zpow[k] if k % 2 == 0 else (-zpow[k]) % p) for k in a)
                  - sum((zpow[k] if k % 2 == 0 else (-zpow[k]) % p) for k in b)) % p
            N = (al * cj) % p
            da = (al == 0); dc = (cj == 0)
            E += da; Econj += dc; both += (da and dc); Nzero += (N == 0)
    ok1 = (E == Econj)
    ok2 = (Nzero == 2 * E - both)
    print(f"p={p:>5} v={v} s={s:>3} kappa={kappa} | #p|a={E:>6} #p|conj={Econj:>6} "
          f"both(Cond)={both:>5} #p|N={Nzero:>6}  2E-Cond={2*E-both:>6} "
          f"[{'OK' if ok1 and ok2 else 'FAIL'}]")


if __name__ == "__main__":
    # small s, primes p = 1 mod s
    for (p, v) in [(17, 3), (41, 3), (97, 4), (73, 3)]:
        s = 2 ** v
        if (p - 1) % s == 0 and isprime(p):
            check(p, v, kappa=2)
            check(p, v, kappa=3)
