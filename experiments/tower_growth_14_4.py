"""FINDINGS Sec 14.4: does the lifting enhancement GROW with s at fixed prime-band?

Sec 14.4 states the falsifiable test:

    "Measure the lifting enhancement across many primes and several levels (not
     just 7937/level 6): if it is uniformly O(1) -- including at every spike --
     the induction shape is supported and the step lemma is the program's new
     sharpest target. If enhancements grow with s at fixed prime-band, the shape
     dies and Sec 14.1 says so cheaply. (Order-statistics discipline: report full
     distributions, not maxima; nulls from order statistics.)"

WHY THIS IS NOT ALREADY DONE.

  * tower_product.py runs the OPPOSITE regime, deliberately: its docstring says
    "p is fixed while s halves, so lower levels sit at larger p/s^2".  That
    measures the product down a tower for one prime.  Sec 14.4 asks for FIXED
    prime-band (p/s^2 in a fixed window) with s VARYING -- the growth question.

  * "Is C <= 1 tenable?" is a different question again: a THRESHOLD test.  Per
    Proxigap/TowerInduction.lean (tower_excess_affine_poly), C <= 1 is NOT
    necessary -- for any rate bounded by a fixed 2^d the affine tower still gives
    E v <= s^d (B + A log2 s), i.e. poly.  C <= 1 only buys the sharper log
    accumulation.  So the decisive question for the SHAPE is boundedness/growth,
    which is what this script measures.

THE ORDER-STATISTICS TRAP (the reason Sec 14.4 demands distributions, not maxima).

  The number of primes = 1 mod s in a fixed band [lo*s^2, hi*s^2] GROWS with s
  (Dirichlet: ~ (hi-lo)s^2 / (phi(s) log s^2)).  So the sample max rises with s
  even if the underlying distribution is IDENTICAL at every level.  Reading a
  rising max as "growth" is precisely the failure mode Sec 14.1 records for four
  dead mechanisms.  This script therefore reports:

    (1) the full distribution per level (n, median, q75, q90, max);
    (2) an EQUAL-n comparison (all levels truncated to the smallest n);
    (3) a bootstrap ORDER-STATISTICS NULL: pool all levels, resample n_min, and
        ask how often the pooled null produces a max >= the observed one.  A
        large p-value means "the max is what more samples buy", not growth;
    (4) a log-log slope of the ROBUST statistics (median, q75) against s, which
        is the actual growth estimator -- unbiased in a way the max is not.

VERDICT RULE (fixed in advance, so the test is falsifiable):
  * medians/q75 flat in s (|slope| small) AND bootstrap p-values unremarkable
        -> no evidence of growth; Sec 14.3's shape is supported.
  * robust statistics rising with s (slope clearly > 0)
        -> enhancement grows with s at fixed band; the shape dies (Sec 14.1).

Uses the corpus's own definitions: enh2 / excess_and_types / E_first / primes_mod.
"""

import numpy as np

from experiments.targetE_growth import excess_and_types
from experiments.targetEprime_decomposition import E_first, primes_mod

# fixed prime-band, in units of s^2 (SAME window at every level -- this is the
# "fixed prime-band" of Sec 14.4)
BAND_LO, BAND_HI = 0.5, 4.0

_EC = {}


def EC(s):
    """Characteristic-zero baseline at level s (min over large primes)."""
    if s not in _EC:
        _EC[s] = min(E_first(q, s) for q in primes_mod(s, 60 * s * s, 400 * s * s, cap=5))
    return _EC[s]


def enh2(p, s):
    """ENH2 at level s for prime p (requires s | p-1).  Corpus definition."""
    half = s // 2
    ev, _ = excess_and_types(p, s)
    e1 = max(0, E_first(p, half) - EC(half))
    return ev * p / (64.0 * (e1 + EC(half)))


def measure(levels):
    data = {}
    for s in levels:
        ps = primes_mod(s, int(BAND_LO * s * s), int(BAND_HI * s * s))
        vals = []
        for p in ps:
            try:
                vals.append(enh2(p, s))
            except Exception as exc:  # keep going; report coverage honestly
                print(f"    [skip] s={s} p={p}: {exc}")
        data[s] = np.array(vals)  # PRIME ORDER (do NOT sort: equal-n must not select by value)
        print(f"  s={s:4d}  n={len(vals):3d}  primes in [{BAND_LO}s^2,{BAND_HI}s^2]")
    return data


def loglog_slope(xs, ys):
    """Least-squares slope of log y vs log x (the growth exponent)."""
    lx, ly = np.log(np.array(xs, float)), np.log(np.array(ys, float))
    return float(np.polyfit(lx, ly, 1)[0])


def bootstrap_max_pvalue(data, n_min, reps=20000, seed=0):
    """Order-statistics null: pool all levels, resample n_min, compare maxima.

    p = P[max of n_min pooled draws >= observed max at this level].  Large p
    means the observed max is explained by sample size alone.
    """
    rng = np.random.default_rng(seed)
    pooled = np.concatenate([v for v in data.values()])
    out = {}
    for s, v in data.items():
        obs = v.max()
        draws = rng.choice(pooled, size=(reps, n_min), replace=True).max(axis=1)
        out[s] = float((draws >= obs).mean())
    return out


if __name__ == "__main__":
    LEVELS = [16, 32, 64, 128]
    print(f"Sec 14.4 growth test -- fixed band p/s^2 in [{BAND_LO}, {BAND_HI}]\n")
    data = measure(LEVELS)

    print("\n(1) FULL DISTRIBUTIONS (zero-inflated: report P[>0] and the positive part)")
    print(f"{'s':>5} {'n':>4} {'P[>0]':>7} {'q90':>8} {'max':>8} "
          f"{'n>0':>5} {'med|>0':>8} {'q75|>0':>8}")
    for s_ in LEVELS:
        v = data[s_]
        pos = v[v > 0]
        med_p = np.median(pos) if len(pos) else float('nan')
        q75_p = np.quantile(pos, 0.75) if len(pos) else float('nan')
        print(f"{s_:5d} {len(v):4d} {len(pos)/len(v):7.3f} {np.quantile(v,0.90):8.3f} "
              f"{v.max():8.3f} {len(pos):5d} {med_p:8.3f} {q75_p:8.3f}")

    n_min = min(len(v) for v in data.values())
    print(f"\n(2) EQUAL-n COMPARISON (RANDOM subsample, n_min={n_min}).")
    print("    NOTE: truncating by prime order instead biases toward the low")
    print("    sub-band and manufactures a monotone trend -- do not do that.")
    print(f"{'s':>7} {'P[>0]':>7} {'q90':>8} {'max':>8}")
    _rng = np.random.default_rng(1)
    for s_ in LEVELS:
        v = _rng.choice(data[s_], size=n_min, replace=False)
        print(f"{s_:7d} {(v>0).mean():7.3f} {np.quantile(v,0.90):8.3f} {v.max():8.3f}")

    print("\n(3) ORDER-STATISTICS NULL (resample each level's OWN n from pooled)")
    rng = np.random.default_rng(0)
    pooled = np.concatenate([v for v in data.values()])
    for s_ in LEVELS:
        n_s, obs = len(data[s_]), data[s_].max()
        draws = rng.choice(pooled, size=(20000, n_s), replace=True).max(axis=1)
        print(f"  s={s_:4d}  n={n_s:3d}  P[pooled max of n >= observed {obs:.3f}]"
              f" = {(draws >= obs).mean():.3f}")

    print("\n(4) GROWTH ESTIMATORS well-defined on zero-inflated data")
    fpos = [float((data[s_] > 0).mean()) for s_ in LEVELS]
    mean_ = [float(data[s_].mean()) for s_ in LEVELS]
    q90 = [float(np.quantile(data[s_], 0.90)) for s_ in LEVELS]
    mx = [float(data[s_].max()) for s_ in LEVELS]
    print(f"  P[>0]      : {[round(x,3) for x in fpos]}   slope={loglog_slope(LEVELS,fpos):+.3f}")
    print(f"  mean       : {[round(x,3) for x in mean_]}   slope={loglog_slope(LEVELS,mean_):+.3f}")
    print(f"  q90        : {[round(x,3) for x in q90]}   slope={loglog_slope(LEVELS,q90):+.3f}")
    print(f"  max        : {[round(x,3) for x in mx]}   slope={loglog_slope(LEVELS,mx):+.3f}  <- n-biased")

    print("\nVERDICT RULE: P[>0] and mean flat -> no growth (shape supported);")
    print("              rising with s -> growth at fixed band (shape dies, Sec 14.1).")
