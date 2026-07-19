"""Is the phi=16 -> phi=32 crossover structural, or just log-normal spread?

DEFLATIONARY HYPOTHESIS.  ln|N(x)| = sum over phi(s) conjugates of ln|x(zeta^k)|,
so it is a sum of ~phi weakly-dependent terms: approximately normal with
sigma ~ sqrt(phi).  Then a FIXED percentile maps to obs/median = exp(z * sigma),
which falls dramatically as phi grows purely from the widening spread:

    phi= 8, sigma~2.8:  3rd percentile  ->  obs/median ~ 6e-3
    phi=32, sigma~5.5:  3rd percentile  ->  obs/median ~ 4e-5
    phi=64, sigma~7.8:  3rd percentile  ->  obs/median ~ 6e-7

On top of that, the number of collision orbits at the worst prime grows with s
(2, 4, 34, 16 at s = 16, 32, 64, 128), and the minimum of k draws sits near the
1/(k+1) quantile -- so more orbits reach further into the lower tail.

TEST.  For each s, locate the observed minimum collision-invariant norm as a
PERCENTILE of the sampled norm distribution, and compare with the percentile the
minimum of k independent draws would be expected to occupy, 1/(k+1).

  * percentiles roughly matching 1/(k+1)  =>  the crossover is ORDER STATISTICS
    plus widening spread, and the "resonance / anomalously small norm" reading of
    Secs 8-11 is deflated;
  * observed percentiles far BELOW 1/(k+1)  =>  genuine structure survives.
"""

import numpy as np

from experiments.targetE_median_sampled import sample_medians

# observed minimum collision-invariant norms at each level's worst prime,
# and the number of free collision orbits there (targetEprime.md, idea3 Sec 10)
OBS = {
    16:  (1.0784e4, 2),
    32:  (2.95424e5, 4),
    64:  (1.5874e4, 34),      # min of the 2^k p family
    128: (3.0379e12, 16),
}

if __name__ == "__main__":
    print(f"{'s':>5}{'phi':>5}{'k orbits':>10}{'obs min |N|':>14}{'median':>12}"
          f"{'obs/median':>12}{'obs pctile':>12}{'1/(k+1)':>10}{'verdict':>12}")
    for s, (obs, k) in OBS.items():
        logN = sample_medians(s, nsamp=120_000, seed=1)
        med = float(np.exp(np.quantile(logN, 0.5)))
        pct = float((logN < np.log(obs)).mean())
        expect = 1.0 / (k + 1)
        phi = int(sum(1 for j in range(1, s) if np.gcd(j, s) == 1))
        # "structural" if the observed percentile is far below what k draws explain
        verdict = "order-stat" if pct >= expect / 3 else "STRUCTURAL"
        print(f"{s:>5}{phi:>5}{k:>10}{obs:>14.3e}{med:>12.3e}"
              f"{obs/med:>12.3e}{pct:>12.4f}{expect:>10.4f}{verdict:>12}")

    print("\n  sigma of ln|N| (the spread that drives the ratio):")
    for s in OBS:
        logN = sample_medians(s, nsamp=120_000, seed=1)
        phi = int(sum(1 for j in range(1, s) if np.gcd(j, s) == 1))
        print(f"    s={s:>4} phi={phi:>3}  sd(ln|N|)={logN.std():.2f}  "
              f"sd/sqrt(phi)={logN.std()/np.sqrt(phi):.3f}")
