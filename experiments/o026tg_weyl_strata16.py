"""o026tg -- Weyl sums of the minor over the slice, by stratum, at conductor 16 (framework section 378).
Horizon model of o026tf: all 8008 six-subsets E of Z/16, the untuned (0,1) monomial pencil's minor D(E) = e_4 e_1 - e_2 e_3 at the place
(p, zeta_16 - r) for every prime p = 1 mod 16 in [PMIN, PMAX]; Phi_k(a) = sum over the configurations of stratum k (k antipodal pairs) with
D != 0 of psi(a D(E)); the statistic is max_{a != 0} |Phi_k(a)| / sqrt(n_k), against a random baseline (uniform values, same size).

Claims.
  (1) [P] on the two-singles stratum E = P + {u, v} with P paired (even locator) and n even, the (0,1) minor factors as
          (u + v) (p_n p_(n-4) - p_(n-2)^2), the singles entering only through u + v and the pairs through their own rung-two minor one level
          down; at (N, t) = (16, 6) this is -(u + v)(c^2 - cd + d^2)(c^2 + cd + d^2) (sympy), so D takes at most 304 distinct values on the 1680
          configurations of the stratum, and the stratum has no exact zero (1 + w + w^2 = 0 needs a cube root of unity).
  (2) [T] over the primes of the range the normalised Weyl maxima are: stratum 0 (pair-free) and stratum 1 (one pair) at the random
          baseline (means below 4.5, maxima below 6.5, baseline mean about 3.1), stratum 2 structured (mean above 10): the only structured
          bias of the minor's phase is on the stratum where the minor factors, and the generic strata show square-root cancellation at every
          frequency.  (Scratch weyl.py at conductor 32 on 4000 random 14-subsets, 85 primes in [10^4, 2.2 10^4]: max-normalised Weyl sum
          mean 3.09, maximum 3.84, exact zeros 0: thermal.)
Runtime: about 2 min for [10000, 20000].
"""
import itertools
import math
import sys
import time

import numpy as np
from sympy import Poly, expand, factor, symbols
from sympy import primerange

N, t = 16, 6
n = t // 2 + 1
PMIN, PMAX = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (10000, 20000)
FAM = np.array(list(itertools.combinations(range(N), t)), dtype=np.int64)
PAIRS = np.array([sum(((m + 8) % 16) in E for m in E) // 2 for E in FAM])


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
    X, u, v, c, d = symbols("X u v c d")
    L = (1 - c**2 * X**2) * (1 - d**2 * X**2) * (1 + u * X) * (1 + v * X)
    e = Poly(expand(L), X).all_coeffs()[::-1] + [0] * 4
    D = expand(e[4] * e[1] - e[2] * e[3])
    assert expand(D + (u + v) * (c**2 - c * d + d**2) * (c**2 + c * d + d**2)) == 0  # (1)
    rng = np.random.default_rng(9)
    stats = {0: [], 1: [], 2: [], "base": []}
    distinct2 = set()
    for p in primerange(PMIN, PMAX):
        if (p - 1) % N:
            continue
        r = prim_root(p)
        pw = np.array([pow(r, m, p) for m in range(N)], dtype=np.int64)
        E = records_mod(pw[FAM], p)
        Dv = (E[:, n] * E[:, n - 3] - E[:, n - 2] * E[:, n - 1]) % p
        assert not np.any(Dv[PAIRS == 2] == 0)  # (1): no exact zero on the two-singles stratum
        distinct2.add(len(set(Dv[PAIRS == 2].tolist())))
        for k in (0, 1, 2):
            m = (PAIRS == k) & (Dv != 0)
            h = np.bincount(Dv[m], minlength=p).astype(float)
            stats[k].append(np.abs(np.fft.fft(h)[1:]).max() / math.sqrt(m.sum()))
        m = Dv != 0
        hb = np.bincount(rng.integers(1, p, size=int(m.sum())), minlength=p).astype(float)
        stats["base"].append(np.abs(np.fft.fft(hb)[1:]).max() / math.sqrt(m.sum()))
    S = {k: np.array(v) for k, v in stats.items()}
    assert max(distinct2) == 304 and min(distinct2) >= 280, distinct2  # (1): 304 over Q(zeta), fewer at primes with coincidences
    assert S[0].mean() < 4.5 and S[1].mean() < 4.5 and S[0].max() < 6.5 and S[1].max() < 6.5 and S[2].mean() > 10 and 2.5 < S["base"].mean() < 3.6  # (2)
    print(f"{len(S[0])} primes in [{PMIN}, {PMAX}]: max-normalised Weyl sums (mean / max): stratum 0 {S[0].mean():.2f}/{S[0].max():.2f}, "
          f"stratum 1 {S[1].mean():.2f}/{S[1].max():.2f}, stratum 2 {S[2].mean():.2f}/{S[2].max():.2f}, random baseline {S['base'].mean():.2f}/{S['base'].max():.2f}; "
          f"two-singles minor factors as -(u+v)(c^2-cd+d^2)(c^2+cd+d^2), 304 distinct values")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
