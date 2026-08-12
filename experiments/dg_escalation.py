#!/usr/bin/env python3
"""(DG) escalation: does lambda_1(M)/p^{(m-1)/m} clear 1.1473 as m grows?

(DG) from notes/ORCH_the_diophantine_generic.md:
  Theta* < 1+eps  <=>  every nonzero x in M = p L_p* = prod_{b != -1} p_b has
  ||x|| / p^{(m-1)/m}  >  sqrt(ln(1/eps)/pi) = 1.1473   (eps = 0.016)
  <=>  energy E(x) = log||x||^2 - (2/m) log|N(x)|  >  2 ln(1.1473) = 0.2748.

Measured last round: m=4 FAILS 3/3 (1.026-1.101), m=8 CLEARS 3/3 (1.152-1.213).
This round: m = 16, 32, exhaustively, and the scaling argument.

THE PREDICTION TO TEST. ratio = e^{E_min/2}, so (DG) is a statement about the
minimum energy on M. Two reference points:
  * Gaussian/Minkowski heuristic for a RANDOM lattice of covolume p^{m-1}:
    lambda_1 ~ sqrt(m/(2 pi e)) * p^{(m-1)/m}, i.e. ratio ~ sqrt(m/(2 pi e)),
    which crosses 1.1473 at m = 22.5 and reaches 2.738 at m = 128.
  * For a GENERIC vector the conjugate intensities behave like iid Exp(1), and
    E = log E[X] - E[log X] = 0 - (-gamma) = gamma = 0.5772 (Euler-Mascheroni),
    comfortably above 0.2748.
M is an IDEAL, not random, so neither is decisive -- but both say the pressure
is upward in m, and the m=4 failure is exactly where sqrt(m/(2 pi e)) = 0.48.
"""
import numpy as np
from math import log, log2, sqrt, exp, pi, e as EULER

NEED = sqrt(log(1 / 0.016) / pi)          # 1.1473, universal
GAMMA = 0.5772156649


def isprime(x):
    if x < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % q == 0:
            return x == q
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        v = pow(a, d, x)
        if v in (1, x - 1):
            continue
        for _ in range(s - 1):
            v = v * v % x
            if v == x - 1:
                break
        else:
            return False
    return True


def gen_order(p, u):
    for a in range(2, p):
        w = pow(a, (p - 1) // u, p)
        if pow(w, u // 2, p) != 1:
            return w
    raise RuntimeError


def lambda1_M(p, m, chunk=1 << 19):
    """exact min over j of || (j w^i mod+- p)_{i<m} ||, w of order 2m."""
    w = gen_order(p, 2 * m)
    pw = np.array([pow(w, i, p) for i in range(m)], dtype=np.int64)
    best = None
    half = p // 2
    for lo in range(1, p, chunk):
        hi = min(lo + chunk, p)
        j = np.arange(lo, hi, dtype=np.int64)
        # (hi-lo) x m  residues
        r = (j[:, None] * pw[None, :]) % p
        r = np.where(r > half, r - p, r)
        n2 = (r.astype(np.float64) ** 2).sum(axis=1)
        v = n2.min()
        if best is None or v < best:
            best = v
    return sqrt(best)


def main():
    print(f"threshold: ratio must exceed sqrt(ln(1/0.016)/pi) = {NEED:.4f}")
    print(f"           equivalently E_min > 2 ln({NEED:.4f}) = {2*log(NEED):.4f}\n")
    print(f"{'m':>4} {'p':>10} {'lambda_1(M)':>13} {'floor':>13} {'ratio':>7} "
          f"{'E_min':>8} {'verdict':>8} {'sqrt(m/2pie)':>13}")
    plan = [
        (4, [17, 41, 73, 89, 97]),
        (8, [17, 97, 113, 193, 241]),
        (16, [97, 193, 257, 353, 449, 577, 641, 769]),
        (32, [193, 257, 449, 577, 641, 769, 1153, 1217]),
        (64, [257, 641, 769, 1153, 1409, 2689]),
    ]
    summary = {}
    for m, ps in plan:
        u = 2 * m
        oks = 0
        tot = 0
        for p in ps:
            if not isprime(p) or (p - 1) % u != 0:
                continue
            lam = lambda1_M(p, m)
            floor = p ** ((m - 1) / m)
            ratio = lam / floor
            Emin = 2 * log(ratio)
            ok = ratio > NEED
            oks += ok
            tot += 1
            print(f"{m:>4} {p:>10} {lam:>13.2f} {floor:>13.2f} {ratio:>7.4f} "
                  f"{Emin:>8.4f} {'CLEARS' if ok else 'fails':>8} "
                  f"{sqrt(m/(2*pi*EULER)):>13.4f}")
        summary[m] = (oks, tot)
        print()
    print("SUMMARY  (cells clearing the 1.1473 threshold)")
    for m in sorted(summary):
        o, t = summary[m]
        print(f"  m = {m:>3}: {o}/{t}"
              f"    Gaussian-heuristic ratio sqrt(m/2pie) = {sqrt(m/(2*pi*EULER)):.3f}")
    print()
    print(f"generic-vector energy (iid Exp(1) intensities) = gamma = {GAMMA:.4f}")
    print(f"needed                                          = {2*log(NEED):.4f}")
    print(f"at the prize m = 128 the heuristic ratio is {sqrt(128/(2*pi*EULER)):.3f}"
          f" = {sqrt(128/(2*pi*EULER))/NEED:.2f}x the threshold")


if __name__ == "__main__":
    main()
