#!/usr/bin/env python3
"""
The s >= d_0 gas: Lambda_max (enumerated) vs Lambda_0 (exact char-0 binomial).

Lambda_max(m) = max fibre of  M |-> (e_1..e_w)  over m-subsets of mu_n  (mod-p list).
Lambda_0(z)   = # char-0 (mu_{d_0}-coset-exchange) subsets in fibre z ; Lambda_0^max its max.
GAS(z)        = |fibre_z| - Lambda_0(z)   (mod-p accidents transverse to the coset-exchange space).

Job (2) FIRST: at constant gap, is Lambda_max ~ Lambda_0 (gas negligible) or Lambda_max >> Lambda_0
(gas dominates)?  Settle at n=16 (exhaustive) and n=32 (as deep as feasible) before anything else.

Uses the validated top-symmetric-function census from interior_band.py.
"""
import sys, math, time
from math import comb
from collections import Counter
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from interior_band import subgroup, half_tables, fibre_census   # noqa: E402


def d0(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def lam0_max(n, m, w):
    """exact max over mu_{d_0}-coset packings of C(A+B,A)."""
    if w <= 0:
        return 1
    d = d0(w)
    if n % d:
        return None
    ncos = n // d
    best = 1
    for A in range(ncos + 1):
        rem = m - A*d
        if rem < 0:
            break
        split = 0 if rem == 0 else 1
        B = ncos - A - split
        if B < 0:
            continue
        if B*d + (d - rem if split else 0) == n - m:
            best = max(best, comb(A + B, A))
    return best


def full_fibre_hist(n, p, m, w, chunk_rows=2048):
    """Return (max_fibre, Counter of fibre sizes, top fibre key)."""
    r = fibre_census(n, p, m, w, chunk_rows=chunk_rows)
    return r['max_fibre'], r['hist'], r['topkey']


def coset_exchange_members(n, m, w):
    """Exact char-0 fibre structure: group m-subsets that are UNIONS of full mu_{d_0}-cosets plus a
    fixed remainder, i.e. count the coset-exchange orbits and their sizes.  Returns the max char-0
    fibre = lam0_max (already exact) -- provided here as the analytic value to subtract."""
    return lam0_max(n, m, w)


def main_compare():
    print("="*104)
    print("(JOB 2) DECISIVE: Lambda_max (enumerated mod-p list) vs Lambda_0 (exact char-0 binomial)")
    print("  at CONSTANT gap gamma = 1 - delta - rho = w/n.  Gas matters iff Lambda_max >> Lambda_0.")
    print("="*104)
    configs = [
        # (n, p, rho, list of m) -- constant-gap sweep, s=m>=d_0
        (16, 17, 0.5, [10, 11, 12, 13, 14]),
        (32, 97, 0.25, [10, 11, 12, 13, 14, 15]),
        (32, 97, 0.5, [18, 19, 20, 21, 22]),
    ]
    for (n, p, rho, ms) in configs:
        k = int(round(rho*n))
        print(f"\n[n={n} p={p} rho={rho} k={k}]  (s=m, gap gamma=(m-k)/n)")
        print(f"  {'m':>3} {'w':>2} {'d0':>3} {'gamma':>6} {'|space|':>11} {'Lam_max':>8} "
              f"{'Lam_0':>7} {'Lam_max/Lam_0':>13} {'Lam_max/max(1,A)':>16} {'A=annealed':>11}")
        for m in ms:
            w = m - k
            if w <= 0 or p**w >= 2**62:
                continue
            t0 = time.time()
            lmax, hist, _ = full_fibre_hist(n, p, m, w)
            l0 = lam0_max(n, m, w)
            A = comb(n, m)/p**w
            g = (m-k)/n
            print(f"  {m:>3} {w:>2} {d0(w):>3} {g:>6.3f} {comb(n,m):>11} {lmax:>8} "
                  f"{str(l0):>7} {(lmax/l0 if l0 else float('nan')):>13.2f} "
                  f"{lmax/max(1.0,A):>16.2f} {A:>11.3g}   ({time.time()-t0:.0f}s)")
            sys.stdout.flush()


if __name__ == "__main__":
    main_compare()
