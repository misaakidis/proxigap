"""The distribution of K -- the inhomogeneous coefficient the Lean lemma consumes.

notes/tower_induction_lemma.md Sec 10 refuted uniform C <= 1 and showed that ENH2's
apparent closeness to 1 was an artifact of LUMPING the two channels: the true
homogeneous coefficient Cexc = ev*p/(64*excess_1) is 3-30.  The defensible shape is
therefore

    excess_v  <=  (64/p) * excess_1(s/2)  +  K * (64/p) * E_C(s/2)

i.e. C = 1 on the homogeneous channel and everything else absorbed into K.  That is
exactly what Proxigap.tower_excess_affine_log consumes, so K's boundedness is now
the live question.  Observed at worst primes: K ~ 20 (s=64), ~14 (s=256).

    K(p,s) := excess_v(p,s) * p / ( 64 * E_C(s/2) )

DISCIPLINE (every point below was learned the hard way in this project):
 * MATCHED bands across levels -- unmatched windows once made a cross-s comparison
   meaningless (Sec 8.2).
 * NO STRIDING.  Striding s=256 to 60 of 68 primes understated the max by 25%
   because it skipped p=65537 (Sec 10.3).  Use every prime in the band.
 * Running max in SEEDED RANDOM ORDER, so it measures sampling depth rather than
   drift in p/s^2.  A plateau is NOT a ceiling -- it has broken three times here.
 * Report the DISTRIBUTION (quantiles), the fraction with excess = 0, and the
   fraction of K below candidate thresholds -- not just the max.
"""

import numpy as np

from experiments.targetE_growth import excess_and_types
from experiments.targetEprime_decomposition import E_first, primes_mod
from experiments.tower_lifting_enhancement import char0_E

_EC = {}


def EC(s):
    if s not in _EC:
        _EC[s] = char0_E(s)
    return _EC[s]


def sample_K(s, lo, hi):
    """K over every prime in the matched band [lo*s^2, hi*s^2]."""
    half = s // 2
    ec = EC(half)
    ps = primes_mod(s, int(lo * s * s), int(hi * s * s))
    Ks, zeros = [], 0
    for p in ps:
        ev, _ = excess_and_types(p, s)
        if ev == 0:
            zeros += 1
        Ks.append(ev * p / (64.0 * ec))
    return np.array(Ks), zeros, ps


def report(s, lo, hi, seed=0):
    K, zeros, ps = sample_K(s, lo, hi)
    n = len(K)
    if n == 0:
        print(f"{s:>5}  (no primes in band)")
        return
    q = lambda t: float(np.quantile(K, t))
    rng = np.random.default_rng(seed)
    order = rng.permutation(n)
    run, m = [], 0.0
    for idx in order:
        m = max(m, K[idx])
        run.append(m)
    pts = [1, 5, 10, 20, 40, 80, n]
    cells = ", ".join(f"n={k}:{run[min(k, n) - 1]:.1f}" for k in pts if k <= n)
    print(f"{s:>5}{n:>5}{zeros / n:>7.2f}{q(0.5):>8.2f}{q(0.75):>8.2f}"
          f"{q(0.9):>8.2f}{q(0.99):>9.2f}{K.mean():>8.2f}{K.max():>9.2f}"
          f"   {cells}", flush=True)


if __name__ == "__main__":
    for lo, hi, levels, tag in [
        (0.5, 2.0, [16, 32, 64, 128], "PRIZE band [0.5, 2]s^2"),
        (0.5, 16.0, [16, 32, 64], "WIDE band [0.5, 16]s^2"),
    ]:
        print(f"=== {tag} ===")
        print(f"{'s':>5}{'#p':>5}{'exc=0':>7}{'med':>8}{'q75':>8}{'q90':>8}"
              f"{'q99':>9}{'mean':>8}{'max':>9}   running max (random order)")
        for s in levels:
            report(s, lo, hi)
        print()
