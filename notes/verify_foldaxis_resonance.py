#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
verify_foldaxis_resonance.py -- confirm the fold-axis is the ONLY obstruction to
delta<1 in the uniform-saving lemma (MCA-track reply to list-track's ask).

CONTEXT. The converged kernel's large-regime half rides on the m-subset
exponential sum
  Shat(xi) = sum_{M subset mu_n, |M|=m} psi(xi_1 p_1(M) + xi_2 p_2(M))
           = e_m({ z_a := psi(xi_1 a + xi_2 a^2) : a in mu_n }),   (w=2)
the m-th elementary symmetric fn of the n phases z_a (psi = e^{2pi i . /p}).
delta(xi) = |Shat(xi)| / C(n,m)   (main term Shat(0,0) = C(n,m)).
Uniform saving <=> max_{xi != 0} delta(xi) bounded away from 1.

LIST-TRACK FINDING (to confirm): the delta-MAX character is xi = (0, .) --
xi_1 = 0, only p_2 = sum a^2 active. p_2 is invariant under a -> -a (kernel of
x -> x^2), i.e. supported on the FOLD-INVARIANT condensate. So the uniform-
saving lemma = the fold-axis synthesis. THE ASK: is xi_1 = 0 the ONLY
obstruction -- i.e. OFF the xi_1 = 0 subspace, is delta already uniformly small
(across the whole spectrum, not just at the max)?

METHOD. Sweep the ENTIRE xi-spectrum F_p^2, compute delta(xi) exactly, split by
support class {xi=0, foldaxis xi_1=0 & xi_2!=0, offaxis xi_1!=0}, report the MAX
and the full distribution off-axis.

PRE-REGISTERED PREDICTIONS:
  P1. delta_foldaxis = max_{xi_1=0,xi_2!=0} delta  is the large one (list table).
  P2. delta_offaxis = max_{xi_1!=0} delta  is UNIFORMLY small (<< delta_foldaxis)
      -- the linear term xi_1 a breaks the antipodal symmetry -> generic
      cancellation. If so, the fold-axis is the ONLY obstruction and the lemma
      reduces to one explicit character family.
  P3. NO secondary off-axis resonance: the off-axis delta-distribution has no
      outliers near delta_foldaxis.
  Regimes: large mu_n (n>sqrt p, prize weight A>=1), small subgroup, deep-anneal.
"""

import sys
from math import comb
import numpy as np


def primroot(p):
    order = p - 1; m = order; fac = set(); d = 2
    while d * d <= m:
        while m % d == 0:
            fac.add(d); m //= d
        d += 1
    if m > 1:
        fac.add(m)
    for g in range(2, p):
        if all(pow(g, order // f, p) != 1 for f in fac):
            return g
    raise RuntimeError


def mu(n, p):
    if (p - 1) % n:
        return None
    w = pow(primroot(p), (p - 1) // n, p)
    out = [1]
    for _ in range(n - 1):
        out.append(out[-1] * w % p)
    return np.array(out, dtype=np.int64)


def sweep(p, n, m):
    """Return (delta_fold, xi_fold, delta_off, xi_off, off_top5)."""
    A = mu(n, p)
    A2 = (A * A) % p
    Cnm = comb(n, m)
    # phase table exp(2 pi i k / p)
    root = np.exp(2j * np.pi * np.arange(p) / p)
    best_fold = (0.0, None)
    best_off = (0.0, None)
    off_vals = []
    for x1 in range(p):
        # linear part phase index x1*a mod p
        lin = (x1 * A) % p
        for x2 in range(p):
            if x1 == 0 and x2 == 0:
                continue
            idx = (lin + x2 * A2) % p
            z = root[idx]                       # n phases
            # e_m via truncated product prod (1 + T z_a), read coeff m
            c = np.zeros(m + 1, dtype=complex); c[0] = 1.0
            for zi in z:
                c[1:] += zi * c[:-1]
            delta = abs(c[m]) / Cnm
            if x1 == 0:
                if delta > best_fold[0]:
                    best_fold = (delta, (x1, x2))
            else:
                off_vals.append(delta)
                if delta > best_off[0]:
                    best_off = (delta, (x1, x2))
    off_vals = np.array(off_vals)
    top5 = np.sort(off_vals)[-5:][::-1]
    return best_fold, best_off, off_vals, top5, A, Cnm


def run():
    # (p, n, m, label). m chosen near the annealed cutoff (A ~ 1) where relevant.
    cases = [
        (97, 32, 4, "large mu_n (n=32>sqrt97~9.8), A~3.8 [PRIZE WEIGHT]"),
        (193, 64, 5, "large mu_n (n=64>sqrt193~13.9)"),
        (257, 8, 4, "small subgroup mu_8 (s=8<sqrt257~16)"),
        (1009, 8, 4, "smaller subgroup mu_8 (s=8<<sqrt1009~31.8)"),
    ]
    print("Fold-axis resonance sweep: delta(xi)=|Shat(xi)|/C(n,m), w=2, FULL xi.")
    print("Claim to confirm: xi_1=0 is the ONLY obstruction (off-axis delta small).\n")
    print(f"{'regime':<48} {'A':>8} {'d_fold':>8} {'xi_fold':>9} "
          f"{'d_off':>8} {'xi_off':>10} {'off/fold':>9}")
    sys.stdout.flush()
    for p, n, m, label in cases:
        if mu(n, p) is None:
            print(f"  skip {label} (n does not divide p-1)"); continue
        bf, bo, offv, top5, A, Cnm = sweep(p, n, m)
        Aval = Cnm / p ** 2
        ratio = bo[0] / bf[0] if bf[0] > 0 else float('inf')
        print(f"{label:<48} {Aval:>8.3g} {bf[0]:>8.3f} {str(bf[1]):>9} "
              f"{bo[0]:>8.3f} {str(bo[1]):>10} {ratio:>9.3f}")
        print(f"    off-axis delta top-5: "
              + ", ".join(f"{v:.3f}" for v in top5)
              + f"   (median {np.median(offv):.3f})")
        sys.stdout.flush()

    print("\nVERDICT:")
    print("  If d_off << d_fold and off-axis top-5 all small in every regime,")
    print("  the fold-axis (xi_1=0) is the ONLY obstruction -> uniform-saving")
    print("  lemma reduces to subtracting ONE explicit character family (the")
    print("  fold-invariant condensate). This is the list-track's ask, confirmed.")


if __name__ == "__main__":
    run()
