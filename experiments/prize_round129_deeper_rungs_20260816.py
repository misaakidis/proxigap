#!/usr/bin/env python3
"""ROUND 129 -- the premise behind the deeper rungs, measured.

At rung t = d+1 the attack family must have its first q = t-2 = d-1 power sums
pinned to common values.  A union of mu_d-cosets has p_1 = ... = p_{d-1} = 0
identically, giving the crystal C(n/d, r/d).  The claim the whole "back off two
rungs" argument rests on is that this crystal is (essentially) the MAXIMUM:

    max over lambda in F_p^{d-1} of
        #{ S subset mu_n : |S| = r, p_j(S) = lambda_j for j = 1..d-1 }
    ~  C(n/d, r/d)  +  background,

with background = C(n,r)/p^{d-1}.

Computed exactly by DP over F_p^{d-1}, tracking (size, p_1, ..., p_{d-1}).
"""
import sys
from math import comb
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup


def maxclass_multi(dom, r, p, d):
    """max over lambda in F_p^{d-1} of #{S : |S|=r, p_j(S)=lambda_j, j=1..d-1}."""
    nn = len(dom)
    axes = d - 1
    shape = (r + 1,) + (p,) * axes
    dp = np.zeros(shape, dtype=np.int64)
    dp[(0,) + (0,) * axes] = 1
    for v in dom:
        pw = [pow(int(v), j, p) for j in range(1, d)]
        for kk in range(min(r, nn) - 1, -1, -1):
            src = dp[kk]
            if not src.any():
                continue
            dp[kk + 1] += np.roll(src, shift=tuple(pw), axis=tuple(range(axes)))
    return int(dp[r].max()), int(dp[r][(0,) * axes])


def main():
    print("=" * 96)
    print("129. IS THE CRYSTAL THE MAX AT THE DEEPER RUNGS?")
    print("=" * 96)
    n = 16
    rho_n = 8                                   # k = rho*n
    print(f"  n={n}, k={rho_n}.   rung t = d+1, r = k - 1 + t = {rho_n-1}+t,"
          f"  crystal = C(n/d, r/d)")
    print()
    print(f"{'d':>3} {'t':>3} {'r':>3} {'p':>6} {'crystal C(n/d,r/d)':>19}"
          f" {'background':>11} {'N(0)':>8} {'max_lambda N':>13} {'argmax=0?':>10}")
    for d in (2, 4):
        t = d + 1
        r = rho_n - 1 + t
        if r % d:
            print(f"{d:3d} {t:3d} {r:3d}      -   r not divisible by d: no crystal")
            continue
        cry = comb(n // d, r // d)
        ps = [q for q in range(n + 1, 400, n) if is_prime(q)]
        for p in ps[:3] if d == 4 else ps[:5]:
            if d == 4 and p ** 3 > 3 * 10 ** 6:
                continue
            alpha, _ = setup(n, p)
            mu = [pow(alpha, i, p) for i in range(n)]
            mx, at0 = maxclass_multi(mu, r, p, d)
            print(f"{d:3d} {t:3d} {r:3d} {p:6d} {cry:19d}"
                  f" {comb(n,r)/p**(d-1):11.4f} {at0:8d} {mx:13d}"
                  f" {str(mx == at0):>10}")
        print()
    print("  If max_lambda N = N(0) = crystal + background at every prime, the premise")
    print("  of the 'back off two rungs' argument holds and generalising Theorems A/B")
    print("  from d=2 to d=4,8 is worth doing.")


if __name__ == "__main__":
    main()
