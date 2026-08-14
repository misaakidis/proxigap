#!/usr/bin/env python3
r"""ATTACKING THE MARKOV STEP OF THEOREM VI.

Theorem VI bounds the non-monochromatic triples by Markov:

    #nonmono * d  <=  sum over triples of |T_i u T_j u T_l|  =  mu * C(B,3)
    =>  #nonmono <= F * C(B,3),   F := mu/d.

Markov throws away two things: that monochromatic triples also have
POSITIVE union (they are counted as 0), and the whole SHAPE of the union
distribution.  Three sharper estimators are available for free:

  F_markov   = mu / d
  F_floor    = (mu - L)/(d - L),  L = the minimum triple union  (two-point)
  F_cantelli = s^2 / (s^2 + (d-mu)^2),  s^2 the variance      (one-sided
               Chebyshev; strictly better than Markov when the union
               concentrates)

All three are valid whenever mu < d.  This script measures the TIGHTNESS
PROFILE -- the true non-mono fraction against each estimator, right across
the radius -- to find where the loss actually is.

REGISTERED PREDICTIONS:
  T1  the estimators are ordered F_cantelli <= F_floor <= F_markov wherever
      all are defined, and all three upper-bound the true fraction;
  T2  Markov is LOSSY deep inside the range (extremizers: true fraction 0
      against F of order 1/2) -- so the refinements buy CONSTANT;
  T3  Markov is nearly TIGHT where it fails (far regime, true fraction near
      1 with F near 1) -- so no refinement buys RANGE.
If T3 holds, the cube-root criterion is intrinsic to this route and the
next lever must come from outside the union statistics.

The script also builds the BARRIER CONFIGURATION: B witness sets whose
EVERY triple has union >= d.  For such a family the union statistics are
consistent with 100% non-mono triples, so no estimator that reads only the
union distribution can bound #nonmono below C(B,3) at all.
"""
import sys
import time
from itertools import combinations
from math import comb

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
from bc_band_census_20260814 import domain

T0 = time.time()


def profile(f1, f2, a, n, k):
    t, d = n - a, n - k + 1
    bad = A.bad_witnesses(f1, f2, a)
    B = len(bad)
    if B < 3:
        return None
    cl, dmap, _ = A.cliques(bad, None)
    Ts = {g: set(range(n)) - set(bad[g][1].tolist()) for g in bad}
    gs = sorted(bad)
    unions, mono = [], 0
    for i, j, l in combinations(gs, 3):
        unions.append(len(Ts[i] | Ts[j] | Ts[l]))
        if len({dmap[(i, j)], dmap[(j, l)], dmap[(i, l)]}) == 1:
            mono += 1
    u = np.array(unions, dtype=float)
    ntri = comb(B, 3)
    mu, s2, L = u.mean(), u.var(), u.min()
    p_true = (ntri - mono) / ntri
    F_m = mu / d
    F_f = (mu - L) / (d - L) if d > L else float("inf")
    F_c = (s2 / (s2 + (d - mu) ** 2)) if mu < d else float("inf")
    M = max((len(c[1]) for c in cl), default=0)

    def bound(F):
        return 2 + (M - 2) / (1 - F) if F < 1 else float("inf")

    return dict(t=t, B=B, M=M, p_true=p_true, mu=mu, s2=s2, L=L, d=d,
                F_m=F_m, F_f=F_f, F_c=F_c,
                b_m=bound(F_m), b_f=bound(F_f), b_c=bound(F_c))


def fmt(x):
    return "  inf " if x == float("inf") else f"{x:6.3f}"


def barrier(n, k, t, B, rng, trials=200):
    """B random t-sets in [n]: does EVERY triple have union >= d = n-k+1?"""
    d = n - k + 1
    best = None
    for _ in range(trials):
        Ts = [set(rng.choice(n, size=t, replace=False).tolist())
              for _ in range(B)]
        mn = min(len(Ts[i] | Ts[j] | Ts[l])
                 for i, j, l in combinations(range(B), 3))
        mu = np.mean([len(Ts[i] | Ts[j] | Ts[l])
                      for i, j, l in combinations(range(B), 3)])
        if best is None or mn > best[0]:
            best = (mn, mu)
        if mn >= d:
            return dict(found=True, minu=mn, mu=mu, d=d)
    return dict(found=False, minu=best[0], mu=best[1], d=d)


def main():
    q, n, k = A.Q, A.N, A.K
    dom = domain(q, n)
    A.CW = A.codewords(dom, q)
    d = n - k + 1
    print(f"q={q} n={n} k={k}  d=n-k+1={d}"
          f"   cube-root criterion holds while mu < d\n")
    rng = np.random.default_rng(112358)

    rows = []
    for t in (8, 10, 12, 14, 16, 18, 20, 21, 22, 23, 24, 26, 28):
        a = n - t
        cands = []
        T = rng.choice(n, size=min(t + 1, n), replace=False)
        gam = rng.choice(np.arange(1, q), size=len(T), replace=False)
        u = np.zeros(n, dtype=np.int64)
        v = np.zeros(n, dtype=np.int64)
        u[T] = (-gam) % q
        v[T] = 1
        cands.append((f"extremal", u, v))
        for (e1, e2) in ((17, 8),):
            cands.append((f"mono{e1},{e2}",
                          np.array([pow(int(x), e1, q) for x in dom],
                                   dtype=np.int64),
                          np.array([pow(int(x), e2, q) for x in dom],
                                   dtype=np.int64)))
        for tag, f1, f2 in cands:
            r = profile(f1, f2, a, n, k)
            if r:
                r["tag"] = tag
                rows.append(r)

    print("  TIGHTNESS PROFILE   (true = actual non-mono fraction)")
    print("    line        t   B    M    true   F_markov F_floor F_cantelli"
          "   B<=(mk) B<=(fl) B<=(ca)")
    for r in rows:
        print(f"    {r['tag']:<10s} {r['t']:3d} {r['B']:3d} {r['M']:4d}"
              f"  {r['p_true']:6.3f}   {fmt(r['F_m'])} {fmt(r['F_f'])}"
              f"  {fmt(r['F_c'])}   "
              f"{fmt(r['b_m'])} {fmt(r['b_f'])} {fmt(r['b_c'])}")

    ok_order = all(r["F_c"] <= r["F_f"] + 1e-9 and r["F_f"] <= r["F_m"] + 1e-9
                   for r in rows if r["F_c"] != float("inf"))
    ok_valid = all(r["p_true"] <= min(r["F_m"], r["F_f"], r["F_c"]) + 1e-9
                   for r in rows)
    print(f"\n  T1 ordering F_cantelli <= F_floor <= F_markov: {ok_order}")
    print(f"  T1 all three are valid upper bounds on the true fraction:"
          f" {ok_valid}")

    inside = [r for r in rows if r["F_m"] < 1]
    outside = [r for r in rows if r["F_m"] >= 1]
    if inside:
        gap = np.mean([r["F_m"] - r["p_true"] for r in inside])
        print(f"  T2 inside the range (F<1): mean slack F_markov - true ="
              f" {gap:.3f}  over {len(inside)} lines")
    if outside:
        gap = np.mean([min(r['F_m'], 1.0) - r["p_true"] for r in outside])
        print(f"  T3 outside the range (F>=1): mean slack min(F,1) - true ="
              f" {gap:.3f}  over {len(outside)} lines"
              f"   [small slack => Markov is near-tight where it fails]")

    print("\n  THE BARRIER CONFIGURATION")
    print("    Is there a family of B t-sets with EVERY triple union >= d?")
    for t in (20, 22, 24, 26):
        for B in (10, 20):
            b = barrier(n, k, t, B, rng, trials=60)
            print(f"      t={t:3d} B={B:3d}:  min triple union"
                  f" {b['minu']:3d}  (d={b['d']})  mean {b['mu']:5.2f}"
                  f"   every-triple-covers: {b['found']}")
    print("    Where such a family exists, the union distribution is")
    print("    consistent with 100% non-mono triples, so NO estimator")
    print("    reading only the union statistics can bound #nonmono at all.")
    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
