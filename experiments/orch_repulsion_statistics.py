#!/usr/bin/env python3
"""THE REPULSION STATISTICS: first measurement of the gcd-repulsion lemma's
quantitative content, at toy scale, across thousands of primes.

The frame (invented this round, exact):
  For each admissible prime p fix x of order 2m in F_p and let
      L_p = { v in Z^m : sum v_i x^i = 0 mod p }
  -- the congruence lattice, det = p, dim m.  A SPORADIC PAIR of classes is a
  nonzero ternary vector in L_p; r mutually congruent classes are r-1 ternary
  lattice vectors.  The r >= 3 patterns of the fifth-moment architecture are
  controlled by the FACTORIAL MOMENTS of
      X_p := #( L_p  intersect  {-1,0,1}^m minus 0 )
  across the prime family.  Poisson behaviour of X_p  <=>  the independence
  heuristic that closes the architecture;  heavy tails / super-Poisson
  factorial moments  <=>  exceptional-prime clustering (the enemy).

  Sub/super-criticality identity: the ternary box has 3^m points against
  det = p, and the difference box {-2..2}^m has 5^m; at the prize
  (m = 128, p ~ 2^255.5) these are 2^-52.6 (SUB) and 2^+41.7 (SUPER),
  with 41.7 = 128 log2(5/4) - 27-ish exactly the repulsion budget.

This script measures X_p exactly at m = 8 (mu_16) for every admissible prime
in a range, and at m = 16 (mu_32) by meet-in-the-middle, and reports factorial
moments against the Poisson prediction, the max, and the closure diagnostic.
"""

from math import comb, log2
from collections import Counter
import itertools


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        y = pow(a, d, n)
        if y in (1, n - 1):
            continue
        for _ in range(s - 1):
            y = y * y % n
            if y == n - 1:
                break
        else:
            return False
    return True


def order_elem(p, order):
    """An element of exact multiplicative order `order` mod p."""
    # find a generator-ish: try small g until g^((p-1)/2q) != 1 for the 2-part
    for g in range(2, 200):
        x = pow(g, (p - 1) // order, p)
        if pow(x, order // 2, p) != 1:
            return x
    raise RuntimeError


def fact_moment(xs, k):
    s = 0
    for x in xs:
        t = 1
        for i in range(k):
            t *= (x - i)
        if t > 0:
            s += t
    return s


def run(m, order, pmin, pmax, step_label):
    print("=" * 74)
    print(f"m = {m} (mu_{order}), primes p = 1 mod {order} in [{pmin}, {pmax}]")
    print("=" * 74)
    primes = [p for p in range(pmin | 1, pmax, 2)
              if p % order == 1 and is_prime(p)]
    print(f"  primes: {len(primes)}")
    half = m // 2
    ternary_half = list(itertools.product((-1, 0, 1), repeat=half))
    Xs, lams = [], []
    for p in primes:
        x = order_elem(p, order)
        mult = [pow(x, i, p) for i in range(m)]
        c1 = Counter()
        for v in ternary_half:
            c1[sum(vi * mi for vi, mi in zip(v, mult[:half])) % p] += 1
        c2 = Counter()
        for v in ternary_half:
            c2[sum(vi * mi for vi, mi in zip(v, mult[half:])) % p] += 1
        X = sum(c1[a] * c2[(-a) % p] for a in c1) - 1     # remove v = 0
        Xs.append(X)
        lams.append((3 ** m - 1) / p)
    N = len(primes)
    print(f"  {'k':>3} {'sum X^(k) (factorial)':>22} {'Poisson: sum lam^k':>20} "
          f"{'ratio':>8}")
    for k in (1, 2, 3, 4, 5):
        fm = fact_moment(Xs, k)
        po = sum(l ** k for l in lams)
        print(f"  {k:>3} {fm:>22} {po:>20.1f} "
              f"{fm/po if po else float('nan'):>8.2f}")
    mx = max(Xs)
    pm = primes[Xs.index(mx)]
    lam_at = (3 ** m - 1) / pm
    print(f"  max X_p = {mx} at p = {pm} (lambda there = {lam_at:.2f})")
    # closure diagnostic: at the max prime, do the ternary lattice vectors
    # close under addition (v+w ternary and in L_p)?
    x = order_elem(pm, order)
    mult = [pow(x, i, pm) for i in range(m)]
    vecs = []
    for v in itertools.product((-1, 0, 1), repeat=m):
        if any(v) and sum(vi * mi for vi, mi in zip(v, mult)) % pm == 0:
            vecs.append(v)
        if len(vecs) > 4000:
            break
    closures = 0
    vs = set(vecs)
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            w = tuple(a + b for a, b in zip(vecs[i], vecs[j]))
            if all(abs(t) <= 1 for t in w) and any(w) and w in vs:
                closures += 1
    npairs = len(vecs) * (len(vecs) - 1) // 2
    print(f"  closure at the worst prime: {closures}/{npairs} vector pairs "
          f"sum to another lattice-ternary vector")
    print(f"  fraction of primes with X >= 1: "
          f"{sum(1 for X in Xs if X >= 1)/N:.3f}   "
          f"(Poisson: {sum(1 - pow(2.718281828, -l) for l in lams)/N:.3f})")
    return Xs, lams


if __name__ == "__main__":
    print(__doc__.split("\n\n")[0])
    print()
    run(8, 16, 2000, 60000, "A")
    print()
    run(16, 32, 2_000_000, 2_600_000, "B")
    print()
    print("Reading: ratio ~ 1 at every k  => Poisson  => the independence")
    print("heuristic that closes the r >= 3 patterns is SUPPORTED at toy scale.")
    print("Ratios growing with k => clustering => exceptional-prime enemy real.")
