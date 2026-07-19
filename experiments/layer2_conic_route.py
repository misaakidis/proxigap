#!/usr/bin/env python3
"""Layer-2 attack round 1: the conic route — R_3 <= C s^{11/3}, beating
Mansfield-Mudgal's s^{4-1/9} at the seed.

Observation (step-back): the ordered-triple fiber
  X(z) = #{(b1,b2,b3) in mu_s^3 : b1+b2+b3 = sigma, b1^2+b2^2+b3^2 = q},
z = (sigma, q), injects into the mu_s x mu_s points of the CONIC
  C_z : 2x^2 + 2xy + 2y^2 - 2 sigma (x+y) + (sigma^2 - q) = 0
(eliminate b3 = sigma - b1 - b2; dropping the b3-membership condition only
increases the count).  The conic's quadratic part 2(x^2+xy+y^2) is fixed and
non-monomial, so C_z is NEVER a subtorus translate; it degenerates into
lines through the origin iff sigma = q = 0 (and 3 | p-1): x = omega y,
omega a primitive cube root — exactly the mu_3-condensate fiber.  For all
other z, the degree-2 toric-point bound (Corvaja-Zannier / Makarychev-
Vyugin, absolute constant at fixed degree) gives
  X(z) <= #(mu_s^2 on C_z) <= C max(s^{2/3}, s^2/p).
Summing R_3 = Sum_z X(z)^2 <= X(0,0)^2 + max_gas X * Sum_z X = O(s^2) +
C s^{2/3} * s^3:

  THEOREM (conic route):  R_3 <= C s^{11/3}   for s <= p^{3/4}.

s^{11/3} = s^{3.667} < s^{4-1/9} = s^{3.889} (MM): new best seed bound,
from a bound ALREADY IN THE CORPUS (sweep #9) whose R_3-consequence was
never drawn.  The remaining seed gap is now: gas max s^{2/3} -> s^eps.

PREDICTIONS (registered):
  L1: conic-injection identity exact — X(z) <= #(mu^2 on C_z) with equality
      when the b3-membership is appended; verified by direct enumeration at
      (p,s) = (1009,36), (577,24).
  L2: max over gas z (z != (0,0)) of X(z) <= 4 s^{2/3} at all tested
      domains; the (0,0) fiber at 3|s domains is line-structured (~2s/3
      scale... <= 2s) and absent when 3 does not divide s.
  L3: accounting: R_3 (computed exactly) = Sum_z X^2, and
      R_3 - D_3 <= C s^{11/3} with C <= 4 at tested domains; the measured
      gas-max trend in p at fixed s-shape DECREASES (suggesting the true
      gas max is far below s^{2/3} — the s^eps question).
"""

import math
from collections import Counter

import numpy as np


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def run(p, s):
    d = (p - 1) // s
    g = primitive_root(p)
    zeta = pow(g, d, p)
    mu = sorted({pow(zeta, i, p) for i in range(s)})
    muset = set(mu)
    print(f"\n=== p={p}, s={s} (s/sqrt p = {s/math.sqrt(p):.2f}, "
          f"3|s: {s % 3 == 0}) ===")
    # exact fiber census over ordered triples
    fib = Counter()
    for b1 in mu:
        for b2 in mu:
            for b3 in mu:
                fib[((b1 + b2 + b3) % p,
                     (b1 * b1 + b2 * b2 + b3 * b3) % p)] += 1
    R3 = sum(v * v for v in fib.values())
    D3 = 6 * s ** 3 - 9 * s ** 2 + 4 * s  # exact ordered multiset diagonal
    N3 = s ** 6 / p ** 2
    # L1: conic identity spot check at 200 random realized z
    import random
    rng = random.Random(11)
    zs = rng.sample(list(fib.keys()), min(200, len(fib)))
    ok = True
    for (sig, q) in zs:
        cnt_conic = 0
        cnt_full = 0
        for x in mu:
            # 2x^2+2xy+2y^2-2 sig(x+y)+(sig^2-q)=0 solve for y
            A, B, C = 2, (2 * x - 2 * sig) % p, \
                (2 * x * x - 2 * sig * x + sig * sig - q) % p
            disc = (B * B - 4 * A * C) % p
            roots = []
            if disc == 0:
                roots = [(-B * pow(2 * A, -1, p)) % p]
            elif pow(disc, (p - 1) // 2, p) == 1:
                r = pow(disc, (p + 1) // 4, p) if p % 4 == 3 else \
                    tonelli(disc, p)
                inv2A = pow(2 * A, -1, p)
                roots = [((-B + r) * inv2A) % p, ((-B - r) * inv2A) % p]
            for y in roots:
                if y in muset:
                    cnt_conic += 1
                    if (sig - x - y) % p in muset:
                        cnt_full += 1
        if cnt_full != fib[(sig, q)]:
            ok = False
    print(f"L1 conic identity (with b3-membership): "
          f"{'PASS' if ok else 'FAIL'} on {len(zs)} fibers")
    # L2/L3
    deg_fiber = fib.get((0, 0), 0)
    gas_max = max(v for z, v in fib.items() if z != (0, 0))
    print(f"L2 gas max X = {gas_max}  vs 4 s^(2/3) = {4 * s ** (2/3):.1f}  "
          f"(ratio {gas_max / s ** (2/3):.2f});  X(0,0) = {deg_fiber} "
          f"(2s = {2 * s})")
    print(f"L3 R_3 = {R3}, D_3 = {D3}, N_3 = {N3:.0f}; "
          f"(R_3 - D_3)/s^{{11/3}} = {(R3 - D3) / s ** (11/3):.2f}")


def tonelli(n, p):
    q, ss = p - 1, 0
    while q % 2 == 0:
        q //= 2
        ss += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = ss, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
    while t != 1:
        i, tt = 0, t
        while tt != 1:
            tt = tt * tt % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r


if __name__ == "__main__":
    run(577, 24)
    run(1009, 36)
    run(2017, 48)
    run(4093, 66)
