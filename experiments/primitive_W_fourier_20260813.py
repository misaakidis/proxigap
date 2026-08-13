#!/usr/bin/env python3
r"""THE PRIMITIVE W(S,D) IN FREQUENCY SPACE: where the difficulty actually sits.

EXACT IDENTITY.  With v_c = (x_c^k)_{k in D} and u_S(xi) = prod_{c in S}
2cos(2π<xi,v_c>/p),
        W(S,D) = (1/p^r) * sum_{xi in F_p^r} u_S(xi),        u_S(0) = 2^|S|.
So W is an AVERAGE OF u OVER FREQUENCIES: the xi = 0 term alone gives the
annealed value 2^|S|/p^r, and everything else must cancel.

THREE MEASURED CLAIMS (all at D = {1}, S a subset of mu_N, so every demand is
odd and v_{-x} = -v_x):

 (M1) MAHLER FLATNESS.  For a generic S the typical size of u is 2^{O(sqrt s)},
      not 2^{Theta(s)}, because the mean of log2|2cos| over the circle is ZERO
      (Mahler measure of 1 + z).  Measured: mean and sd of log2|u| over all xi.

 (P) POSITIVITY <=> CRYSTAL [PROVED].  If S = -S then the frequencies pair as
      2cos(theta) * 2cos(-theta) = (2cos theta)^2, so u_S >= 0 POINTWISE: there
      is NO cancellation, and W equals its own triangle bound.  That -- not any
      estimate -- is why crystals are large (W >= 2^{|S|/2} by pairing signs).
      For a generic S the same sum cancels down to ~annealed.  The whole strip
      is the question of how much cancellation a support without symmetry must
      have.

 (C) THE TRIANGLE CERTIFICATE.  sum_xi |u|/p^r is a computable upper bound for
      W; whenever it is < 1 it PROVES W = 0 for that support.  Measured: how
      often, and how far it is from the truth.

PRE-REGISTERED: (M1) generic mean log2|u| ~ 0 with sd ~ sqrt(s); (P) exact by
proof; (C) the triangle bound is tight (ratio 1.000) on crystal supports and
exponentially loose on generic ones.
"""
import math
import random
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


def exact_W(xs, p):
    """D = {1}: exact count of +-1 signings summing to 0 mod p, by MITM."""
    s = len(xs)
    h = s // 2
    lo = Counter()
    for mask in range(1 << h):
        v = sum(xs[i] if (mask >> i) & 1 else -xs[i] for i in range(h)) % p
        lo[v] += 1
    tot = 0
    for mask in range(1 << (s - h)):
        v = sum(xs[h + i] if (mask >> i) & 1 else -xs[h + i]
                for i in range(s - h)) % p
        tot += lo.get((-v) % p, 0)
    return tot


def profile(xs, p):
    """statistics of u(xi) = prod 2cos(2 pi xi x_c / p) over all xi."""
    xi = np.arange(p, dtype=np.int64)
    logu = np.zeros(p)
    prod = np.ones(p)
    for x in xs:
        t = (xi * x) % p
        c = 2.0 * np.cos(2.0 * np.pi * t / p)
        prod *= c
        logu += np.log2(np.abs(c) + 1e-300)
    W = prod.sum() / p
    tri = np.abs(prod).sum() / p
    return W, tri, logu, prod


def main():
    p, N = 786433, 64          # 786433 = 3*2^18 + 1, so mu_64 < F_p^*
    assert (p - 1) % N == 0
    w = pow(primitive_root(p), (p - 1) // N, p)
    assert pow(w, N // 2, p) == p - 1
    dom = [pow(w, e, p) for e in range(N)]
    rng = random.Random(20260813)

    print("=" * 104)
    print(f"W(S, {{1}}) in frequency space:  S subset of mu_{N} in F_{p},"
          f"  W = (1/p) sum_xi u(xi),  u(0) = 2^|S|")
    print("=" * 104)
    print(f"  {'support':>22} {'|S|':>4} {'exact W':>9} {'annealed':>10}"
          f" {'triangle bnd':>13} {'tri/W':>9} {'mean log2|u|':>13}"
          f" {'sd':>7} {'max log2|u|':>12}")

    cases = []
    for s in (16, 24, 32):
        # crystal: S = -S  (pairs {x, -x} = {dom[e], dom[e+32]})
        es = rng.sample(range(N // 2), s // 2)
        cases.append((f"crystal (S = -S)", [dom[e] for e in es]
                      + [dom[e + N // 2] for e in es]))
        # generic: one element per antipodal pair, random signs -> S has no -S pair
        es = rng.sample(range(N // 2), s)
        cases.append((f"generic (no +-pair)",
                      [dom[e + (N // 2 if rng.random() < 0.5 else 0)] for e in es]))
        # coset crystal of order 4 (S = i*S), still -S = S
        if s % 4 == 0:
            es = rng.sample(range(N // 4), s // 4)
            cases.append((f"mu_4-coset union",
                          [dom[(e + j * N // 4) % N] for e in es for j in range(4)]))

    rows = []
    for name, xs in cases:
        s = len(xs)
        Wf, tri, logu, prod = profile(xs, p)
        We = exact_W(xs, p)
        ann = 2.0 ** s / p
        assert abs(Wf - We) < 0.5 + 1e-6 * abs(We), (Wf, We)
        neg = int((prod < -1e-9).sum())
        rows.append((name, s, We, ann, tri, logu.mean(), logu.std(), logu.max(),
                     neg))
        print(f"  {name:>22} {s:>4} {We:>9,} {ann:>10.3f} {tri:>13,.1f}"
              f" {tri / max(We, 1):>9,.1f} {logu.mean():>13.4f}"
              f" {logu.std():>7.3f} {logu.max():>12.2f}")

    print("\n  positivity check (P): number of frequencies with u(xi) < 0")
    for name, s, We, ann, tri, mu, sd, mx, neg in rows:
        print(f"    {name:>22} |S| = {s:>3}:  negative frequencies = {neg:>8,}"
              f" of {p:,}   -> {'u >= 0 POINTWISE (no cancellation)' if neg == 0 else 'cancellation available'}"
              f"   W/triangle = {We / tri:.6f}")

    print("\n  (M1) Mahler flatness: mean log2|u| should sit at 0 (not at |S|),"
          " with sd ~ sqrt(|S|):")
    for name, s, We, ann, tri, mu, sd, mx, neg in rows:
        print(f"    {name:>22} |S| = {s:>3}:  mean {mu:>8.4f}"
              f"  sd {sd:>6.3f}  sqrt(|S|) = {math.sqrt(s):.2f}"
              f"  max {mx:>7.2f}  (2^|S| would be {s})")

    print("\n  (C) the triangle certificate  sum|u|/p  as a proof that W = 0:")
    hit = 0
    trials = 0
    for s in (20, 24, 28):
        for _ in range(6):
            es = rng.sample(range(N // 2), s)
            xs = [dom[e + (N // 2 if rng.random() < 0.5 else 0)] for e in es]
            Wf, tri, logu, prod = profile(xs, p)
            We = exact_W(xs, p)
            trials += 1
            if tri < 1:
                hit += 1
            print(f"    generic |S| = {s:>3}:  W = {We:>7,}"
                  f"  annealed = {2.0 ** s / p:>10.2f}  triangle = {tri:>12,.1f}"
                  f"  {'CERTIFIES W = 0' if tri < 1 else ''}")
    print(f"    triangle bound below 1 (hence a proof of W = 0) in"
          f" {hit}/{trials} generic trials at these sizes")


if __name__ == "__main__":
    main()
