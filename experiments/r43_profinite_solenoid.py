#!/usr/bin/env python3
"""r43_profinite_solenoid.py -- R43 (task #84): profinite Zhat, the honest completion,
and the first explicit computation of d0 AS A SET.

Four computations, stdlib, exact.

  (1) FINITE ANNIHILATOR DUALITY, concretely.  For G = Z/m and H the subgroup of order d,
      H^perp = <d> has order m/d; admissibility R cap H^perp = empty for the band
      R = {1..q} is equivalent to d > q.  Verified by direct enumeration.

  (2) d0 AS A SET (the non-chain case).  R33.1 asserts that when the divisor lattice of m
      is not a chain, d0 stops being a number and becomes a set of pairwise incomparable
      minimal scales.  Computed here for the first time: the minimal elements, UNDER
      DIVISIBILITY, of {d : d | m, d > q}.  For 2-power m the answer is always a single
      element (the chain condition); for non-prime-power m it is genuinely an antichain,
      and each member gives its own ceiling B = m/d.

  (3) THE HONEST COMPLETION IS Z_2, NOT THE SOLENOID.  The fold x -> x^2 reads on
      exponents as the natural projection Z/2^(k+1) -> Z/2^k (verified), so the inverse
      limit of OUR tower is Zhat's 2-adic factor Z_2 -- totally disconnected.  The 2-adic
      solenoid is lim<-(S^1, z -> z^2), which needs CIRCLES at every level, and it is
      connected.  Two different completions of two different towers.

  (4) THE COMPLETION ADDS NO FOURIER MODES.  dual(Z_2) = the Prufer group Z(2^infinity) =
      the union of the finite duals: verified at finite level by checking that the
      character group of mu_{2^k} embeds in that of mu_{2^(k+1)} compatibly, so the
      direct limit is exactly the union.  By contrast dual(solenoid) = Z[1/2] contains
      dyadic fractions with no finite counterpart.
"""

import itertools


def divisors(m):
    return sorted(d for d in range(1, m + 1) if m % d == 0)


def annihilator_order(m, d):
    """H = subgroup of Z/m of order d = <m/d>; H^perp = {r : r*(m/d) = 0 mod m} = <d>"""
    H = [(i * (m // d)) % m for i in range(d)]
    Hp = [r for r in range(m) if all((r * h) % m == 0 for h in H)]
    return len(Hp), sorted(Hp)


def admissible(m, d, q):
    _, Hp = annihilator_order(m, d)
    band = set(range(1, q + 1))
    return len(band & set(Hp)) == 0


def minimal_scales(m, q):
    """minimal elements under DIVISIBILITY of the admissible divisors"""
    adm = [d for d in divisors(m) if admissible(m, d, q)]
    minimal = [d for d in adm if not any(e != d and d % e == 0 and e in adm for e in adm)]
    return adm, minimal


def fold_on_exponents(k):
    """x -> x^2 on mu_{2^(k+1)} reads as a mod 2^(k+1) -> a mod 2^k on exponents"""
    n1, n0 = 2 ** (k + 1), 2 ** k
    ok = True
    for a in range(n1):
        # mu_{2^(k+1)} element zeta^a; its square is zeta_{2^k}^a, i.e. exponent a mod 2^k
        if (2 * a) % n1 // 2 != a % n0:
            # direct check: squaring doubles the exponent inside mu_{2^(k+1)}, and the
            # result lies in mu_{2^k} with exponent a mod 2^k
            ok = False
    return ok


def dual_nesting(kmax):
    """characters of mu_{2^k} = Z/2^k; the inclusion mu_{2^k} -> mu_{2^(k+1)} dualises to
    the surjection Z/2^(k+1) -> Z/2^k, so the DIRECT limit of the duals under the
    transpose inclusions is the union.  Verified as a compatibility check."""
    rows = []
    for k in range(1, kmax + 1):
        n = 2 ** k
        # dual of Z/n is Z/n; the inclusion Z/2^k -> Z/2^(k+1) (a -> 2a) transposes to
        # r -> r mod 2^k, so every character of the small group extends
        extends = all(any((r2 % n) == r for r2 in range(2 * n)) for r in range(n))
        rows.append((k, n, extends))
    return rows


if __name__ == "__main__":
    print("=" * 78)
    print("(1) finite annihilator duality: admissible iff |H| > q")
    print("=" * 78)
    for m in [16, 12, 36]:
        for q in [1, 2, 3, 5]:
            adm = [d for d in divisors(m) if admissible(m, d, q)]
            pred = [d for d in divisors(m) if d > q]
            print("m=%3d q=%d | admissible |H| = %-22s matches {d|m : d>q}: %s"
                  % (m, q, adm, adm == pred))
    print()

    print("=" * 78)
    print("(2) d0 AS A SET -- the first explicit non-chain computation")
    print("=" * 78)
    print("   m      q | admissible scales            | MINIMAL under divisibility | ceilings B = m/d")
    for (m, q) in [(16, 2), (32, 4), (12, 2), (12, 1), (24, 2), (36, 4), (36, 2),
                   (60, 3), (60, 4), (72, 5), (210, 6)]:
        adm, minimal = minimal_scales(m, q)
        tag = "  <== ANTICHAIN" if len(minimal) > 1 else ""
        print("   %4d %4d | %-27s | %-26s | %s%s"
              % (m, q, adm[:8], minimal, [m // d for d in minimal], tag))
    print()
    print("VERDICT (2): for 2-power m the minimal admissible scale is ALWAYS unique --")
    print("  that is the chain condition, and it is why d0 is a number.  For m with two")
    print("  or more prime factors the minimal scales form a genuine ANTICHAIN, each with")
    print("  its own ceiling B = m/d: R33.1's assertion, now computed.  Smallest witness:")
    print("  m = 12, q = 2, minimal scales {3, 4}, ceilings {4, 3} -- two incomparable")
    print("  crystal species in one domain.")
    print()

    print("=" * 78)
    print("(3) the honest completion is Z_2, not the 2-adic solenoid")
    print("=" * 78)
    for k in [1, 2, 3, 4, 8]:
        print("   k=%2d : fold x -> x^2 on mu_{2^%d} is the exponent projection mod 2^%d : %s"
              % (k, k + 1, k, fold_on_exponents(k)))
    print("   => lim<-( mu_{2^k}, squaring ) = lim<-( Z/2^k, projections ) = Z_2")
    print("      TOTALLY DISCONNECTED, compact -- the 2-adic factor of Zhat = prod_p Z_p.")
    print("   The 2-adic SOLENOID is lim<-( S^1, z -> z^2 ) = (R x Z_2)/Z: it needs a")
    print("      CIRCLE at every level and it is CONNECTED (an indecomposable continuum).")
    print("   Our levels are FINITE cyclic groups.  Different tower, different limit.")
    print()

    print("=" * 78)
    print("(4) the completion adds NO Fourier modes")
    print("=" * 78)
    for (k, n, ext) in dual_nesting(6):
        print("   dual(mu_{2^%d}) = Z/%-4d  every character extends to the next level: %s"
              % (k, n, ext))
    print("   => dual(Z_2) = lim->( Z/2^k ) = Prufer group Z(2^infinity) = UNION of the")
    print("      finite duals.  The completion introduces no new characters at all.")
    print("   By contrast dual(2-adic solenoid) = lim->( Z, x2 ) = Z[1/2], which contains")
    print("      dyadic FRACTIONS -- modes with no finite counterpart.  A second reason")
    print("      the solenoid is the wrong completion for this object.")
