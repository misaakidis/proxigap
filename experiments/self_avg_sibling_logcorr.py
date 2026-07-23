#!/usr/bin/env python3
"""
self_avg_sibling_logcorr.py  — FHK/branching-fit test for C1's fibre landscape.

Purpose (arithmetic-self-averaging siblings probe, 2026-07-23):
Decide whether  log G(z)  is LOG-CORRELATED (branching / critical multiplicative
chaos -> Fyodorov-Hiary-Keating template applies, max ~ typical + O(log) with a
branching correction) or SHORT-RANGE / independent (Gumbel independent-EV -> FHK
is the WRONG template).  This reproduces and sharpens rem_extreme_value.md §3.1
with an explicit FHK-framed statistic:

    slope of  Cov(log G(z), log G(z+d))  against  -log|d|.

  slope ~ +1  =>  log-correlated field  (FHK / branching signature)
  slope ~  0  =>  short-range / independent  (Gumbel independent-EV)

Also reports:
  - generic max in units of sigma and vs the independent-EV band sqrt(2 ln N_eff),
  - the z=0 fixed-point height (the deterministic algebraic spike),
  - a kurtosis check on the generic distribution of G (independent-Gaussian trace
    picture vs anything heavier).

Exact integer DP over elementary symmetric functions e1=Sum x, e2=Sum x^2 on mu_n,
state (k+1) x p x p, cost O(n*m*p^2).  w=2 (two-syndrome) throughout, matching the
corpus object G(z)=#{m-subsets of mu_n : (Sum x, Sum x^2)=z}.
No external deps beyond math; validated by  Sum_z G(z) == C(n,m).
"""

import math
import cmath
from itertools import combinations


def mu_n(n, p):
    """The n-th roots of unity in F_p^* as residues (requires n | p-1)."""
    # find a generator of F_p^*
    def order(g):
        o, x = 1, g % p
        while x != 1:
            x = (x * g) % p
            o += 1
        return o
    g = None
    for cand in range(2, p):
        if order(cand) == p - 1:
            g = cand
            break
    assert g is not None
    h = pow(g, (p - 1) // n, p)  # primitive n-th root
    roots = []
    x = 1
    for _ in range(n):
        roots.append(x)
        x = (x * h) % p
    assert len(set(roots)) == n, "n must divide p-1"
    return roots


def fibre_table(n, p, m):
    """G[a][b] = #{m-subsets M of mu_n : (sum x, sum x^2) = (a,b) mod p}."""
    roots = mu_n(n, p)
    # dp[k] : dict (a,b) -> count of k-subsets with those (e1, e2)
    # knapsack: process elements, update counts with k DESCENDING (each element used once)
    dp = [dict() for _ in range(m + 1)]
    dp[0][(0, 0)] = 1
    for x in roots:
        x2 = (x * x) % p
        for k in range(m - 1, -1, -1):
            if not dp[k]:
                continue
            tgt = dp[k + 1]
            for (a, b), c in dp[k].items():
                na = (a + x) % p
                nb = (b + x2) % p
                tgt[(na, nb)] = tgt.get((na, nb), 0) + c
    G = dp[m]
    total = sum(G.values())
    assert total == math.comb(n, m), (total, math.comb(n, m))
    return G  # dict (a,b)->count, defaulting 0 elsewhere


def analyze(n, p, m):
    G = fibre_table(n, p, m)
    Gmat = [[0] * p for _ in range(p)]
    for (a, b), c in G.items():
        Gmat[a][b] = c

    cells = p * p
    A = math.comb(n, m) / cells  # annealed mean per cell
    vals = [Gmat[a][b] for a in range(p) for b in range(p)]
    mean = sum(vals) / cells
    var = sum((v - mean) ** 2 for v in vals) / cells
    sd = math.sqrt(var) if var > 0 else 1.0
    # kurtosis (excess)
    if var > 0:
        m4 = sum((v - mean) ** 4 for v in vals) / cells
        kurt = m4 / var ** 2 - 3.0
    else:
        kurt = float("nan")

    G0 = Gmat[0][0]
    # generic max = max over z != 0 AND not on the e1=0 line (the short-orbit strata)
    gen_max = 0
    gen_argmax = None
    for a in range(p):
        for b in range(p):
            if a == 0:   # excludes z=0 and the e1=0 line (both short-orbit strata)
                continue
            if Gmat[a][b] > gen_max:
                gen_max = Gmat[a][b]
                gen_argmax = (a, b)
    sigma0 = (G0 - mean) / sd
    sigma_gen = (gen_max - mean) / sd

    # effective independent cell count: p^2 / n  (mu_n scaling orbits), per rem_extreme_value
    N_eff = cells / n
    ev_band = math.sqrt(2 * math.log(N_eff))

    # ---- FHK test: Cov(logG(z), logG(z+d)) vs -log|d| along the b-axis (e1 fixed != 0) ----
    # Use L(z) = log(1+G(z)) to tolerate zeros; correlate along a generic slice a=a0.
    def cov_vs_logdist():
        # average correlation C(d) over reference columns, for shifts d in the e2 coordinate,
        # restricted to generic rows a0 != 0 (short-range test on the generic landscape).
        Lmean = 0.0
        cnt = 0
        rows = [a0 for a0 in range(1, p)]
        Lrow = {}
        for a0 in rows:
            r = [math.log(1 + Gmat[a0][b]) for b in range(p)]
            Lrow[a0] = r
            Lmean += sum(r)
            cnt += p
        Lmean /= cnt
        # variance
        v = 0.0
        for a0 in rows:
            for b in range(p):
                v += (Lrow[a0][b] - Lmean) ** 2
        v /= cnt
        if v <= 0:
            return None
        # C(d) = average over a0,b of (L[b]-mean)(L[b+d]-mean)/v
        data = []
        for d in range(1, min(p // 2, 60)):
            s = 0.0
            for a0 in rows:
                r = Lrow[a0]
                for b in range(p):
                    s += (r[b] - Lmean) * (r[(b + d) % p] - Lmean)
            s /= (cnt)
            Cd = s / v
            data.append((d, Cd))
        return data

    data = cov_vs_logdist()
    slope = float("nan")
    if data:
        # regress C(d) on -log(d)
        xs = [-math.log(d) for (d, _) in data]
        ys = [Cd for (_, Cd) in data]
        xb = sum(xs) / len(xs)
        yb = sum(ys) / len(ys)
        num = sum((x - xb) * (y - yb) for x, y in zip(xs, ys))
        den = sum((x - xb) ** 2 for x in xs)
        slope = num / den if den > 0 else float("nan")
        rms_C = math.sqrt(sum(y * y for y in ys) / len(ys))
    else:
        rms_C = float("nan")

    return {
        "n": n, "p": p, "m": m,
        "A": A, "mean": mean, "sd": sd, "kurt_excess": kurt,
        "Lambda_max": max(vals), "G0": G0, "gen_max": gen_max, "gen_argmax": gen_argmax,
        "sigma0": sigma0, "sigma_gen": sigma_gen,
        "N_eff": N_eff, "ev_band": ev_band,
        "logcorr_slope": slope, "rms_C_generic": rms_C,
        "floor_1_over_sqrt_cells": 1.0 / math.sqrt(cells),
    }


def main():
    cases = [
        (16, 17, 8),
        (16, 97, 8),
        (32, 97, 8),
        (32, 97, 10),
        (32, 193, 12),
    ]
    print("=" * 100)
    print("FHK / branching-fit test for C1's fibre landscape  (log-correlated vs short-range)")
    print("=" * 100)
    for (n, p, m) in cases:
        try:
            r = analyze(n, p, m)
        except AssertionError as e:
            print(f"n={n} p={p} m={m}: SKIP ({e})")
            continue
        print(f"\nn={r['n']} p={r['p']} m={r['m']}   A={r['A']:.3f}  Lambda_max={r['Lambda_max']}")
        print(f"  z=0 fixed point:   G0={r['G0']}   sigma0={r['sigma0']:+.2f}")
        print(f"  generic max (a!=0): {r['gen_max']} at {r['gen_argmax']}  sigma_gen={r['sigma_gen']:+.2f}"
              f"   indep-EV band sqrt(2 ln N_eff)={r['ev_band']:.2f}  (N_eff={r['N_eff']:.0f})")
        print(f"  generic distribution: excess kurtosis={r['kurt_excess']:+.3f}   (0 = Gaussian/indep-trace)")
        print(f"  FHK log-correlation test:")
        print(f"     slope of C(d) vs -log(d) = {r['logcorr_slope']:+.4f}   "
              f"[ +1 => log-correlated/FHK ; ~0 => short-range/independent ]")
        print(f"     rms generic C(d) = {r['rms_C_generic']:.4f}   "
              f"(1/sqrt(cells) floor = {r['floor_1_over_sqrt_cells']:.4f})")
    print("\n" + "=" * 100)
    print("VERDICT KEY:  slope ~ 0 and rms_C at/below the 1/sqrt(cells) floor")
    print("  => generic landscape is SHORT-RANGE / independent-EV (Gumbel), NOT log-correlated.")
    print("  => FHK/branching is the WRONG template for the mean->max; the difficulty is the")
    print("     DETERMINISTIC z=0 spike (sigma0 large), not a branching maximum.")
    print("=" * 100)


if __name__ == "__main__":
    main()
