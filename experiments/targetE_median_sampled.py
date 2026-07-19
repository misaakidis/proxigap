"""Measured medians of |N(x)| at any s -- no cyclotomic reduction, no extrapolation.

targetE_s32_probe.py enumerated the whole family at s=32 (only feasible because
s = 2^v gives Phi_s = t^{s/2}+1 and the family is exactly {|c|_1 <= 6}).  That
does not generalise: for s = 48, Phi_48 = t^16 - t^8 + 1 and the reduction is not
a sign flip, so the coefficient-vector description fails.

But the norm never needed the polynomial at all:

    |N(x)| = prod_{k coprime to s} |x(zeta^k)|,
    x(zeta^k) = sum_j zeta^{k a_j} - sum_j zeta^{k b_j},

which is computable straight from the EXPONENTS for any s.  So sample (A,B)
uniformly from mu_s^3 x mu_s^3 -- the natural measure, since the invariants arise
from (A,B) pairs with exactly that multiplicity -- and take the median.

This does two things:
  * answers s = 48.  NOTE phi(48) = 16 = phi(32), so s=48 does NOT interpolate the
    degree gap to s=64 (phi=32); it tests whether the median is governed by s or
    by phi(s), which is a different and also useful question;
  * gives a MEASURED median at s = 64, replacing the two-point extrapolation whose
    provisional status was flagged in idea3_exceptional_endgame.md Sec 8.5.

Validated against the exact enumeration: s=32 median must come out at 3.06e5.
"""

import numpy as np


def coprimes(s):
    return np.array([k for k in range(1, s) if np.gcd(k, s) == 1], dtype=np.int64)


def sample_medians(s, nsamp=200_000, seed=0, batch=20_000):
    rng = np.random.default_rng(seed)
    ks = coprimes(s)
    w = np.exp(2j * np.pi * np.arange(s) / s)      # zeta^0..zeta^{s-1}
    out = []
    done = 0
    while done < nsamp:
        n = min(batch, nsamp - done)
        A = rng.integers(0, s, size=(n, 3))
        B = rng.integers(0, s, size=(n, 3))
        # exponents k*a mod s -> shape (n, len(ks), 3)
        ea = (ks[None, :, None] * A[:, None, :]) % s
        eb = (ks[None, :, None] * B[:, None, :]) % s
        val = w[ea].sum(axis=2) - w[eb].sum(axis=2)   # (n, len(ks))
        mod = np.abs(val)
        # log-sum for numerical range, then exponentiate the median only
        with np.errstate(divide='ignore'):
            logN = np.log(mod).sum(axis=1)
        out.append(logN)
        done += n
    logN = np.concatenate(out)
    logN = logN[np.isfinite(logN)]                   # drop x = 0 exactly
    return logN


if __name__ == "__main__":
    print(f"{'s':>5}{'phi(s)':>8}{'samples':>10}{'median |N|':>14}"
          f"{'q25':>14}{'q75':>14}{'frac |N|=0':>12}")
    for s in [16, 32, 48, 64, 96]:
        logN = sample_medians(s)
        med = np.exp(np.quantile(logN, 0.5))
        q25 = np.exp(np.quantile(logN, 0.25))
        q75 = np.exp(np.quantile(logN, 0.75))
        phi = int(sum(1 for k in range(1, s) if np.gcd(k, s) == 1))
        print(f"{s:>5}{phi:>8}{len(logN):>10}{med:>14.3e}{q25:>14.3e}"
              f"{q75:>14.3e}{1 - len(logN)/200000:>12.4f}", flush=True)

    print("\n  validation: the s=32 median must match the exact enumeration, 3.062e5")
    print("  observed resonance norms: s=16 1.08e4, s=32 2.95e5, s=64 3.17e4")
