#!/usr/bin/env python3
r"""ROUND 14: the independence ceiling and the moment-method no-go.

M1 (independence ceiling, measured): for r random pairs (gamma_i, T_i)
    with distinct slopes, the constraint system on the line (A,B) has
    rank exactly min(r*s, 2L) -- i.e. catches are exactly r-wise
    independent up to r_max = 2L/s and never beyond.  Measured by
    computing the rank of the stacked twisted system as r grows.

M2 (no-go criterion): the r-th-moment/union bound over lines certifies
    max B <= beta iff   r_max * log_q(beta/(e*q*mu))  >  2L,
    i.e. iff   s * log q  <=  log(beta/(e*q*mu)).
    Evaluated at the prize (all four rates) and at the measured cells.
"""
import math
import sys
import time

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from prize_round6_20260814 import Q, mk_domain
from prize_round8_20260814 import rref_rank
from prize_round9_20260814 import twisted_rows

T0 = time.time()


def ceiling_probe(n, k, s, trials=3, seed=14):
    L = n - k
    t = n - k - s
    dom = mk_domain(Q, n)
    rng = np.random.default_rng(seed)
    rmax = 2 * L // s
    print(f"  n={n} k={k} s={s} t={t}: L={L}, 2L={2*L}, predicted"
          f" r_max = floor(2L/s) = {rmax}")
    for tr in range(trials):
        rows, prev = [], 0
        marks = []
        gam = list(rng.choice(np.arange(1, Q), size=min(Q - 1, 3 * rmax + 6),
                              replace=False))
        for i, g in enumerate(gam, 1):
            T = sorted(rng.choice(n, size=t, replace=False).tolist())
            rows += twisted_rows(T, int(g), dom, L, s)
            rk = rref_rank(rows)
            full = (rk == i * s)
            if prev and not full and marks == []:
                marks.append(i)
            prev = rk
            if rk >= 2 * L or i > rmax + 4:
                marks.append(('sat', i, rk))
                break
        print(f"    trial {tr}: first rank deficiency at r = "
              f"{marks[0] if marks else 'none'}; final {marks[-1]}")


def nogo(tag, n, k, s, q_bits, beta_bits, mu_log2=None):
    L = n - k
    t = n - k - s
    if mu_log2 is None:
        logC = sum(math.log2((n - i) / (i + 1)) for i in range(min(t, n - t)))
        mu_log2 = logC - s * q_bits
    qmu = mu_log2 + q_bits
    excess = beta_bits - qmu - math.log2(math.e)
    rmax = 2 * L / s
    need = 2 * L * q_bits / max(excess, 1e-9)
    print(f"  {tag:<22s} q=2^{q_bits:<5.1f} s={s:<6d} log2(q*mu)="
          f"{qmu:+9.1f}  excess={excess:8.1f}b")
    print(f"      r_max = 2L/s = {rmax:12.1f}   r_needed ="
          f" {need:14.3g}   ratio = {need/rmax:9.3g}"
          f"   {'WORKS' if need <= rmax else 'FAILS'}")
    print(f"      criterion  s*log q = {s*q_bits:.4g} b   vs   excess"
          f" = {excess:.4g} b")


def main():
    print("M1  independence ceiling (rank of the twisted constraint system)")
    ceiling_probe(16, 8, 2)
    ceiling_probe(32, 2, 6, trials=2)

    print("\nM2  moment-method no-go, at the prize (banked s*, mu):")
    n = 1 << 20
    for rho_inv, sstar, mulog in ((2, 4113, -285.6), (4, 3358, -322.2),
                                  (8, 2261, -270.9), (16, 1409, -139.1)):
        k = n // rho_inv
        nogo(f"prize rate 1/{rho_inv}", n, k, sstar, 255.0, 127.0, mulog)

    print("\n    and at measured small cells (beta = the measured max):")
    for (nn, kk, ss, beta, mu) in ((16, 8, 3, 8, 4.79e-3),
                                   (16, 4, 3, 15, 1.25e-2),
                                   (16, 8, 2, 71, 8.51e-1)):
        nogo(f"n={nn},k={kk},s={ss}", nn, kk, ss, math.log2(Q),
             math.log2(beta), math.log2(mu))

    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
