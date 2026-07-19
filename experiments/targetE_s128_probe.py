"""Probe phi = 64: does the median law continue, and does the anomaly persist?

Two questions, following idea3_exceptional_endgame.md Sec 9:

  (1) MEDIAN LAW.  The norm distribution was found to depend only on phi(s), with
      median ~ 1.92^{phi(s)} across phi = 8, 16, 32.  Test at phi = 64 using the
      pair s = 128 and s = 192 (phi(128) = phi(192) = 64).  Prediction:
      median ~ 1.92^64 ~ 1.2e18, and the two must agree within ~10%.

  (2) DOES THE ANOMALY PERSIST?  The s=64 (phi=32) worst prime's invariant sits at
      3.7e-5 of the median, while s=16 (phi=8) and s=32 (phi=16) sit ABOVE it.
      idea3 Sec 9.4 records the phi=16 -> phi=32 crossover as unexplained, and the
      obvious risk is that "the anomaly" is really a property of the single point
      (s=64, p=7937) that this session has leaned on throughout.  If phi=64 shows
      the same signature, the crossover is real; if it does not, the s=64 result
      is isolated and much of the resonance reading is in doubt.

This is therefore a check on the session's own load-bearing data point.
"""

import numpy as np

from experiments.targetE_growth import excess_and_types, primes_window
from experiments.targetE_orbits import orbits
from experiments.targetE_median_sampled import sample_medians


def invariant_norm(la, lb, s):
    """|N(x)| = prod_{k coprime to s} |x(zeta^k)|, straight from exponents."""
    ks = np.array([k for k in range(1, s) if np.gcd(k, s) == 1], dtype=np.int64)
    w = np.exp(2j * np.pi * np.arange(s) / s)
    a = np.array(la) % s
    b = np.array(lb) % s
    val = w[(ks[:, None] * a[None, :]) % s].sum(axis=1) \
        - w[(ks[:, None] * b[None, :]) % s].sum(axis=1)
    m = np.abs(val)
    if np.any(m == 0):
        return 0.0
    return float(np.exp(np.log(m).sum()))


if __name__ == "__main__":
    print("(1) MEDIAN LAW at phi = 64")
    meds = {}
    for s in [128, 192]:
        logN = sample_medians(s, nsamp=60_000)
        med = float(np.exp(np.quantile(logN, 0.5)))
        meds[s] = med
        phi = int(sum(1 for k in range(1, s) if np.gcd(k, s) == 1))
        print(f"    s={s:>4} phi={phi:>3}  median={med:.4e}  "
              f"ln(med)/phi={np.log(med)/phi:.4f}", flush=True)
    print(f"    predicted 1.92^64 = {1.92**64:.3e}")
    if len(meds) == 2:
        a, b = meds[128], meds[192]
        print(f"    s=128 vs s=192 agreement: {abs(a-b)/max(a,b):.3f} relative")

    print("\n(2) DOES THE ANOMALY PERSIST AT phi = 64?")
    s = 128
    ps = primes_window(s, 0.5, 2.0)[:24]
    best, bp = -1, None
    for p in ps:
        e, _ = excess_and_types(p, s)
        if e > best:
            best, bp = e, p
    print(f"    worst prime in window: p={bp}, excess={best}", flush=True)

    obs = orbits(bp, s)
    free = [(la, lb) for (_, sz, w, la, lb) in obs if sz == s]
    print(f"    free collision orbits: {len(free)}")
    norms = sorted({invariant_norm(la, lb, s) for la, lb in free})
    med = meds[128]
    print(f"    median |N| at s=128: {med:.4e}")
    for N in norms[:8]:
        print(f"      |N(x)|={N:.4e}   obs/median = {N/med:.3e}")
    if norms:
        print(f"    MIN obs/median = {min(norms)/med:.3e}   "
              f"(compare s=64: 3.7e-5, s=32: 8.2, s=16: 55)")
