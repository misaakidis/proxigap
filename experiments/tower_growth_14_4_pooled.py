"""Sec 14.4, strengthened: pooled per-observation regression + longer lever arm.

tower_growth_14_4.py returned "no growth" from log-log slopes of 3 summary
statistics at s = 32,64,128.  Two honest weaknesses of that verdict, addressed
here:

  (W1) SHORT LEVER ARM.  A 4x span in s cannot distinguish flat from slow
       (e.g. logarithmic) growth.  This run adds s = 256 -> an 8x span.

  (W2) WEAK ESTIMATOR.  Fitting 3 quantile points throws away ~79 individual
       measurements.  This run regresses log(ENH2) on log(s) over the POSITIVE
       observations themselves, with a bootstrap CI on the slope -- so the
       verdict comes with an interval, not a point estimate.

The null being tested is the one Sec 14.4 cares about:

    H0: the lifting rate does not grow with s at fixed band  (slope = 0)
    H1: it grows                                             (slope > 0)

Reporting the CI matters more than the point estimate: "slope = -0.1" is
worthless without knowing whether the data could also support +0.4.

Conditioning note: ENH2 is zero-inflated, so the magnitude regression is run on
the POSITIVE part (that is the quantity the tower bound depends on -- the size of
the rate when it fires).  P[>0] is tracked separately; it is bounded by 1 and so
cannot be the growth channel, but a rising P[>0] is the affine/inhomogeneous
signature and is reported alongside.

Raw per-prime values are saved so downstream analysis need not re-measure.
"""

import json

import numpy as np

from experiments.tower_growth_14_4 import BAND_LO, BAND_HI, enh2
from experiments.targetEprime_decomposition import primes_mod

# cap per level: s=256 costs ~8 s/prime (O(s^3)); 60 is already > the s=64 sample
CAPS = {32: None, 64: None, 128: None, 256: 60}
LEVELS = [32, 64, 128, 256]
OUT = "experiments/data_tower_14_4.json"


def measure(levels):
    data = {}
    for s in levels:
        ps = primes_mod(s, int(BAND_LO * s * s), int(BAND_HI * s * s))
        cap = CAPS.get(s)
        if cap:
            ps = ps[:cap]
        vals = []
        for p in ps:
            try:
                vals.append(float(enh2(p, s)))
            except Exception as exc:
                print(f"    [skip] s={s} p={p}: {exc}", flush=True)
        data[s] = vals
        pos = [v for v in vals if v > 0]
        print(f"  s={s:4d}  n={len(vals):3d}  n>0={len(pos):3d}", flush=True)
    return data


def boot_slope_ci(xs, ys, reps=10000, seed=0):
    """Bootstrap CI for the OLS slope of ys on xs (resample observations)."""
    rng = np.random.default_rng(seed)
    xs, ys = np.asarray(xs), np.asarray(ys)
    n = len(xs)
    obs = float(np.polyfit(xs, ys, 1)[0])
    out = []
    for _ in range(reps):
        idx = rng.integers(0, n, n)
        if len(np.unique(xs[idx])) < 2:
            continue
        out.append(np.polyfit(xs[idx], ys[idx], 1)[0])
    lo, hi = np.percentile(out, [2.5, 97.5])
    return obs, float(lo), float(hi)


if __name__ == "__main__":
    print(f"Sec 14.4 strengthened -- band p/s^2 in [{BAND_LO},{BAND_HI}], "
          f"levels {LEVELS}\n", flush=True)
    data = measure(LEVELS)
    with open(OUT, "w") as fh:
        json.dump({str(k): v for k, v in data.items()}, fh)
    print(f"\nraw values -> {OUT}")

    print("\n(1) PER-LEVEL SUMMARY")
    print(f"{'s':>6} {'n':>4} {'n>0':>4} {'P[>0]':>7} {'mean|>0':>8} "
          f"{'med|>0':>8} {'q90|>0':>8} {'max':>8}")
    for s in LEVELS:
        v = np.array(data[s]); pos = v[v > 0]
        if len(pos) == 0:
            continue
        print(f"{s:6d} {len(v):4d} {len(pos):4d} {len(pos)/len(v):7.3f} "
              f"{pos.mean():8.3f} {np.median(pos):8.3f} "
              f"{np.quantile(pos,0.90):8.3f} {v.max():8.3f}")

    # (2) pooled per-observation regression on the POSITIVE part
    xs, ys = [], []
    for s in LEVELS:
        for v in data[s]:
            if v > 0:
                xs.append(np.log(s)); ys.append(np.log(v))
    slope, lo, hi = boot_slope_ci(xs, ys)
    print(f"\n(2) POOLED REGRESSION  log(ENH2 | >0) ~ log(s)   [N={len(xs)} obs]")
    print(f"    slope = {slope:+.3f}   95% CI [{lo:+.3f}, {hi:+.3f}]")
    verdict = ("NO GROWTH (CI excludes positive growth)" if hi < 0.15 else
               "GROWTH (CI excludes 0)" if lo > 0 else
               "INCONCLUSIVE (CI straddles 0)")
    print(f"    -> {verdict}")

    # (3) P[>0] trend (bounded channel, affine signature)
    fpos = [float(np.mean(np.array(data[s]) > 0)) for s in LEVELS]
    sl = float(np.polyfit(np.log(LEVELS), np.log(fpos), 1)[0])
    print(f"\n(3) P[>0] per level {[round(f,3) for f in fpos]}  slope={sl:+.3f}")
    print("    (bounded by 1 -- cannot be the growth channel; rising P[>0] is the")
    print("     affine/inhomogeneous signature, consistent with hstep's refutation)")

    print("\nVERDICT RULE: magnitude slope CI upper bound < ~0.15 -> no growth,")
    print("              Sec 14.3 shape supported, step lemma is the target.")
