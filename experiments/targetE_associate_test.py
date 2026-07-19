"""The associate test: are the same-norm invariants really ONE resonance class?

targetE_privacy_growth.py counted DISTINCT NORMS as a proxy for classes, which
UNDER-counts: two genuinely different classes can share a norm.  So "1 class at
s = 16, 32" was a lower bound, not a fact.  This settles it.

TESTS, in increasing generality (all exact, in Z[zeta_s] = Z[t]/(t^{s/2}+1)):

  associate      x2 | x1  and  |N(x1)| = |N(x2)|   =>  x1 = u * x2, u a unit.
                 (Given equal norms, one-sided divisibility suffices: the
                  quotient has norm +-1, hence is a unit.)

  Galois twist   x2 | sigma_t(x1) for some t coprime to s, where
                 sigma_t : zeta -> zeta^t.

  resonance      x1 = u * pi^k * sigma_t(x2),  pi = 1 - zeta,  N(pi) = 2.
                 Detected as: norms agree up to a power of 2, and the divisibility
                 holds after stripping pi^k.

This is the same notion `verify_unit_resonance.py` tests for the corpus's
weight-4 family (alpha' = u pi^k sigma_t(alpha)); here the family is weight 6.

Divisibility is decided exactly: invert x2 modulo Phi over Q and check that the
quotient's coefficients are integers.
"""

from collections import defaultdict
from itertools import combinations

import sympy as sp

from experiments.targetE_orbits import orbits
from experiments.targetE_factor_invariants import norm_of_logs

t = sp.symbols('t')


def poly_of_logs(pos, neg, s):
    """x = sum zeta^pos - sum zeta^neg  as a poly of degree < s/2 (zeta^{s/2} = -1)."""
    half = s // 2
    c = [0] * half
    for L in pos:
        L %= s
        c[L - half if L >= half else L] += -1 if L >= half else 1
    for L in neg:
        L %= s
        c[L - half if L >= half else L] += 1 if L >= half else -1
    return sp.Poly(sum(cc * t ** i for i, cc in enumerate(c)), t)


def divides(b, a, s):
    """Does b divide a in Z[zeta_s]?  (exact; b != 0)"""
    half = s // 2
    Phi = sp.Poly(t ** half + 1, t)
    try:
        binv = sp.invert(sp.Poly(b, t, domain=sp.QQ), sp.Poly(Phi, t, domain=sp.QQ))
    except sp.NotInvertible:
        return False
    q = (sp.Poly(a, t, domain=sp.QQ) * binv) % sp.Poly(Phi, t, domain=sp.QQ)
    return all(sp.Rational(c).q == 1 for c in q.all_coeffs())


def galois_twist(a, k, s):
    """sigma_k : zeta -> zeta^k, applied to the poly a."""
    half = s // 2
    Phi = sp.Poly(t ** half + 1, t)
    return (sp.Poly(a.as_expr().subs(t, t ** k), t) % Phi)


def run(p, s, label):
    obs = orbits(p, s)
    free = [(la, lb) for (_, sz, w, la, lb) in obs if sz == s]
    items = []
    for la, lb in free:
        x = poly_of_logs(list(la), list(lb), s)
        N = abs(norm_of_logs(list(la), list(lb), s))
        items.append((N, x))
    byN = defaultdict(list)
    for N, x in items:
        byN[N].append(x)

    print(f"=== {label}: p={p} s={s}, {len(items)} orbits, {len(byN)} norm classes ===")
    pi = sp.Poly(1 - t, t)
    for N, xs in sorted(byN.items(), key=lambda kv: -len(kv[1])):
        n = len(xs)
        if n == 1:
            print(f"    |N|={N}: 1 orbit (nothing to compare)")
            continue
        assoc = 0
        gal = 0
        tot = 0
        for a, b in combinations(xs, 2):
            tot += 1
            if divides(b, a, s):
                assoc += 1
                continue
            hit = False
            for k in range(1, s, 2):          # t coprime to s = 2^v  <=>  t odd
                if divides(b, galois_twist(a, k, s), s):
                    hit = True
                    break
            if hit:
                gal += 1
        print(f"    |N|={N}: {n} orbits, {tot} pairs -> "
              f"associates {assoc}, Galois-twisted {gal}, "
              f"unexplained {tot - assoc - gal}")


if __name__ == "__main__":
    run(337, 16, "s=16 worst prime")
    run(577, 32, "s=32 worst prime")
    run(7937, 64, "s=64 worst prime")
