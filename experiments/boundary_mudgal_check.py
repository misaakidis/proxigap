#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
boundary_mudgal_check.py -- does Mudgal's 1/9 saving suffice at the reserve
boundary (w=2)?  Companion to boundary_collision_separation.md.

The collision-separation conversion gives, for m-subsets of mu_s subset F_p^*,
  Sum_z X_z^2  =  C(s,m)  +  Sum_{d>2} C(s-2d, m-d) * P_d,     [EXACT identity]
  P_d  <=  J_d^{(2)}(mu_s) / (d!)^2  <=  s^{2d-2-1/9} / (d!)^2  [Mudgal input].
X_z = #{ m-subset M of mu_s : (p1(M), p2(M)) = z mod p }.

QUESTION. Is the Mudgal-BOUND
  MUD := C(s,m) + Sum_{d>=3} C(s-2d, m-d) * s^{2d-2-1/9} / (d!)^2
<= poly * ANNEALED (concentration certified), or does it blow up (1/9 too weak)?
And separately: does the TRUE second moment Sum_z X_z^2 (exact enumeration)
concentrate at the annealed value regardless (so the boundary is safe in truth,
even if Mudgal's bound is loose)?

Benchmarks:
  DIAG    = C(s,m)                        (Sum X_z >= this; the diagonal)
  ANNEAL  = C(s,m) + C(s,m)^2 / p^2       (diagonal + equidistributed off-diag)

PRE-REGISTERED PREDICTIONS (before run):
  P1 (truth). EXACT Sum X_z^2 ~ ANNEAL: (EXACT - DIAG)/(ANNEAL - DIAG) = O(1)
     across s -- the true fibers concentrate at the boundary (gas ~ annealed),
     up to a bounded structured (condensate) excess.
  P2 (Mudgal bound). MUD / ANNEAL GROWS with s (toward sqrt p): the analytic
     term ratio (m/s)^d * s^{2d-2-1/9} / C(s,m)-normalized ~ m^d * s^{d-2-1/9}
     grows in s,d, so the Mudgal 1/9 bound is NOT poly-tight -- it over-counts
     the (concentrated) truth. If so: boundary is 2nd-moment-safe in TRUTH but
     Mudgal's 1/9 does not PROVE it; a stronger Vinogradov exponent is needed.
  P3 (honest scope). Even a tight 2nd moment is not Lambda_max (need the ladder).

CAVEAT. Small s (<= 24) for exact enumeration; p ~ 1000 so s < sqrt p is the
boundary. Trend, not asymptotics.
"""

import sys
from math import comb
from itertools import combinations
from collections import Counter


def primroot(p):
    o = p - 1; m = o; fac = set(); d = 2
    while d * d <= m:
        while m % d == 0:
            fac.add(d); m //= d
        d += 1
    if m > 1:
        fac.add(m)
    for g in range(2, p):
        if all(pow(g, o // f, p) != 1 for f in fac):
            return g
    raise RuntimeError


def mu(s, p):
    assert (p - 1) % s == 0
    w = pow(primroot(p), (p - 1) // s, p)
    out = [1]
    for _ in range(s - 1):
        out.append(out[-1] * w % p)
    return out


def exact_second_moment(s, m, p):
    """Sum_z X_z^2 and max_z X_z (= Lambda_max) by enumerating m-subsets."""
    G = mu(s, p)
    sq = [(g * g) % p for g in G]
    cnt = Counter()
    for M in combinations(range(s), m):
        p1 = 0; p2 = 0
        for i in M:
            p1 += G[i]; p2 += sq[i]
        cnt[(p1 % p, p2 % p)] += 1
    return sum(c * c for c in cnt.values()), max(cnt.values())


def mudgal_bound(s, m, p):
    """C(s,m) + Sum_{d>=3} C(s-2d, m-d) * s^{2d-2-1/9} / (d!)^2  (constant 1)."""
    from math import factorial
    tot = float(comb(s, m))
    for d in range(3, min(m, s // 2) + 1):
        if s - 2 * d < m - d or m - d < 0:
            continue
        Jd = s ** (2 * d - 2 - 1.0 / 9)
        tot += comb(s - 2 * d, m - d) * Jd / (factorial(d) ** 2)
    return tot


def run():
    print("Reserve-boundary w=2 check: TRUE 2nd moment vs annealed vs Mudgal "
          "bound.\n")
    cases = [(1009, 12, 6), (1009, 14, 7), (1009, 16, 8), (1009, 18, 9),
             (1009, 24, 12)]
    print(f"{'p':>5} {'s':>3} {'m':>3} {'s/√p':>6} | {'maxXz':>6} "
          f"{'EXACT ΣX²':>11} {'(E-D)/(A-D)':>12} {'MUD/ANNEAL':>11}")
    sys.stdout.flush()
    for p, s, m in cases:
        diag = comb(s, m)
        anneal = diag + diag * diag / p ** 2
        exact, maxXz = exact_second_moment(s, m, p)
        mud = mudgal_bound(s, m, p)
        offr = (exact - diag) / (anneal - diag) if anneal > diag else float('nan')
        print(f"{p:>5} {s:>3} {m:>3} {s / p**0.5:>6.2f} | {maxXz:>6} "
              f"{exact:>11} {offr:>12.1f} {mud / anneal:>11.3g}")
        sys.stdout.flush()

    print("\nReading:")
    print("  maxXz = Lambda_max (the prize object). If O(1) while (E-D)/(A-D)>>1,")
    print("     the 2nd-moment excess is many small collisions, NOT a heavy fiber")
    print("     -> boundary safe via Lambda_max<=poly*max(1,A), 2nd moment a detour.")
    print("  (E-D)/(A-D): true off-diag / annealed off-diag. >>1 = structured")
    print("     excess (small subgroups less additively uniform); ->1 as s->√p.")
    print("  MUD/ANNEAL: Mudgal 1/9 bound vs annealed. If large/growing, 1/9 is")
    print("     too weak to certify concentration (over-counts even the truth).")


if __name__ == "__main__":
    run()
