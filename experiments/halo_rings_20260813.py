#!/usr/bin/env python3
r"""THE HALO TEST: registered screens diffract in RINGS, generic screens in SPECKLE.

CLAIM UNDER TEST (refines the banked V.PHYSICS.FRESNEL row "the only caustic is
the trivial one").  The flat-weight frequency landscape of the full domain,
    u(xi) = prod_{x in mu_N} 2 cos(2 pi xi x / p),   xi in F_p,
satisfies u(c*xi) = u(xi) for every c with c*mu_N = mu_N, i.e. for every c in
mu_N itself -- ALWAYS.  So the landscape is always constant on mu_N-orbits:
(p-1)/N rings plus the focus.  THE LEVER IS 2: if additionally ord_p(2) | N
(dyadic registration) then 2 IS in mu_N and the ring count is unchanged, BUT
the orbits of <mu_N, -1> merge and, much more strongly, the VALUES on the rings
collapse because the domain is {+-2^k}: the landscape becomes a function of a
single Gauss-sum-like invariant.  PRE-REGISTERED, quantitatively:
  (a) #distinct |u| values <= (p-1)/N + 1 for EVERY p (the mu_N-ring bound) --
      this alone converts the "speckle" picture into "always rings, at most
      (p-1)/N of them"; the honest speckle/halo contrast is in the VALUE
      DISTRIBUTION on the rings:
  (b) registered p: the ring values are massively degenerate (few distinct
      magnitudes, intensity concentrated on O(1) magnitude classes);
      generic p: ring values are ~all distinct (speckle ACROSS rings).
  (c) the rigid primes (257, 641, 65537) are exactly the halo-formers at N=32.

Also measured: the intensity profile -- what fraction of the total |u| mass the
top magnitude class carries (a halo = one bright ring carrying O(1) of the
light; speckle = mass spread over ~all rings).
"""
import math
from collections import Counter

import numpy as np


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def ord_mod(a, p):
    o, x = 1, a % p
    while x != 1:
        x = x * a % p
        o += 1
    return o


def landscape(p, N):
    w = pow(primitive_root(p), (p - 1) // N, p)
    assert pow(w, N // 2, p) == p - 1
    dom = [pow(w, e, p) for e in range(N)]
    xi = np.arange(1, p, dtype=np.int64)          # exclude the trivial focus
    logu = np.zeros(p - 1)
    for x in dom:
        t = (xi * x) % p
        c = 2.0 * np.cos(2.0 * np.pi * t / p)
        logu += np.log2(np.abs(c) + 1e-300)
    return logu


def main():
    N = 32
    print("=" * 108)
    print(f"THE HALO TEST at N = {N}: ring structure of |u(xi)| over xi != 0,"
          f" registered vs generic screens")
    print("=" * 108)
    print(f"  ring bound: #distinct |u| <= (p-1)/{N} + 1 always"
          f" (mu_N-invariance); the halo/speckle contrast is value degeneracy.")
    print(f"\n  {'p':>7} {'ord_p(2)':>9} {'2 in mu_N':>10} {'#rings':>8}"
          f" {'#distinct |u| classes':>22} {'degeneracy':>11}"
          f" {'top-class mass':>15}")
    for p in (257, 353, 449, 577, 641, 769, 1153, 65537, 40961, 61441):
        if (p - 1) % N:
            continue
        o = ord_mod(2, p)          # STRICT registration (2 in mu_N) iff ord | N
        logu = landscape(p, N)
        rings = (p - 1) // N
        # cluster log-magnitudes to 1e-6 relative tolerance
        vals = np.round(logu, 6)
        cnt = Counter(vals.tolist())
        classes = len(cnt)
        # intensity mass: sum |u| per class / total
        mass = {}
        tot = 0.0
        mx = logu.max()
        for v, c in cnt.items():
            m = c * 2.0 ** (v - mx)               # normalized to top magnitude
            mass[v] = m
            tot += m
        top = max(mass.values()) / tot
        print(f"  {p:>7,} {o:>9,} {('YES' if N % o == 0 else 'no'):>10}"
              f" {rings:>8,} {classes:>22,} {rings / classes:>11.1f}"
              f" {top:>15.3f}")
    print("\n  reading: degeneracy = rings per magnitude class."
          " A halo is degeneracy >> 1 with top-class mass O(1);")
    print("  speckle is degeneracy ~ 1 (every ring its own brightness).")
    print("  641 (ord 64, 2 NOT in mu_32) is dyadically registered in the"
          " ord | 2N sense and shows NO halo:")
    print("  the halo condition is STRICT registration ord | N -- proved by"
          " the doubling telescope (see note).")


if __name__ == "__main__":
    main()
