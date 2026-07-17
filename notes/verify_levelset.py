"""Level-set attack on kappa < 9/20 (Lemma A.5.3.7 reduction + s=64 test).

Reduction: Off_orb := sum_{p>X} d(p)(d(p)-1)  <=  max_p d(p) * V(X),
           V(X) := sum_{p>X} (d(p)-1)_+   (coincidence-restricted first moment).
MRSS gives max d << s^{29/20+eps}; trivial V <= sum d <= 2 log2 s^3/log X
recovers Thm A.5.3.6 (kappa = 9/20) losslessly.  Any V << s^{3-delta}
gives kappa = 9/20 - delta.  Poisson predicts V ~ s^{3/5}/log s.

This script measures d(p) level sets, V, W, Off_orb at s = 16, 32, 64,
with the TZ split X = s^{12/5}.  Orbit generation is O(s^3 * phi(s))
via min-is-zero representatives (translations that matter send an
element to 0), so s = 64 runs in minutes.
"""
from __future__ import annotations

import math
import sys
import time
from collections import defaultdict
from itertools import combinations

import sympy as sp

x = sp.symbols("x")


def is_forced_weight4(e, s):
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (e[a] - e[b]) % s == s // 2 and (e[c] - e[d]) % s == s // 2:
            return True
    return False


def orbits(s):
    """Canonical Gamma-orbit representatives of non-forced weight-4 multisets."""
    units = [u for u in range(1, s, 2)]  # s = 2^v: units = odds
    reps = set()
    for a in range(s):
        for b in range(a, s):
            for c in range(b, s):
                e = (0, a, b, c)
                if is_forced_weight4(e, s):
                    continue
                best = None
                for u in units:
                    sc = [(u * t) % s for t in e]
                    for t in sc:
                        key = tuple(sorted((v - t) % s for v in sc))
                        if best is None or key < best:
                            best = key
                reps.add(best)
    return sorted(reps)


def analyze(s):
    t0 = time.time()
    X = float(s) ** (12 / 5)
    phi = sp.cyclotomic_poly(s, x)
    reps = orbits(s)
    by_orb = {}
    for e in reps:
        N = abs(int(sp.resultant(phi, sum(x**k for k in e))))
        if N != 0:
            by_orb[e] = N
    print(f"s={s}: X_TZ={X:.0f}  orbits={len(by_orb)}  "
          f"(gen+norms {time.time()-t0:.0f}s)")

    # incidence p -> {orbit: valuation}, p == 1 mod s
    inc = defaultdict(dict)
    for e, N in by_orb.items():
        for p, v in sp.factorint(N).items():
            if p % s == 1:
                inc[p][e] = v

    for label, sel in (("p<=X", lambda p: p <= X), ("p> X", lambda p: p > X)):
        ps = {p: o for p, o in inc.items() if sel(p)}
        ds = sorted((len(o) for o in ps.values()), reverse=True)
        S1 = sum(ds)
        S2 = sum(d * d for d in ds)
        V = sum(d - 1 for d in ds if d >= 2)
        W = sum(d for d in ds if d >= 2)
        Off = sum(d * (d - 1) for d in ds)
        prof = {j: sum(1 for d in ds if d >= j) for j in range(1, 7)}
        dmax = ds[0] if ds else 0
        print(f"  [{label}] #primes={len(ds)} sum_d={S1} sum_d2={S2} "
              f"max_d={dmax} V={V} W={W} Off_orb={Off}")
        print(f"          profile N(D)={prof}  top={ds[:10]}")
        if ds:
            cheb = dmax * S1
            triv_V = 2 * math.log(2) * s**3 / math.log(X)
            print(f"          Chebyshev max*sum={cheb} (Off/cheb={Off/cheb:.3f}); "
                  f"trivial V-bound 2ln2*s^3/lnX={triv_V:.0f} "
                  f"(V/trivial={V/triv_V:.2e})")

    # detailed coincidences above X + pair gcd mass
    mass = 0.0
    coinc = [(p, o) for p, o in inc.items() if p > X and len(o) >= 2]
    for p, o in sorted(coinc):
        for (e1, v1), (e2, v2) in combinations(o.items(), 2):
            mass += min(v1, v2) * math.log(p)
        print(f"  COINCIDENCE p={p} d={len(o)} orbits="
              f"{[(e, by_orb[e]) for e in o]}")
    print(f"  pair gcd mass sum log D_(>X) = {mass:.1f}   "
          f"[total {time.time()-t0:.0f}s]")
    sys.stdout.flush()


if __name__ == "__main__":
    for s in [int(a) for a in sys.argv[1:]] or [16, 32, 64]:
        analyze(s)
