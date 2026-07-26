#!/usr/bin/env python3
"""Is Vyugin-Makarychev's HOMOGENEITY hypothesis soft for our conic family?

VM Theorem 3 needs P homogeneous of degree n, and h right-hand sides l_1..l_h in
DIFFERENT cosets of G.  Homogeneity is used in exactly one place: the rescaling
    P(x,y) = gamma*mu^n   <==>   P(x/mu, y/mu) = gamma ,
whose sole purpose is to turn h right-hand sides into ONE right-hand side over h
DISJOINT translates mu_i^{-1} G.

Our family, after eliminating x3 = s - x1 - x2 from (sum x = s, sum x^2 = q):

    P_{s,q}(x1,x2) = x1^2 + x1 x2 + x2^2 - s(x1+x2) + (s^2-q)/2       (Eisenstein Q)

which is NOT homogeneous.  This script tests the two halves separately:

  (A) the SUBSTITUTE:  P_{s,q}(lam*x) = lam^2 * P_{s/lam, q/lam^2}(x)
      i.e. the family is WEIGHTED-homogeneous with weights (1,2) on (s,q).
  (B) the consequence: an exact |G|-fold symmetry of the fibre-count function,
      R(s,q) = R(s/lam, q/lam^2) for lam in G, so the (s,q)-plane foliates into
      orbits = (cosets of G) x (equal-count copies).
  (C) the COST: the number of fibres bundleable at once is the number of cosets,
      h <= (p-1)/|G|, and we measure it against the fibre counts we actually need.
  (D) where VM's saving would first bite: m_k <= |G|^{8/3}/2^{4k} is informative
      only once it drops below the cap |G|; measure the fibre levels reached.

Usage: python3 experiments/homogeneity_softness.py [n ...]
"""
import sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime, mu


def Psq(x1, x2, s, q, p):
    inv2 = (p + 1) // 2
    return (x1 * x1 + x1 * x2 + x2 * x2 - s * (x1 + x2) + (s * s - q) * inv2) % p


def check_weighted_homogeneity(p, trials=2000, rng=None):
    """(A) P_{s,q}(lam x) == lam^2 P_{s/lam, q/lam^2}(x) for all lam in F_p^*."""
    rng = rng or np.random.default_rng(0)
    bad = 0
    for _ in range(trials):
        x1, x2, s, q = (int(v) for v in rng.integers(0, p, 4))
        lam = int(rng.integers(1, p))
        li = pow(lam, p - 2, p)
        lhs = Psq(lam * x1 % p, lam * x2 % p, s, q, p)
        rhs = lam * lam % p * Psq(x1, x2, s * li % p, q * li % p * li % p, p) % p
        bad += (lhs != rhs)
    return bad


def fibre_counts(n, p, U=None):
    """dict-free fibre census: sorted keys (s,q) -> multiplicity, over ORDERED triples."""
    if U is None:
        U = mu(n, p)
    V = (U * U) % p
    s2 = (U[:, None] + U[None, :]) % p
    q2 = (V[:, None] + V[None, :]) % p
    parts = []
    for i in range(n):
        parts.append((((s2 + U[i]) % p) * p + ((q2 + V[i]) % p)).ravel())
    allk = np.concatenate(parts)
    allk.sort(kind='stable')
    keys, cnt = np.unique(allk, return_counts=True)
    return keys, cnt


def check_orbit_symmetry(n, p, keys, cnt, samples=400, rng=None):
    """(B) R(s,q) == R(s/lam, q/lam^2) for lam in G = mu_n."""
    rng = rng or np.random.default_rng(1)
    U = mu(n, p)
    lookup = dict(zip(keys.tolist(), cnt.tolist()))
    bad = 0
    checked = 0
    idx = rng.integers(0, len(keys), size=samples)
    for j in idx:
        k = int(keys[j])
        s, q = k // p, k % p
        lam = int(U[int(rng.integers(0, n))])
        li = pow(lam, p - 2, p)
        k2 = (s * li % p) * p + (q * li % p * li % p)
        if lookup.get(k2, 0) != int(cnt[j]):
            bad += 1
        checked += 1
    return bad, checked


def main(ns):
    for n in ns:
        # window prime: p ~ n^2, p = 1 mod n
        p = next(q for q in range(n * n + 1, 4 * n * n, n) if isprime(q))
        print(f"\n=== n={n}  p={p}  (p/n^2={p/n**2:.3f})  index [F_p^*:G]={(p-1)//n} ===")

        bad = check_weighted_homogeneity(p)
        print(f"(A) weighted homogeneity P_(s,q)(lam x) = lam^2 P_(s/lam,q/lam^2)(x): "
              f"{'HOLDS' if bad == 0 else f'FAILS ({bad})'} on 2000 random (x,s,q,lam)")

        keys, cnt = fibre_counts(n, p)
        nz = len(keys)
        b, c = check_orbit_symmetry(n, p, keys, cnt)
        print(f"(B) |G|-fold count symmetry on {c} random fibres: "
              f"{'HOLDS' if b == 0 else f'FAILS ({b}/{c})'}")
        print(f"    nonempty fibres = {nz}  (~n^3/6 = {n**3/6:.0f}), "
              f"nonempty/|G| = {nz/n:.1f}")

        # (C) the coset cap vs what we need
        idxG = (p - 1) // n
        h_typ = nz // n           # distinct-coset classes available in total
        print(f"(C) bundle cap h <= index = {idxG} = {idxG/n:.2f}*n ; "
              f"VM range cap (published |G|^4/3) = {n**(4/3):.0f}, "
              f"(reparam |G|^8/3) = {n**(8/3):.0f}")
        print(f"    fibres needing coverage: {nz} = {nz/idxG:.1f} x the cap "
              f"-> {nz//idxG} separate bundles minimum")

        # (D) dyadic levels, and where VM would first bite
        mx = int(cnt.max())
        print(f"(D) max fibre count R = {mx}; levels:")
        for k in range(0, mx.bit_length()):
            hk = int((cnt >= (1 << k)).sum())
            vm = n ** (8 / 3) / (1 << (4 * k))
            bites = vm < idxG
            print(f"     R>=2^{k}={1<<k:6d}: h_k={hk:9d}  "
                  f"VM cap |G|^(8/3)/2^(4k)={vm:12.1f}  "
                  f"{'BITES' if bites else 'inert (above the coset cap)'}")
        thr = (n ** (8 / 3) / idxG) ** 0.25
        print(f"    => VM's per-orbit bound is informative only for R >~ {thr:.2f}"
              f"  (observed max R = {mx})")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [64, 128])
