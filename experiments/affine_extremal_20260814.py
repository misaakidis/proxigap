#!/usr/bin/env python3
r"""SHARPNESS OF THE AFFINE-SELECTOR BOUND: build the extremal line predicted
by the mechanism and check it saturates B <= t + 1.

Theorem I says that for a pair localized on a support T* (after a codeword
gauge shift) the bad slopes are EXACTLY the coordinatewise ratios
-u(x)/v(x), one candidate per coordinate of T*.  Read forwards instead of
backwards, that is a CONSTRUCTION: put v = 1 and u = -gamma_x on T*, zero
off T*, with the gamma_x distinct.  The mechanism then predicts

  REGISTERED PREDICTION:  B = |T*| exactly, for every |T*| = t <= n - k - t
  (so that the MDS step in Theorem I applies), with each witness set being
  T* minus one point.

If it holds, the upper bound B <= t+1 of Theorem III is tight to within 1,
so eps_mca = Theta(delta n / q) in the whole range delta <= (1-rho)/3 --
upper and lower bound from the same mechanism.  If the measured B is
smaller, the construction is wrong and the bound is not known to be tight.
"""
import sys
import time

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
from bc_band_census_20260814 import domain

T0 = time.time()


def build(dom, q, n, t, rng, distinct=True, pool=None):
    # localized pair: v = 1 and u = -gamma_x on T*, both zero off T*
    T = rng.choice(n, size=t, replace=False)
    src = np.arange(1, q) if pool is None else np.arange(1, pool + 1)
    gam = rng.choice(src, size=t, replace=not distinct)
    u = np.zeros(n, dtype=np.int64)
    v = np.zeros(n, dtype=np.int64)
    u[T] = (-gam) % q
    v[T] = 1
    return u, v, sorted(set(int(g) for g in gam))


def main():
    q, n, k = A.Q, A.N, A.K
    dom = domain(q, n)
    A.CW = A.codewords(dom, q)
    rng = np.random.default_rng(2026)
    print(f"q={q} n={n} k={k};  MDS step needs 2t <= n-k = {n - k}"
          f"  <=>  t <= {(n - k) // 2}")
    print(f"  collapse (Thm II/III) needs 3t <= n-k  <=>  t <= "
          f"{(n - k) // 3}\n")
    print("   t   a=n-t   predicted B   measured B   distinct ratios"
          "   in Thm III range")
    ok = True
    for t in (2, 3, 4, 5, 6, 8, 10, 12, 15):
        a = n - t
        hits = []
        for _ in range(6):
            u, v, gam = build(dom, q, n, t, rng)
            bad = A.bad_witnesses(u, v, a)
            hits.append((len(bad), len(gam), sorted(bad) == gam))
        B = [h[0] for h in hits]
        allmatch = all(h[2] for h in hits)
        inrange = 3 * t <= n - k
        if inrange and max(B) > t + 1:
            ok = False
        print(f"  {t:3d}   {a:5d}   {t:11d}   {min(B):3d}-{max(B):<3d}"
              f"      {allmatch!s:11s}   {inrange!s:6s}"
              f"   {'BOUND VIOLATED' if inrange and max(B) > t + 1 else ''}")

    # the same construction with REPEATED ratios: fewer distinct slopes
    # ratios drawn from a pool far smaller than t, so collisions are forced:
    # the bad set must shrink to the number of DISTINCT ratios, confirming
    # that it is the ratio set and not the support that is being counted.
    print("\n  control: forced repeated ratios (bad set must shrink to"
          " the distinct ratios)")
    for t in (8, 10):
        u, v, gam = build(dom, q, n, t, rng, distinct=False, pool=3)
        bad = A.bad_witnesses(u, v, n - t)
        print(f"    t={t:2d}  distinct ratios={len(gam):3d}"
              f"  measured B={len(bad):3d}   match={sorted(bad) == gam}")

    # THE SHARP EXTREMIZER.  Lemma 5 only forces the support down to
    # |T*| <= t when a clique has size >= t+2; at size t+1 it allows one
    # more coordinate.  So the true extremizer should be localized on t+1
    # coordinates, and then Theorem I gives exactly t+1 bad slopes -- which
    # is the proved ceiling.  The falsification climb reached exactly t+1
    # at every t, so this construction should reproduce it in closed form.
    print("\n  the sharp extremizer: support t+1 (meets the proved ceiling)")
    print("    t   |T*|   ceiling t+1   measured B   equals ratio set")
    sharp = True
    for t in (2, 3, 4, 5, 6, 8, 10):
        Bs, eq = [], []
        for _ in range(5):
            T = rng.choice(n, size=t + 1, replace=False)
            gam = rng.choice(np.arange(1, q), size=t + 1, replace=False)
            f1 = np.zeros(n, dtype=np.int64)
            f2 = np.zeros(n, dtype=np.int64)
            f1[T] = (-gam) % q
            f2[T] = 1
            bad = A.bad_witnesses(f1, f2, n - t)
            Bs.append(len(bad))
            eq.append(sorted(bad) == sorted(int(g) for g in gam))
        if not (min(Bs) == max(Bs) == t + 1 and all(eq)):
            sharp = False
        print(f"   {t:3d}   {t + 1:4d}   {t + 1:11d}   {min(Bs)}-{max(Bs):<9}"
              f"  {all(eq)}")
    print(f"    ceiling attained in closed form at every t: {sharp}")

    print(f"\n  Theorem III upper bound respected everywhere in range: {ok}")
    print(f"  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
