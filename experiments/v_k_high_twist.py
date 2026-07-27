#!/usr/bin/env python3
"""Push k higher: does the measured law |F| ~ p^{k-1+1/2} survive as k grows?

The k=3 and k=4 runs both landed at the HALF-INTEGER law

        non-paired components  ~  p^{k-1+1/2}          (sqrt cancellation is p^{k-1},
                                                        the main term is p^{2k-2})

and the two hypotheses SEPARATE further as k grows: the gap between the measured law
and the main term is (2k-2) - (k-1/2) = k - 3/2, so k=6 discriminates four times as
sharply as k=3.  That is the reason to push k rather than to add primes.

TWO THINGS THIS SCRIPT DOES THAT THE EARLIER ONES DID NOT
---------------------------------------------------------
1.  ONE LADDER FOR EVERY k.  The same d, the same primes, the same statistic, so the
    k-column is an apples-to-apples comparison and not four differently-conditioned runs.

2.  A NULL FOR THE max-over-components EFFECT.  The number of non-paired multiset pairs
    grows fast in k (d=3: 24 at k=3, 274 at k=6), and a max over more components fits a
    HIGHER exponent even when every component obeys the law exactly.  That artefact is
    what produced the two wrong readings earlier in this campaign.  So the script fits a
    synthetic ensemble -- true exponent k-1/2, lognormal scatter matched to the observed
    residuals, same ladder, same component count -- and prints how much inflation to
    expect BEFORE printing the verdict.  The MEDIAN component exponent, which is immune
    to the effect, is reported alongside and is the statistic to trust.

Chunked Gram: the product depends only on the MULTISET of twists, and the xi-grid is
swept in row blocks, so memory is O(#multisets * block * p) instead of O(#multisets * p^2).

Usage:
    python3 experiments/v_k_high_twist.py --d 3 --k 3 4 5 6 --pmax 600
"""

import argparse
import itertools
import math
import sys

import numpy as np


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def gram(p, d, k, budget_bytes=96 << 20):
    """{(J,K): |F(J;K)|} over multisets, computed by a chunked Gram over the xi-grid."""
    mss = list(itertools.combinations_with_replacement(range(d), k))
    M = len(mss)
    rows = max(1, min(p, int(budget_bytes / (M * p * 16))))
    g = primitive_root(p)
    a = np.array([pow(g, t, p) for t in range(p - 1)], dtype=np.int64)
    t = np.arange(p - 1)
    wts = np.exp(2j * np.pi * np.outer(np.arange(d), t) / d)        # (d, p-1)
    E2 = np.exp(2j * np.pi * np.outer((a * a) % p, np.arange(p)) / p)   # (p-1, p)
    G = np.zeros((M, M), dtype=complex)
    for lo in range(0, p, rows):
        hi = min(p, lo + rows)
        E1b = np.exp(2j * np.pi * np.outer(a, np.arange(lo, hi)) / p)   # (p-1, R)
        Tb = np.empty((d, hi - lo, p), dtype=complex)
        for j in range(d):
            Tb[j] = (wts[j][:, None] * E1b).T @ E2
        P = np.empty((M, (hi - lo) * p), dtype=complex)
        for i, J in enumerate(mss):
            acc = np.ones((hi - lo, p), dtype=complex)
            for j in J:
                acc = acc * Tb[j]
            P[i] = acc.ravel()
        G += P.conj() @ P.T
    G = np.abs(G) / p ** 2
    paired, sumres = {}, {}
    for i, J in enumerate(mss):
        for l, K in enumerate(mss):
            if (sum(J) - sum(K)) % d != 0:
                continue                       # selection rule: F = 0 identically
            (paired if i == l else sumres)[(J, K)] = float(G[i, l])
    return paired, sumres


def fit(P, V):
    lp = np.log(np.asarray(P, dtype=float))
    lv = np.log(np.maximum(np.asarray(V, dtype=float), 1e-300))
    return float(np.polyfit(lp, lv, 1)[0])


def null_max_inflation(P, ncomp, sigma, true_exp, trials=400, seed=1):
    """Null ensemble: EVERY component obeys p^{true_exp} exactly, up to lognormal noise.

    Returns three things, because the two "max" statistics inflate for different reasons
    and only the second speaks to whether an individual component beats the law:
        (mean, 95pct) of the fit to max-over-components of the VALUES
        (mean, 95pct) of the max over components of the per-component SLOPES
        the sd of a single component's fitted slope
    """
    rng = np.random.default_rng(seed)
    P = np.asarray(P, dtype=float)
    lp = np.log(P)
    fv, fs = [], []
    for _ in range(trials):
        noise = rng.normal(0.0, sigma, size=(ncomp, len(P)))
        L = true_exp * lp[None, :] + noise
        fv.append(fit(P, np.exp(L).max(axis=0)))
        A = np.polyfit(lp, L.T, 1)[0]                 # slope of every component at once
        fs.append(A.max())
    fv, fs = np.array(fv), np.array(fs)
    sd1 = sigma / (math.sqrt(len(P)) * float(np.std(lp)))
    return ((float(fv.mean()), float(np.quantile(fv, 0.95))),
            (float(fs.mean()), float(np.quantile(fs, 0.95))), sd1)


def run_k(d, k, ps, verbose=True):
    tgt = k - 1 + 0.5                     # the measured law from k = 3, 4
    main = 2 * k - 2                      # paired main term / accidental-family exponent
    rows, comp, pcomp = [], {}, []
    if verbose:
        print(f"\n--- d = {d}, k = {k}   [dim {2*k-2}, main p^{main}, "
              f"sqrt p^{k-1}, measured law p^{tgt}] ---")
        print(f"{'p':>6} {'s':>6} {'#pairs':>7} {'max non-paired':>15} "
              f"{'/p^' + f'{tgt}':>12} {'/p^' + str(main):>11} {'paired/p^' + str(main):>15}")
    for p in ps:
        pa, sr = gram(p, d, k)
        if not sr:
            continue
        ms, mp = max(sr.values()), max(pa.values())
        for key, v in sr.items():
            comp.setdefault(key, []).append((p, v))
        rows.append((p, ms, mp))
        if verbose:
            print(f"{p:>6} {(p-1)//d:>6} {len(sr):>7} {ms:>15.5g} "
                  f"{ms/p**tgt:>12.4f} {ms/p**main:>11.3g} {mp/p**main:>15.4f}")
            sys.stdout.flush()
    if len(rows) < 4:
        print("  not enough primes\n")
        return None
    P = [r[0] for r in rows]
    e_max = fit(P, [r[1] for r in rows])
    e_pa = fit(P, [r[2] for r in rows])
    # per-component exponents and the residual scatter that feeds the null
    resid = []
    for key, pts in comp.items():
        if len(pts) < 4:
            continue
        e = fit([x for x, _ in pts], [v for _, v in pts])
        pcomp.append(e)
        lp = np.log([x for x, _ in pts])
        lv = np.log([max(v, 1e-300) for _, v in pts])
        resid.extend(lv - (tgt * lp + np.mean(lv - tgt * lp)))
    pcomp = np.array(sorted(pcomp))
    sigma = float(np.std(resid)) if resid else 0.3
    (n_null, q95), (s_null, s95), sd1 = null_max_inflation(
        P, max(len(pcomp), 1), sigma, tgt)
    print(f"\n  paired main term          : {e_pa:.3f}   (expected {main})")
    print(f"  per-component exponents   : min {pcomp.min():.3f}  "
          f"MEDIAN {np.median(pcomp):.3f}  max {pcomp.max():.3f}   "
          f"over {len(pcomp)} pairs")
    print(f"  spread of those exponents : sd {pcomp.std():.3f}   "
          f"vs {sd1:.3f} expected from fit noise alone "
          f"({'no real spread' if pcomp.std() < 1.25 * sd1 else 'REAL spread'})")
    print(f"  worst component vs null   : {pcomp.max():.3f}  "
          f"vs null max-slope {s_null:.3f} (95th {s95:.3f})  -> "
          f"{'inside the null' if pcomp.max() <= s95 else 'ABOVE the null'}")
    print(f"  max-over-components fit   : {e_max:.3f}")
    print(f"  NULL (true {tgt}, sigma {sigma:.2f}, {len(pcomp)} comps): "
          f"max-fit lands at {n_null:.3f}, 95th pct {q95:.3f}")
    med = float(np.median(pcomp))
    # The paired components are known EXACTLY (2k-2), so they calibrate the finite-p bias
    # of the fitting procedure itself: the paired fit comes out at (2k-2)(1+beta) with
    # beta ~ 0.01, and dividing the non-paired median by the same (1+beta) removes it.
    cmed = med * main / e_pa
    print(f"  bias-calibrated median    : {cmed:.3f}   "
          f"(paired fit says the fit runs {100*(e_pa/main-1):+.2f}% high at this p-range)")
    print(f"  excess over sqrt canc.    : {cmed - (k-1):+.3f}   "
          f"(the law predicts exactly +0.500, k-independently)")
    if med > main - 0.5:
        v = f"*** median at the main term {main} -- accidental family, (V) FAILS ***"
    elif abs(med - tgt) < 0.35:
        v = f"median consistent with p^{tgt} -- the law extends to k = {k}"
    elif med < k - 1 + 0.15:
        v = f"median at/below sqrt cancellation p^{k-1} -- better than the law"
    else:
        v = "intermediate -- inconclusive"
    print(f"  VERDICT (median {med:.3f}): {v}")
    return dict(k=k, med=med, cmed=cmed, mx=e_max, null=n_null, q95=q95,
                npairs=len(pcomp), paired=e_pa, tgt=tgt, main=main,
                worst=float(pcomp.max()), s95=s95, sd=float(pcomp.std()), sd1=sd1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d", type=int, default=3)
    ap.add_argument("--k", type=int, nargs="+", default=[3, 4, 5, 6])
    ap.add_argument("--pmax", type=int, default=600)
    ap.add_argument("--ratio", type=float, default=1.35)
    args = ap.parse_args()
    ps, nxt = [], 20
    for p in range(11, args.pmax):
        if isprime(p) and (p - 1) % args.d == 0 and p >= nxt:
            ps.append(p)
            nxt = int(p * args.ratio)
    print("=" * 100)
    print(f"(V) checkpoint pushed in k.  d = {args.d} held fixed; ONE ladder for every k: "
          f"{ps}")
    print("=" * 100)
    out = []
    for k in args.k:
        r = run_k(args.d, k, ps)
        if r:
            out.append(r)
    if len(out) >= 2:
        print("\n" + "=" * 100)
        print(f"{'k':>3} {'#pairs':>7} {'law k-1/2':>10} {'MEDIAN':>8} {'calib':>7} "
              f"{'excess':>8} {'worst':>7} {'null wst':>9} {'sd':>6} {'sd noise':>9} "
              f"{'paired (2k-2)':>14}")
        for r in out:
            print(f"{r['k']:>3} {r['npairs']:>7} {r['tgt']:>10.1f} {r['med']:>8.3f} "
                  f"{r['cmed']:>7.3f} {r['cmed']-(r['k']-1):>+8.3f} {r['worst']:>7.3f} "
                  f"{r['s95']:>9.3f} {r['sd']:>6.3f} {r['sd1']:>9.3f} "
                  f"{r['paired']:>7.3f}/{r['main']:<6}")
        print("=" * 100)


if __name__ == "__main__":
    main()
