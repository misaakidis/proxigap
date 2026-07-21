"""Moment ladder, REPLICATED with a corrected null (generic stratum only).

gas_moment_ladder.py found ratio(r) = obs/null decreasing in r, but its null was
mis-specified: it assumed every mu_s-orbit on F_p^w has size s.  It does not.
For w = 2 the action is zeta*(z1,z2) = (zeta z1, zeta^2 z2), so

    z1 != 0            : trivial stabiliser -> orbit size s      [p(p-1)/s orbits]
    z1 = 0, z2 != 0    : stabiliser {+-1}   -> orbit size s/2    [2(p-1)/s orbits]
    z = 0              : stabiliser mu_s    -> orbit size 1      [1 orbit]

  total 1 + (p-1)(p+2)/s, which matches Burnside exactly.

Flattening these into uniform size-s orbits biased the null in the SAME direction
as the reported effect, so the earlier ratios were too low.

THE FIX: restrict to the GENERIC STRATUM z1 != 0, where orbits are exactly size s
and the null is exact.  Concretely:

  * observed:  sum over cells with z1 != 0 of C(k,r);
  * null:      throw N_gen/s subset-orbits uniformly into p(p-1)/s orbit-cells,
               each contributing 1 to each of the s cells of its target;
  * N_gen   =  #subsets A with p_1(A) != 0.

The degenerate strata are excluded rather than modelled: the condensate at z = 0
was already measured directly (X(z=0) = s/4, p-independent -- no null needed), and
the z1 = 0 stratum is a measure-zero sliver whose orbit size differs.

This is a genuine replication: same statistic, corrected null.  If ratio(r) still
decreases in r, the tail suppression survives the correction.  If it flattens to
~1, the effect was the null bias all along.
"""

import itertools
import math

import numpy as np
from collections import Counter, defaultdict
from sympy import primitive_root

RMAX, REPS = 5, 300


def observed(p, s, w, j):
    """Bucket histogram restricted to the generic stratum z1 != 0, plus N_gen."""
    g = primitive_root(p)
    zt = pow(g, (p - 1) // s, p)
    mu = [pow(zt, e, p) for e in range(s)]
    pw = [[pow(a, i, p) for i in range(1, w + 1)] for a in mu]
    b = defaultdict(int)
    for A in itertools.combinations(range(s), j):
        key = [0] * w
        for a in A:
            r = pw[a]
            for i in range(w):
                key[i] += r[i]
        b[tuple(x % p for x in key)] += 1
    gen = {k: v for k, v in b.items() if k[0] != 0}
    N_gen = sum(gen.values())
    n_gen_cells = p * (p - 1)          # cells with z1 != 0
    hist = Counter(gen.values())
    hist[0] = n_gen_cells - len(gen)
    return hist, N_gen, n_gen_cells


def null_dist(n_cells, N_gen, s, rng):
    """Exact on the generic stratum: orbits all have size s."""
    n_oc, n_ob = n_cells // s, N_gen // s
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
    print(f"moment ladder v2 -- GENERIC STRATUM ONLY (z1 != 0), null exact there\n")
    for s, w, j, ps in [(64, 2, 4, [193, 257, 449]),
                        (32, 2, 4, [97]),
                        (32, 2, 5, [97, 193])]:
        for p in ps:
            if p % s != 1:
                continue
            hist, N_gen, n_cells = observed(p, s, w, j)
            nulls = null_dist(n_cells, N_gen, s, rng)
            print(f"s={s} p={p} j={j}  N_gen={N_gen}  lam_gen={N_gen/n_cells:.2f}"
                  f"  maxbucket={max(hist)}")
            for r in range(2, RMAX + 1):
                obs = sum(math.comb(k, r) * c for k, c in hist.items() if k >= r)
                sim = nulls[r]
                mu_, sd = sim.mean(), sim.std()
                if mu_ <= 0 or sd <= 0:
                    continue
                print(f"    r={r}: obs={obs:12d} null={mu_:12.1f} +/-{sd:10.1f}"
                      f"  ratio={obs/mu_:6.4f}  dev={(obs-mu_)/sd:+6.2f}")
            print(flush=True)
    print("ratio still decreasing in r -> tail suppression survives the correction.")
    print("ratio ~ 1 and flat        -> the earlier effect was the null bias.")


if __name__ == "__main__":
    main()
