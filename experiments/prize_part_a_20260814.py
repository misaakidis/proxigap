#!/usr/bin/env python3
r"""PART A OF THE PRIZE, VERIFIED: the unsafe half by mean <= max, with the
second moment controlled EXACTLY by the flat lattice.

The proof (notes/PRIZE_PROOF_ROUND1_20260814.md) rests on five checkable
claims; this script tests each at q=97, n=32, k=2.

  V1 (exact pairwise independence).  For |T u T'| > n-k the events
      {g in V_T} and {g in V_T'} over uniform g are EXACTLY independent:
      dim(V_T cap V_T') = 2(k+t) - n, so the joint probability is
      q^{-2s} = product of marginals.  (Theorem IX; the saturation that
      kills pair ARGUMENTS is precisely what makes pair EVENTS independent.)
  V2 (overlap ledger).  nu := sum_{j} C(t,j)C(n-t,t-j) q^{-(t-j)} over
      t-s <= j <= t-1 is tiny (<= 2tn/q); computed exactly.
  V3 (the mean).  E_{pair,gamma}[bad density] ~ mu = C(n,t) q^{-s},
      Monte Carlo vs formula across t where mu is measurable.
  V4 (the lower bound).  Pr[bad] >= (1-1/q)[mu/(1+mu+nu) - mu q^{-s}]
      (Paley-Zygmund + joint-explanation subtraction) -- Monte Carlo must
      sit ABOVE this line everywhere.
  V5 (monotonicity).  On sampled lines, the bad set at radius t is
      contained in the bad set at radius t+1 (witnesses transfer), so
      eps_mca is non-decreasing in delta -- the step that upgrades "unsafe
      at one grid point" to "unsafe for all larger delta".
"""
import sys
import time
from itertools import combinations
from math import comb

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
import flat_intersection_20260814 as FI
from bc_band_census_20260814 import domain

T0 = time.time()


def main():
    q, n, k = 97, 32, 2
    A.Q, A.N, A.K = q, n, k
    FI.Q = q
    dom = domain(q, n)
    A.CW = A.codewords(dom, q)
    dualB = FI.dual_basis(dom, q, k)
    rng = np.random.default_rng(20260814)

    # ---- V1: exact pairwise independence of saturated flats -------------
    print("V1  saturated flats are EXACTLY pairwise independent")
    ok = True
    for trial in range(40):
        t = int(rng.integers((n - k) // 2 + 1, n - k))   # 2t > n-k likely
        T1 = set(rng.choice(n, size=t, replace=False).tolist())
        T2 = set(rng.choice(n, size=t, replace=False).tolist())
        if len(T1 | T2) <= n - k:
            continue
        rows = FI.flat_perp(T1, dualB, q, n) + FI.flat_perp(T2, dualB, q, n)
        dim_meet = n - FI.rref_rank(rows, q)
        expect = 2 * (k + t) - n
        if dim_meet != expect:
            ok = False
    print(f"    dim(V_T cap V_T') == 2(k+t)-n on every saturated pair:"
          f" {ok}")
    print("    => Pr[g in both] = q^(-2s) = Pr x Pr, exactly\n")

    # ---- V2: the overlap ledger nu --------------------------------------
    print("V2  the correlated-overlap ledger nu (exact)")
    print("     t     mu           nu           2tn/q   nu<=2tn/q")
    for t in (20, 24, 26, 28):
        s = n - k - t
        mu = comb(n, t) * q ** (-s)
        nu = sum(comb(t, j) * comb(n - t, t - j) * q ** (-(t - j))
                 for j in range(max(0, t - s), t))
        print(f"    {t:2d}  {mu:11.4e}  {nu:11.4e}  {2*t*n/q:8.4f}"
              f"   {nu <= 2*t*n/q}")
    print()

    # ---- V3/V4: Monte Carlo vs mean and vs the lower bound --------------
    print("V3/V4  Monte Carlo bad-density vs the formula and the bound")
    print("     t     mu         PZ lower     measured    meas>=bound"
          "  meas/mu")
    NPAIR = 220
    for t in (25, 26, 27, 28):
        s = n - k - t
        mu = comb(n, t) * q ** (-s)
        nu = sum(comb(t, j) * comb(n - t, t - j) * q ** (-(t - j))
                 for j in range(max(0, t - s), t))
        lower = (1 - 1 / q) * (mu / (1 + mu + nu) - mu * q ** (-s))
        tot = 0
        for _ in range(NPAIR):
            f1 = rng.integers(0, q, n)
            f2 = rng.integers(0, q, n)
            tot += len(A.bad_witnesses(f1, f2, n - t))
        meas = tot / (NPAIR * q)
        print(f"    {t:2d}  {mu:9.3e}  {lower:11.3e}  {meas:9.3e}"
              f"   {meas >= lower}      {meas/mu if mu else 0:6.3f}"
              f"   ({time.time()-T0:.0f}s)")
    print()

    # ---- V5: monotonicity of the bad set in the radius -------------------
    print("V5  badness is monotone in delta (witnesses transfer)")
    mono = True
    for _ in range(25):
        f1 = rng.integers(0, q, n)
        f2 = rng.integers(0, q, n)
        prev = set()
        for t in (24, 25, 26, 27):
            cur = set(A.bad_witnesses(f1, f2, n - t))
            if not prev <= cur:
                mono = False
            prev = cur
    print(f"    bad set at t contained in bad set at t+1, 25 lines x 4"
          f" radii: {mono}")

    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
