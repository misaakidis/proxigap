#!/usr/bin/env python3
"""
Diagnostics for the excess variance:
 (A) NARROW density window -- the dyadic ensemble [n^2,4n^2] has an intrinsic
     relvar_density = 0.75 from the annealed n^6/p^2 trend alone; narrowing to [n^2,2n^2]
     drops that floor to 0.167, isolating the ARITHMETIC fluctuation.
 (B) ORBIT-COUNT model -- accidents come in scaling orbits.  If Exc = s * K with K = #accident
     orbits ~ Poisson(L), then relvar(Exc) = relvar(K) = 1/L.  So the variance question reduces
     to whether the mean orbit count L grows with v.  We measure L, relvar(K), and compare.
"""
import sys, math, time, itertools
from collections import defaultdict
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from excess_measure_fit import R3_excess, primes_in, subgroup   # noqa: E402
from excess_variance import describe                              # noqa: E402


def orbit_count(n, p):
    """(#carrying buckets, #distinct carrying multisets, excess) for one prime."""
    mu = subgroup(n, p)
    buckets = defaultdict(set)
    counts = defaultdict(lambda: defaultdict(int))
    for f in itertools.product(range(n), repeat=3):
        s = (int(mu[f[0]])+int(mu[f[1]])+int(mu[f[2]])) % p
        q = (int(mu[f[0]])**2+int(mu[f[1]])**2+int(mu[f[2]])**2) % p
        ms = tuple(sorted(f))
        buckets[(s, q)].add(ms)
        counts[(s, q)][ms] += 1
    ncar = 0; nmult = 0; exc = 0
    for key, mss in buckets.items():
        if len(mss) < 2:
            continue
        ncar += 1; nmult += len(mss)
        cl = counts[key]
        tot = sum(cl.values()); ssq = sum(c*c for c in cl.values())
        exc += tot*tot - ssq
    return ncar, nmult, exc


def main():
    print("="*104)
    print("(A) WINDOW DEPENDENCE of relvar  (density floor: [n^2,4n^2]->0.75, [n^2,2n^2]->0.167)")
    print("="*104)
    print(f"  {'v':>2} {'n':>4} | {'window [1,4]':>28} | {'window [1,2]':>28}")
    print(f"  {'':>2} {'':>4} | {'#p':>4} {'mean':>10} {'relvar':>7} {'hit':>4} | "
          f"{'#p':>4} {'mean':>10} {'relvar':>7} {'hit':>4}")
    for v in range(5, 9):
        n = 1 << v
        row = []
        for (lo, hi) in ((1, 4), (1, 2)):
            ps = primes_in(n, 200, lo, hi)
            vals = np.array([R3_excess(n, p) for p in ps], dtype=float)
            d = describe(vals, nboot=400)
            row.append((len(ps), d['mean'], d['relvar'], d['hit']))
        print(f"  {v:>2} {n:>4} | {row[0][0]:>4} {row[0][1]:>10.1f} {row[0][2]:>7.3f} {row[0][3]:>4.2f} | "
              f"{row[1][0]:>4} {row[1][1]:>10.1f} {row[1][2]:>7.3f} {row[1][3]:>4.2f}")
        sys.stdout.flush()

    print()
    print("="*104)
    print("(B) ORBIT-COUNT MODEL:  Exc = (orbit size) x K,  K = #carrying buckets; predict relvar(Exc)~1/E[K]")
    print("="*104)
    print(f"  {'v':>2} {'n':>4} {'#p':>4} {'E[K]':>8} {'relvar(K)':>10} {'1/E[K]':>8} "
          f"{'relvar(Exc)':>11} {'E[Exc]/E[K]':>12}")
    for v in range(4, 8):
        n = 1 << v
        ps = primes_in(n, 40 if v < 7 else 25)
        Ks = []; Es = []
        for p in ps:
            ncar, nmult, exc = orbit_count(n, p)
            Ks.append(ncar); Es.append(exc)
        Ks = np.array(Ks, float); Es = np.array(Es, float)
        dK = describe(Ks, nboot=400); dE = describe(Es, nboot=400)
        print(f"  {v:>2} {n:>4} {len(ps):>4} {dK['mean']:>8.2f} {dK['relvar']:>10.3f} "
              f"{1/dK['mean'] if dK['mean']>0 else float('nan'):>8.3f} {dE['relvar']:>11.3f} "
              f"{dE['mean']/dK['mean'] if dK['mean']>0 else float('nan'):>12.1f}")
        sys.stdout.flush()
    print()
    print("  If relvar(Exc) ~ relvar(K) and E[K] does NOT grow, the excess is a sum of O(1) events")
    print("  => relative fluctuations of order 1 that do NOT self-average.")


if __name__ == "__main__":
    main()


# ---------------- (C) Small-sample downward bias of relvar (the v=9 control) ----------------
def subsample_bias(vs=(6, 7, 8), frac=0.18, ndraw=4000, seed=0, thresh=1.218):
    """For v with FULL coverage: true relvar, then repeatedly subsample to `frac` coverage.
    Heavy tails => sample variance is biased DOWN, so a low relvar at thin coverage is expected
    even with no change in the underlying distribution.  Reports P(sub <= thresh)."""
    rng = np.random.default_rng(seed)
    print(f"  {'v':>2} {'#full':>6} {'relvar(full)':>12} {'k':>4} {'median(sub)':>12} "
          f"{'5-95%':>20} {'P(sub<=%.2f)'%thresh:>14} {'max/mean':>9}")
    for v in vs:
        n = 1 << v
        ps = primes_in(n, 10**9)
        ex = np.array([R3_excess(n, p) for p in ps], float)
        full = ex.var(ddof=1)/ex.mean()**2
        k = max(5, int(round(frac*len(ps))))
        subs = []
        for _ in range(ndraw):
            s = ex[rng.choice(len(ex), k, replace=False)]
            if s.mean() > 0:
                subs.append(s.var(ddof=1)/s.mean()**2)
        subs = np.array(subs)
        print(f"  {v:>2} {len(ps):>6} {full:>12.3f} {k:>4} {np.median(subs):>12.3f} "
              f"[{np.percentile(subs,5):>7.3f},{np.percentile(subs,95):>8.3f}] "
              f"{(subs<=thresh).mean():>14.3f} {ex.max()/ex.mean():>9.2f}")
        sys.stdout.flush()


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "bias":
    print("CONTROL: small-sample downward bias of relvar at v=9 coverage (18%)")
    subsample_bias()
