"""Moment ladder r = 2..5 for the gas fibers, against a simulated orbit-level null.

Follows ec70b90, which found the fiber distribution UNDER-dispersed at r=2,3
(obs/null 0.97, 0.92 at s=64; 0.93, 0.82 at s=32) and noted that the suppression
appeared to GROW with moment order -- on two points, which is not a trend.

This extends to r = 2,3,4,5 across more primes and two subset sizes, and builds
the null by SIMULATION from the start (the analytic error bars in this session
were wrong twice; the simulated one was not).

NULL.  mu_s acts on subsets and on fibers (Rigidity.fiber_card_twist), so X is
constant on orbits.  The null therefore throws C(s,j)/s orbit-balls into p^w/s
orbit-cells, with the total FIXED (multinomial, hence already slightly
under-dispersed relative to Poisson -- the comparison is conservative).  Each
orbit-cell stands for s real cells holding the same count, so

    sum_cells C(k,r)  =  s * sum_orbits C(m,r).

CONFIGS are chosen so lambda = C(s,j)/p^w is big enough for high-order buckets to
exist at all; large p kills the tail and makes r=4,5 vacuous.

READ: ratio(r) = obs/null.  If ratio DECREASES with r, tail suppression grows
with moment order -- the direction wanted for an l-infinity bound on (K).  If
ratio is flat in r, the distribution is uniformly slightly-under-dispersed and
says nothing extra about the tail.
"""

import itertools
import math

import numpy as np
from collections import Counter, defaultdict
from sympy import primitive_root

RMAX = 5
REPS = 300


def bucket_hist(p, s, w, j):
    g = primitive_root(p)
    z = pow(g, (p - 1) // s, p)
    mu = [pow(z, e, p) for e in range(s)]
    pw = [[pow(a, i, p) for i in range(1, w + 1)] for a in mu]
    b = defaultdict(int)
    for A in itertools.combinations(range(s), j):
        key = [0] * w
        for a in A:
            r = pw[a]
            for i in range(w):
                key[i] += r[i]
        b[tuple(x % p for x in key)] += 1
    cells = p ** w
    hist = Counter(b.values())
    hist[0] = cells - len(b)
    return hist, cells


def falling_sum(hist, r):
    return sum(math.comb(k, r) * c for k, c in hist.items() if k >= r)


def null_dist(cells, N, s, rng):
    n_oc, n_ob = cells // s, N // s
    out = {r: [] for r in range(2, RMAX + 1)}
    for _ in range(REPS):
        m = np.bincount(rng.integers(0, n_oc, n_ob), minlength=n_oc).astype(float)
        for r in range(2, RMAX + 1):
            t = np.ones_like(m)
            for i in range(r):
                t *= (m - i)
            out[r].append(s * t.sum() / math.factorial(r))
    return {r: np.array(v) for r, v in out.items()}


def main():
    rng = np.random.default_rng(0)
    configs = [(64, 2, 4, [193, 257, 449]),
               (32, 2, 4, [97]),
               (32, 2, 5, [97, 193])]
    print(f"moment ladder r=2..{RMAX}; null = simulated orbit-level multinomial "
          f"({REPS} reps)\n")
    for s, w, j, ps in configs:
        for p in ps:
            if p % s != 1:
                continue
            hist, cells = bucket_hist(p, s, w, j)
            N = math.comb(s, j)
            lam = N / cells
            nulls = null_dist(cells, N, s, rng)
            print(f"s={s} p={p} j={j}  lambda={lam:.2f}  maxbucket={max(hist)}")
            for r in range(2, RMAX + 1):
                obs = falling_sum(hist, r)
                sim = nulls[r]
                mu_, sd = sim.mean(), sim.std()
                if mu_ <= 0 or sd <= 0:
                    continue
                print(f"    r={r}: obs={obs:12d} null={mu_:12.1f} +/-{sd:10.1f}"
                      f"  ratio={obs/mu_:6.4f}  dev={(obs-mu_)/sd:+6.2f}")
            print(flush=True)
    print("ratio DECREASING in r -> tail suppressed more than variance.")
    print("ratio FLAT in r       -> uniform mild under-dispersion, nothing about the tail.")


if __name__ == "__main__":
    main()
