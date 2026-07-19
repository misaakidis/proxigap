#!/usr/bin/env python3
"""Settle the m<->delta, w<->rho dictionary, and locate the diagonal/gas
   crossover in (delta, rho) coordinates.

SOURCE OF TRUTH: notes/core_object.md states the list face as

    E_w : {M subset mu_n : |M| = m} -> F_p^w,  M |-> (e_1(M),...,e_w(M)),
    with   w = m - k                                    <-- NOT n - k
    delta*(eps*) = sup{ 1 - m/n : Lambda_max(m) <= eps* q }.

Hence, with rho = k/n the rate:

    m     = (1 - delta) n            (agreement size)
    kappa = m                        (the tuple size in R_kappa plays m's role)
    w     = m - k = (1 - delta - rho) n
    w/n   = capacity - delta,        capacity = 1 - rho.

** THE CORRECTION.  My scorecard sec 5 speculated w = n - k, giving
   "kappa <= w  <=>  delta >= rho" and a claim that (V)'s content sits at high
   rate.  That is REFUTED.  With the true w = m - k:
       kappa <= w  <=>  m <= m - k  <=>  k <= 0,
   impossible for any code of positive dimension.  So NEWTON TRIVIALITY NEVER
   BITES in the prize regime -- kappa > w always -- and the high-rate claim is
   withdrawn entirely. **

Sanity check on the seed: w=2, kappa=3 gives code dimension k = kappa - w = 1.
The seed is a dimension-1 code -- the minimal nontrivial case, consistent with
its role as a seed rather than a deployed parameter.

WHAT THIS SCRIPT SETTLES
The diagonal/gas crossover (note secs 10.2, 12.3) sits at N/D = 1 where
    N/D = n^kappa / (kappa! p^w).
Translating with the dictionary and Stirling (log kappa! ~ kappa log kappa - kappa):
    gas  <=>  kappa (log n - log kappa + 1) > w log p
          <=>  (1-delta)(1 - log(1-delta)) > (capacity - delta) log p
          <=>  capacity - delta  <  (1-delta)(1 - log(1-delta)) / log p
                                 =  O(1 / log p).

** So the GAS regime is exactly the last Theta(1/log q) sliver below capacity --
   which is precisely 680 Thm 4.17 [KKH26]'s band, where eps_ca >= n^c/|F| and
   the challenge is KNOWN TO FAIL.  The DIAGONAL regime (capacity - delta >>
   1/log p) is where it should hold. **

If that alignment is real it is a consistency check on the whole program: the
crossover found empirically from the (V)/moment side reproduces, independently,
the KKH capacity - Theta(1/log n) boundary from the coding side.

PREDICTIONS (registered before running):
D1: kappa > w at every (delta, rho) with rho > 0 -- Newton triviality never
    bites.  FALSIFIED IF any admissible parameter gives kappa <= w.
D2: the exact crossover locus (solving N/D = 1 numerically, no Stirling) has
    capacity - delta_cross = c(delta,rho)/log p with c bounded, i.e.
    (capacity - delta_cross) * log p is O(1) and roughly flat in p.
    FALSIFIED IF it drifts systematically with p.
D3: at deployed FRI parameters (n = 2^20, p = KoalaBear 2^31 - 2^24 + 1,
    rho in {1/2, 1/4, 1/8}) the ENTIRE prize window (Johnson, capacity) is
    diagonal-dominated except a sliver of width O(1/log p) at the top.
    Report the sliver width in absolute terms.
"""

import math


def johnson(rho):
    return 1.0 - math.sqrt(rho)


def log_N_over_D(delta, rho, n, logp):
    """log(N/D) with N = n^kappa/p^w, D = kappa! n^kappa / n^kappa ... careful:
    N/D = n^{2 kappa}/p^w  /  (kappa! n^kappa) = n^kappa/(kappa! p^w)."""
    kappa = (1.0 - delta) * n
    w = (1.0 - delta - rho) * n
    if kappa < 1 or w < 0:
        return float("nan")
    return kappa * math.log(n) - math.lgamma(kappa + 1.0) - w * logp


def crossover_delta(rho, n, logp):
    """largest delta with N/D >= 1 (gas), by bisection on delta in (J, capacity)."""
    cap = 1.0 - rho
    lo, hi = 0.0, cap - 1e-12
    # gas increases with delta (w shrinks); find where log(N/D) = 0
    if log_N_over_D(hi, rho, n, logp) < 0:
        return None
    if log_N_over_D(lo, rho, n, logp) > 0:
        return lo
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if log_N_over_D(mid, rho, n, logp) < 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main():
    print("=" * 100)
    print("D1 -- does Newton triviality (kappa <= w) ever bite?   w = m - k")
    print("=" * 100)
    print(f"{'rho':>7} {'delta':>7} {'kappa/n':>9} {'w/n':>9} {'kappa<=w?':>10}")
    bad = 0
    for rho in (0.125, 0.25, 0.5):
        for delta in (0.1, 0.3, 0.5, 0.7):
            if delta >= 1 - rho:
                continue
            k_n, w_n = 1 - delta, 1 - delta - rho
            hit = k_n <= w_n
            bad += hit
            print(f"{rho:>7.3f} {delta:>7.3f} {k_n:>9.4f} {w_n:>9.4f} "
                  f"{str(hit):>10}")
    print(f"\nD1: {'REFUTED' if bad else 'CONFIRMED'} -- kappa <= w requires "
          f"k <= 0; never bites for a positive-dimension code.")
    print("    => my scorecard sec 5 'high rate delta < rho' speculation is WITHDRAWN")
    print("       (it assumed w = n - k; the truth is w = m - k).")

    print()
    print("=" * 100)
    print("D2 -- crossover locus: is (capacity - delta_cross) * log p bounded?")
    print("=" * 100)
    print(f"{'n':>9} {'log2 p':>7} {'rho':>6} {'Johnson':>9} {'capacity':>9} "
          f"{'delta_x':>9} {'cap-d_x':>9} {'(cap-d_x)*ln p':>15} {'inside?':>8}")
    for n_log2 in (10, 16, 20):
        n = 2 ** n_log2
        for p_log2 in (31, 64, 128):
            logp = p_log2 * math.log(2)
            for rho in (0.5, 0.25, 0.125):
                cap = 1 - rho
                J = johnson(rho)
                dx = crossover_delta(rho, n, logp)
                if dx is None:
                    print(f"{n:>9} {p_log2:>7} {rho:>6.3f} {J:>9.4f} {cap:>9.4f} "
                          f"{'none':>9} {'-':>9} {'-':>15} {'no gas':>8}")
                    continue
                gap = cap - dx
                inside = "YES" if dx > J else "no"
                print(f"{n:>9} {p_log2:>7} {rho:>6.3f} {J:>9.4f} {cap:>9.4f} "
                      f"{dx:>9.4f} {gap:>9.5f} {gap*logp:>15.4f} {inside:>8}")

    print()
    print("=" * 100)
    print("D3 -- deployed FRI parameters (KoalaBear p = 2^31 - 2^24 + 1)")
    print("=" * 100)
    p = 2 ** 31 - 2 ** 24 + 1
    logp = math.log(p)
    n = 2 ** 20
    print(f"p = {p} (~2^{math.log2(p):.2f}), n = 2^20, ln p = {logp:.4f}")
    print(f"{'rho':>7} {'Johnson':>9} {'capacity':>9} {'delta_x':>9} "
          f"{'sliver width':>13} {'sliver/(cap-J)':>16}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        cap, J = 1 - rho, johnson(rho)
        dx = crossover_delta(rho, n, logp)
        if dx is None:
            print(f"{rho:>7.4f} {J:>9.4f} {cap:>9.4f} {'none':>9} "
                  f"{'0 (all diag)':>13} {'0':>16}")
            continue
        sliver = cap - dx
        print(f"{rho:>7.4f} {J:>9.4f} {cap:>9.4f} {dx:>9.4f} "
              f"{sliver:>13.6f} {sliver/(cap-J):>16.5f}")
    print()
    print("Reading: 'sliver width' = capacity - delta_cross, the part of the")
    print("prize window that is GAS (annealed-dominated).  Everything below it")
    print("is diagonal-dominated.  Compare with 680 Thm 4.17 [KKH26]: eps_ca")
    print("blows up at delta_min - Theta(1/log n) -- the same sliver.")


if __name__ == "__main__":
    main()
