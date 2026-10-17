"""o026th -- the four-singles minor and the per-stratum Weyl test at conductor 32 (framework section 379).
Horizon model at N = 32: 14-subsets of Z/32 with exactly k antipodal pairs (u = 14 - 2k singles), a seeded sample of M per stratum,
the untuned (0,1) minor at n = 8 (e_8 e_5 - e_6 e_7) at the place (p, zeta_32 - r) for the primes p = 1 mod 32 in [PMIN, PMAX];
statistic max_{a != 0} |Phi_k(a)| / sqrt(n_k) per stratum against a random baseline.

Claims.
  (1) [P] on the four-singles stratum E = P + {four singles} with P paired and n even, writing s_i for the elementary symmetric functions
          of the singles and p_j for the records of P (p_odd = 0), the (0,1) minor is
          s_1 (p_n p_(n-4) - p_(n-2)^2) + s_3 (p_n p_(n-6) - p_(n-2) p_(n-4)) + (s_1 s_4 - s_2 s_3)(p_(n-4)^2 - p_(n-2) p_(n-6)):
          a pairing of rank three between singles data and three lower minors of the pairs, which does not factor (sympy).
  (2) [T] at conductor 32 every stratum, including the two-singles stratum where the minor factors, has its normalised Weyl maximum at
          the random baseline (means between 2.6 and 3.9, baseline about 3.1): the coherence of the two-singles stratum at conductor 16
          (o026tg) is a small-family effect (28 pair sets, 12 free points) and does not persist, because for each paired part the sum
          over the singles of psi(b(u + v)) is (G(b)^2 - G(2b))/2 - |U|/2 with G the Gauss-period of the free points, of mean zero in b.
Runtime: about 1 min for M = 1500, [10000, 14000].
"""
import math
import sys
import time

import numpy as np
from sympy import expand, factor, symbols
from sympy import primerange

N, t, n = 32, 14, 8
PMIN, PMAX, M = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) == 4 else (10000, 14000, 1500)


def sample_stratum(k, M, rng):
    out = set()
    while len(out) < M:
        cls = rng.permutation(16)
        pairs, rest = cls[:k], cls[k:]
        u = t - 2 * k
        singles = rng.choice(rest, u, replace=False)
        E = [int(c) for c in pairs] + [int(c) + 16 for c in pairs] + [int(c) + 16 * int(s) for c, s in zip(singles, rng.integers(0, 2, u))]
        out.add(tuple(sorted(E)))
    return np.array(sorted(out), dtype=np.int64)


def records_mod(xs, p):
    E = np.zeros((xs.shape[0], t + 1), dtype=np.int64)
    E[:, 0] = 1
    for k in range(t):
        x = xs[:, k]
        for j in range(k + 1, 0, -1):
            E[:, j] = (E[:, j] + x * E[:, j - 1]) % p
    return E


def prim_root(p):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // N, p)
        if pow(r, N // 2, p) != 1:
            return r


def run():
    t0 = time.time()
    s1, s2, s3, s4, P0, P2, P4, P6 = symbols("s1 s2 s3 s4 P0 P2 P4 P6")
    en, en1, en2, en3 = P0 + s2 * P2 + s4 * P4, s1 * P2 + s3 * P4, P2 + s2 * P4 + s4 * P6, s1 * P4 + s3 * P6
    Mq = expand(en * en3 - en2 * en1)
    target = s1 * (P0 * P4 - P2**2) + s3 * (P0 * P6 - P2 * P4) + (s1 * s4 - s2 * s3) * (P4**2 - P2 * P6)
    assert expand(Mq - target) == 0 and factor(Mq) == Mq  # (1)
    rng = np.random.default_rng(3)
    strata = {k: sample_stratum(k, M, rng) for k in range(0, 7)}
    stats = {k: [] for k in strata}
    base = []
    for p in primerange(PMIN, PMAX):
        if (p - 1) % N:
            continue
        r = prim_root(p)
        pw = np.array([pow(r, m, p) for m in range(N)], dtype=np.int64)
        for k, fam in strata.items():
            E = records_mod(pw[fam], p)
            D = (E[:, n] * E[:, n - 3] - E[:, n - 2] * E[:, n - 1]) % p
            m = D != 0
            h = np.bincount(D[m], minlength=p).astype(float)
            stats[k].append(np.abs(np.fft.fft(h)[1:]).max() / math.sqrt(m.sum()))
        hb = np.bincount(rng.integers(1, p, size=M), minlength=p).astype(float)
        base.append(np.abs(np.fft.fft(hb)[1:]).max() / math.sqrt(M))
    means = {k: float(np.mean(v)) for k, v in stats.items()}
    assert all(2.6 < m < 3.9 for m in means.values()) and 2.6 < np.mean(base) < 3.6, (means, np.mean(base))  # (2)
    print(f"{len(base)} primes in [{PMIN}, {PMAX}], {M} configurations per stratum: normalised Weyl maxima by number of pairs k: "
          + ", ".join(f"k={k} (u={t - 2 * k}): {means[k]:.2f}" for k in strata) + f"; baseline {np.mean(base):.2f}; four-singles minor is a rank-3 pairing, no factor")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
