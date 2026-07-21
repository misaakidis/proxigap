#!/usr/bin/env python3
"""
fibre_distribution_exact.py -- the FULL fibre-size distribution of E_w, exactly.

Everything in notes/Nsp_prime_dependence.md was measured at the SINGLE distinguished
fibre z = 0.  Lambda_max is a max over ALL p^w fibres.  This script closes that gap.

Isolated form of the residue (see the note's 11):

    Lambda_max  <=  poly(n) * (1 + C(n,m)/p^w)          [max-to-mean concentration]

with the conjecture that the fibre-size histogram is

    Poisson( C(n,m)/p^w )   +   the deterministic condensate Lambda_0 at z = 0

and NO third component.  A third component = over-dispersion = Fano factor > 1
away from z = 0, and it is exactly what a "correlated family" (Sieber-Richter,
THE_ROOT.md 4.2) would look like.

METHOD.  Exact DP, no enumeration: f[k][s1][s2] = #{k-subsets with p1=s1, p2=s2}.
Per element x, f[k] += roll(f[k-1], (x, x^2)).  Cost O(n m p^2), memory O(m p^2).
This computes the ENTIRE distribution over all p^2 fibres exactly -- so the max is
a true max, not a sampled one.

Usage: python3 experiments/fibre_distribution_exact.py
"""
import sys, math
import numpy as np

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from Nsp_prime_dependence import mu_list, lambda0


def fibre_table(p, n, m, S=None):
    """Exact f[s1][s2] = #{m-subsets of mu_n : p1 = s1, p2 = s2}, w = 2."""
    if S is None:
        S = mu_list(p, n)
    f = np.zeros((m + 1, p, p), dtype=np.int64)
    f[0, 0, 0] = 1
    for x in S:
        x2 = (x * x) % p
        for k in range(min(m, len(S)), 0, -1):
            f[k] += np.roll(f[k - 1], (x, x2), axis=(0, 1))
    return f[m]


def analyse(p, n, m):
    S = mu_list(p, n)
    F = fibre_table(p, n, m, S)
    tot = int(F.sum())
    assert tot == math.comb(n, m), (p, n, m, tot, math.comb(n, m))
    mean = tot / (p * p)

    z0 = int(F[0, 0])
    l0 = lambda0(n, m)

    # the whole distribution, and the distribution with the z=0 cell removed
    flat = F.ravel()
    off = np.delete(flat, 0)                     # drop the (0,0) cell
    fano_all = flat.var() / max(flat.mean(), 1e-12)
    fano_off = off.var() / max(off.mean(), 1e-12)
    mx_all, mx_off = int(flat.max()), int(off.max())

    # how many fibres attain the max, and the top of the off-zero distribution
    n_at_max = int((off == mx_off).sum())

    # Poisson prediction for the max of p^2 - 1 iid Poisson(mean) variables
    # (solve  (p^2) * P(X >= t) ~ 1  by direct summation)
    lam = off.mean()
    t, tail = 0, 1.0
    pm = math.exp(-lam) if lam < 500 else 0.0
    cum = 0.0
    while t < 10000:
        cum += pm
        if (1 - cum) * (p * p) < 1:
            break
        t += 1
        pm *= lam / t
    pois_max = t

    return {"p": p, "n": n, "m": m, "mean": mean, "z0": z0, "lam0": l0,
            "Nsp_z0": (z0 - l0) / n, "fano_all": fano_all, "fano_off": fano_off,
            "max_all": mx_all, "max_off": mx_off, "n_at_max": n_at_max,
            "pois_max": pois_max,
            "ratio": mx_all / max(1.0, mean),
            "ratio_off": mx_off / max(1.0, mean)}


def main():
    print("EXACT full fibre distribution of E_2 (w=2) over ALL p^2 fibres.")
    print("Isolated residue:  max/(1+mean) <= poly(n)?   third component => fano_off > 1\n")
    print(f"{'n':>4}{'m':>4}{'p':>6}{'C(n,m)':>12}{'mean':>10}{'z0':>9}{'Lam0':>6}"
          f"{'Nsp(z0)':>9}{'max_all':>9}{'max_off':>9}{'Poismax':>9}"
          f"{'fano_all':>10}{'fano_off':>10}{'max/(1+mean)':>14}")
    rows = []
    jobs = []
    for p in (97, 193, 257, 449):
        for m in (4, 6, 8, 10, 12, 16):
            jobs.append((32, m, p))
    for p in (193, 257, 449):
        for m in (4, 6, 8):
            jobs.append((64, m, p))
    for n, m, p in jobs:
        try:
            r = analyse(p, n, m)
        except AssertionError as e:
            print(f"  ASSERTION FAILED {n} {m} {p}: {e}")
            continue
        rows.append(r)
        print(f"{n:>4}{m:>4}{p:>6}{math.comb(n,m):>12}{r['mean']:>10.2f}{r['z0']:>9}"
              f"{r['lam0']:>6}{r['Nsp_z0']:>9.2f}{r['max_all']:>9}{r['max_off']:>9}"
              f"{r['pois_max']:>9}{r['fano_all']:>10.3f}{r['fano_off']:>10.3f}"
              f"{r['ratio']:>14.2f}")

    print("\n--- SUMMARY ---")
    fa = np.array([r["fano_off"] for r in rows])
    print(f"  Fano factor OFF the z=0 cell: mean={fa.mean():.3f} sd={fa.std():.3f} "
          f"min={fa.min():.3f} max={fa.max():.3f}   [1.000 = exactly Poisson]")
    print(f"  Fano factor INCLUDING z=0   : "
          f"{np.array([r['fano_all'] for r in rows]).max():.3f} (max)"
          "   <- the condensate is a real over-dispersion, as expected")
    ok = sum(1 for r in rows if r["max_off"] <= r["pois_max"])
    print(f"  max_off <= Poisson-predicted max in {ok}/{len(rows)} cases")
    print(f"  max_off / Poisson-predicted max: "
          f"mean={np.mean([r['max_off']/max(r['pois_max'],1) for r in rows]):.3f}, "
          f"max={np.max([r['max_off']/max(r['pois_max'],1) for r in rows]):.3f}")
    print(f"  is the global max at z=0?  "
          f"{sum(1 for r in rows if r['max_all'] > r['max_off'])}/{len(rows)} cases")


if __name__ == "__main__":
    main()
