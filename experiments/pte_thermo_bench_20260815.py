#!/usr/bin/env python3
"""THE THERMODYNAMIC BENCH -- the physical observables of Torquato-Zhang-Stillinger
(arXiv:1503.06436v2), computed on code-crystal configurations.

R31's bench measured the ALGEBRA of a band-vanishing configuration (norms, strata, orbits).
This one measures its THERMODYNAMICS, using the observable list of the stealthy-hyperuniform
ensemble theory.  The point of the import is Eq. 37, which is EXACT:

    d_c = d(1 - 2 chi)          chi = M(K)/[d(N-1)]

-- the dimension per particle of the ground-state manifold, vanishing exactly at chi = 1/2.
On a lattice, "dimension" becomes log-count, and that identity becomes

    [configurational entropy]  =  n*H(a/n)  -  w*log2(p)

which is R31 section 8b's first-moment ledger.  So the prize's deficit factors (1.59, 1.51,
1.08, 1.37 at the four rates) are the amounts by which d_c > 0 at prize parameters: THE
DEPLOYED CODE SITS IN THE DEGENERATE, DISORDERED PHASE.

PROBES IMPLEMENTED (each with its paper reference):

  sigma2(R)   number variance in a window of R consecutive sites, exactly Var_j |M cap [j,j+R)|.
              The defining hyperuniformity statistic (paper section on sigma^2(R) ~ R^{d-1}).
              DIAGNOSES: suppression of long-wavelength density fluctuations.  A band at low
              frequencies forces suppression at LARGE R, so both crystals and sporadics should
              be hyperuniform and random configurations should not.

  S(k)        structure factor |Mhat(k)|^2/N over C.  Exact.

  tau         translational order metric, sum_k (S(k)-1)^2 / n.  DIAGNOSES: departure from
              the ideal-gas/Poisson reference.

  Phi_inf     the ARCHIMEDEAN band energy sum_{r<=w} |Ahat(r)-Bhat(r)|^2 over C.  This is the
              paper's collective-coordinate potential Phi evaluated at OUR band.  Zero exactly
              on crystals; positive on sporadics.  It is the second place: a sporadic is a
              configuration that is a GROUND STATE AT p AND AN EXCITED STATE AT INFINITY, and
              Theorem R-S is the product formula linking the two.

  gap         nearest-neighbour gap distribution (paper section IX).

Run:  python3 experiments/pte_thermo_bench_20260815.py
"""
import functools
import math
import random
import sys
import os
import cmath

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pte_bench_20260815 import Pair, census, is_block_pair, primes_1_mod_n  # noqa: E402

print = functools.partial(print, flush=True)


def number_variance(S, n):
    """sigma^2(R) = Var over window position of |S cap [j, j+R)|, for R = 1..n-1."""
    ind = [1 if i in S else 0 for i in range(n)]
    pref = [0] * (2 * n + 1)
    for i in range(2 * n):
        pref[i + 1] = pref[i] + ind[i % n]
    out = []
    for R in range(1, n):
        c = [pref[j + R] - pref[j] for j in range(n)]
        m = sum(c) / n
        out.append(sum((x - m) ** 2 for x in c) / n)
    return out


def structure_factor(S, n):
    N = len(S)
    return [abs(sum(cmath.exp(2j * cmath.pi * i * k / n) for i in S)) ** 2 / N
            for k in range(n)]


def tau_metric(S, n):
    Sk = structure_factor(S, n)
    return sum((x - 1.0) ** 2 for k, x in enumerate(Sk) if k) / n


def phi_infinity(P):
    """The archimedean band energy: sum_{r=1..w} |Ahat(r) - Bhat(r)|^2 over C."""
    n = P.n
    tot = 0.0
    for r in range(1, P.w + 1):
        z = sum(P.F[i] * cmath.exp(2j * cmath.pi * i * r / n) for i in range(n))
        tot += abs(z) ** 2
    return tot


def gaps(S, n):
    s = sorted(S)
    return sorted((s[(i + 1) % len(s)] - s[i]) % n for i in range(len(s)))


def main():
    print("THE THERMODYNAMIC BENCH -- stealthy-hyperuniform observables on code crystals")
    print("registered predictions, before running:")
    print("  P1  crystals AND sporadics both hyperuniform: sigma^2(R) suppressed vs random at")
    print("      large R (a low-frequency band suppresses long-wavelength fluctuations)")
    print("  P2  Phi_inf = 0 on every crystal and > 0 on every sporadic (char-0 dichotomy)")
    print("  P3  tau separates crystal from sporadic, and does NOT separate sporadic from random")
    print()
    rnd = random.Random(17)
    for (n, w, a) in [(16, 2, 4), (16, 3, 6), (32, 3, 4)]:
        for p in primes_1_mod_n(n, n, 300):
            try:
                prs = census(n, w, a, p)
            except (ValueError, MemoryError):
                continue
            spor = [P for P in prs if not is_block_pair(P)]
            blk = [P for P in prs if is_block_pair(P)]
            if len(spor) < 8:
                continue
            ctrl = []
            for _ in range(200):
                Ssub = rnd.sample(range(n), 2 * a)
                ctrl.append(Pair(n, w, Ssub[:a], Ssub[a:]))
            print(f"=== cell n={n} w={w} a={a}  p={p}   "
                  f"sporadic {len(spor)}  crystal {len(blk)}  random {len(ctrl)}")

            def agg(ps, f):
                v = [f(P) for P in ps]
                return sum(v) / len(v) if v else float("nan")

            # number variance profile, averaged, at a few window sizes
            Rs = [n // 8, n // 4, n // 2, 3 * n // 4]
            print(f"   {'class':>9} {'Phi_inf':>10} {'tau':>8}  sigma^2(R) at R = "
                  + " ".join(f"{R:>5}" for R in Rs))
            for tag, ps in (("sporadic", spor), ("crystal", blk), ("random", ctrl)):
                if not ps:
                    continue
                nv = [number_variance(set(P.A), n) for P in ps]
                prof = [sum(v[R - 1] for v in nv) / len(nv) for R in Rs]
                print(f"   {tag:>9} {agg(ps, phi_infinity):>10.3f} "
                      f"{agg(ps, lambda P: tau_metric(set(P.A), n)):>8.3f}  "
                      + "                 " + " ".join(f"{x:>5.2f}" for x in prof))
            zero_phi_spor = sum(1 for P in spor if phi_infinity(P) < 1e-9)
            zero_phi_blk = sum(1 for P in blk if phi_infinity(P) < 1e-9)
            print(f"   P2 check: Phi_inf = 0 on {zero_phi_blk}/{len(blk)} crystals and "
                  f"{zero_phi_spor}/{len(spor)} sporadics")
            print()
            break


if __name__ == "__main__":
    main()
