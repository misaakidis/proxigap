"""Rate-1/2 toy through the rung lens (first prize-shape experiment).

n=16, m=8 (rate 1/2 -- the deployed KoalaBear shape), a in {10,11,12}
(annealed C(16,a)/p^{a-8} crosses 1 near a=10 at p~100). Word classes:
fiber r=f(x^4) (even, r_o=0), even-random, pure random. Decompose by the
Rung Theorem: even sector (odd coeffs zero) <-> level-8 census at
(8, m0=4, ceil(a/2)); mixed sector S-histogram.

PREDICTIONS (recorded before first run):
  P1: rung identity exact everywhere (theorem).
  P2: at rate 1/2 the degree bound on S is vacuous (deg P ~ 2*(m0-1)+1=7
      vs h=8 points) -- S can reach ~7-8; the question is whether the
      fiber class still shows a sub-degree ceiling as it did at low rate.
  P3: subcritical (a=12): survivors condensate-only; quotient-core
      counts (rs-mca: binom(n/M-1, k/M) at M|k) set the fiber-word
      plateau rather than annealed.
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from itertools import combinations

import numpy as np
import sympy as sp

sys.path.insert(0, 'notes')
from verify_rung32 import build_domain, interp_coeffs

N = 16
M = 8   # rate 1/2


def lam_set(r, D, p, m, a):
    out = set()
    for S in combinations(range(len(D)), a):
        xs = [D[i] for i in S[:m]]
        ys = [int(r[i]) for i in S[:m]]
        c = interp_coeffs(xs, ys, p, m)
        ok = True
        for i in S[m:]:
            v = 0
            for cf in reversed(c):
                v = (v * D[i] + cf) % p
            if v != int(r[i]):
                ok = False
                break
        if ok:
            out.add(c)
    return out


def analyze(p, a, nwords=60):
    rng = np.random.default_rng(23)
    D = build_domain(p, N)
    idx = {x: i for i, x in enumerate(D)}
    neg = [idx[(p - x) % p] for x in D]
    Dh = sorted({x * x % p for x in D})
    inv2 = pow(2, p - 2, p)

    def classes():
        out = {"random": [], "even_rand": [], "fiber_x4": []}
        for _ in range(nwords):
            out["random"].append(rng.integers(0, p, N))
            r = np.full(N, -1, dtype=np.int64)
            for i in range(N):
                if r[i] == -1:
                    v = int(rng.integers(0, p))
                    r[i] = v
                    r[neg[i]] = v
            out["even_rand"].append(r)
            f, r2 = {}, np.zeros(N, dtype=np.int64)
            for i, x in enumerate(D):
                key = pow(x, 4, p)
                f.setdefault(key, int(rng.integers(0, p)))
                r2[i] = f[key]
            out["fiber_x4"].append(r2)
        return out

    print(f"p={p} n={N} m={M} a={a}  annealed={float(sp.binomial(N,a))/p**(a-M):.3g}")
    for name, ws in classes().items():
        sizes, mixed_tot, smax, shist = [], 0, 0, Counter()
        for r in ws:
            L = lam_set(r, D, p, M, a)
            sizes.append(len(L))
            # rung decomposition
            re, ro = {}, {}
            for y in Dh:
                x = next(x for x in D if x * x % p == y)
                i, j = idx[x], idx[(p - x) % p]
                re[y] = (int(r[i]) + int(r[j])) * inv2 % p
                ro[y] = (int(r[i]) - int(r[j])) * inv2 % p * pow(x, p - 2, p) % p
            for c in L:
                q0 = c[0::2]
                q1 = c[1::2]
                two = Sc = 0
                for y in Dh:
                    A = (sum(cf * pow(y, e, p) for e, cf in enumerate(q0)) - re[y]) % p
                    B = (sum(cf * pow(y, e, p) for e, cf in enumerate(q1)) - ro[y]) % p
                    if A == 0 and B == 0:
                        two += 2
                    elif (A * A - y * B * B) % p == 0 and (A or B):
                        Sc += 1
                direct = sum(1 for i, x in enumerate(D)
                             if sum(cf * pow(x, e, p) for e, cf in enumerate(c)) % p
                             == int(r[i]) % p)
                assert two + Sc == direct, "rung identity FAIL"
                if Sc > 0:
                    mixed_tot += 1
                    shist[Sc] += 1
                    smax = max(smax, Sc)
        print(f"  {name:9s}: mean|L|={np.mean(sizes):8.2f} max|L|={max(sizes):5d} "
              f"S>0 members={mixed_tot} maxS={smax} S-hist={dict(sorted(shist.items()))}")
        sys.stdout.flush()


if __name__ == "__main__":
    for a in [int(x) for x in sys.argv[1:]] or [10, 11, 12]:
        for p in (97, 193):
            analyze(p, a)
