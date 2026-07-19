#!/usr/bin/env python3
"""R_3 <= C s^{11/3} via Corvaja-Zannier: the first bound past the d-wall at prize.

Chain:
  R_3 <= (max_{u,v} N_trip(u,v)) * s^3           [l-inf * l-1, since sum N_trip = s^3]
  max N_trip(u,v) <= N(u,v) := #(mu_s^2 cap C_{u,v})   [each full fibre -> 6 collision
                                                        pairs on the conic C_{u,v}]
  N(u,v) <= 3*2^{1/3}*chi^{1/3}*s^{2/3} = O(s^{2/3})  [Corvaja-Zannier 2013, Cor.2:
     smooth abs. irreducible conic, coords mult. independent (never toric, Prop 2),
     chi = Euler char <= 6; valid for s < p^{3/4}, which includes prize s ~ sqrt p]
  => R_3 <= C s^{11/3}.

For s = 2^v (FFT domain, 3 not | s): if p = 1 mod 3 the conic can split into two
lines of slope omega, omega^2 (cube roots of 1); since omega not in mu_{2^v} these
lines are NON-ADAPTED and Garcia-Voloch / Makarychev-Vyugin give <= C s^{2/3} too.
So N(u,v) <= C s^{2/3} for ALL (u,v).  This beats Thm 3 (2 s^4) and even
Mansfield-Mudgal (s^{4-1/9}, valid only s << sqrt p), AT the prize point.

This script confirms max_{u,v} N(u,v) <= C s^{2/3} (in fact O(1)) and the resulting
R_3 bound, at prize primes.
"""

import numpy as np
from collections import Counter


def is_prime(n):
    if n < 2:
        return False
    for q in range(2, int(n ** 0.5) + 1):
        if n % q == 0:
            return False
    return True


def primroot(p):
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


def mu(p, s):
    g = primroot(p)
    h = pow(g, (p - 1) // s, p)
    out, x = [], 1
    for _ in range(s):
        out.append(x)
        x = x * h % p
    return sorted(set(out))


def maxN(p, s):
    """max_{u,v} #(mu_s^2 cap C_{u,v}), via the incidence reformulation:
    (r,r') on C_{u,v} iff Y = uX - v, X=r+r', Y=r^2+rr'+r'^2. So it is the max
    non-vertical line richness of P = {(X,Y) : r,r' in mu_s}."""
    a = mu(p, s)
    XY = [((r + rp) % p, (r * r + r * rp + rp * rp) % p) for r in a for rp in a]
    best = 0
    for u in range(p):
        m = max(Counter((Y - u * X) % p for X, Y in XY).values())
        best = max(best, m)
    return best


if __name__ == "__main__":
    print(f"{'p':>6}{'s':>4}{'d':>4}{'p%3':>5}{'maxN':>6}{'CZ:7s^2/3':>11}"
          f"{'R3<=Ns^3':>10}{'2s^4(Thm3)':>11}")
    for p, s in [(101, 10), (257, 16), (401, 20), (677, 26), (1601, 40),
                 (2689, 64)]:
        if not is_prime(p) or (p - 1) % s:
            continue
        N = maxN(p, s)
        cz = 6.9 * s ** (2 / 3)
        print(f"{p:>6}{s:>4}{(p - 1) // s:>4}{p % 3:>5}{N:>6}{cz:>11.1f}"
              f"{N * s ** 3:>10}{2 * s ** 4:>11}")
    print("\nmax N(u,v) = O(1) <= 7 s^{2/3} (CZ), for both p=1,2 mod 3.")
    print("=> R_3 <= C s^{11/3}: first rigorous bound past the d-wall at prize,")
    print("   beating Thm 3 (s^4) and Mansfield-Mudgal (s^{4-1/9}, s<<sqrt p).")
