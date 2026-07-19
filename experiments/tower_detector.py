#!/usr/bin/env python3
"""Tower-recursive detector probe (iteration 4): depth-2 fold statistics, and
whether the quarter-sector dominance of iteration 3 survives into the
condensate regime.

Iteration 3 (fiber_word_visibility.py) showed: at n=24/F_577 (A=2.2, gas
regime) the argmax fiber sits at quarter/mixed z != 0 and depth-1 fold
statistics separate nothing. Two questions here, at n=24 with the SAME m=8 but
p=1249 (A = C(24,8)/p^2 = 0.47 — condensate side; v_2(p-1)=5):

PREDICTIONS (registered before first run):
  Z1: at p=1249 the argmax fiber REVERTS to z=(0,0) with X_0 = 15 + gas <= 2
      — quarter/mixed dominance was a gas-regime artifact; in the condensate
      regime the even sector rules (so depth-1 evenness suffices exactly where
      the detector is needed).
  Z2: the tower VARIANCE signature separates in both regimes: the even fiber
      word f_0 has (var_1, var_2) = (0, 0) EXACTLY at both primes; random and
      pencil words have var_1, var_2 >= 0.02.
  Z3: the quarter word f_q (z=(c,0)) has var_1 > 0 (not even) but partial
      depth-2 structure: its twice-folded word is -u^2 + t*u with
      t = gamma_2*(gamma_1*e_1 - e_2) — a 1-parameter family — so var_2 is
      below the generic var_2 by a factor >= 2.
  Z4: mean distances do NOT separate at n=24 (all ~0.6-0.7, known from
      iteration 3); the separating coordinates are variances + evenness.
"""

import itertools
import random
from collections import Counter

import numpy as np

rng = random.Random(59)


def primitive_root(p):
    fac, mm, q = [], p - 1, 2
    while q * q <= mm:
        if mm % q == 0:
            fac.append(q)
            while mm % q == 0:
                mm //= q
        q += 1
    if mm > 1:
        fac.append(mm)
    for gg in range(2, p):
        if all(pow(gg, (p - 1) // f, p) != 1 for f in fac):
            return gg


def lagrange_tensor(points, subsets, p):
    subs = list(subsets)
    T = np.zeros((len(subs), len(points), len(subs[0])), dtype=np.int64)
    for s_i, Ts in enumerate(subs):
        for j, tj in enumerate(Ts):
            den = 1
            for l in Ts:
                if l != tj:
                    den = den * (points[tj] - points[l]) % p
            den = pow(den, -1, p)
            for m_ in range(len(points)):
                num = 1
                for l in Ts:
                    if l != tj:
                        num = num * (points[m_] - points[l]) % p
                T[s_i, m_, j] = num * den % p
    return T, np.array(subs)


class Tower:
    """n=24, m=8, k=6: fold mu_24 ->(RS_3) mu_12 ->(RS_2) mu_6."""

    def __init__(self, p):
        self.p = p
        z = pow(primitive_root(p), (p - 1) // 24, p)
        assert pow(z, 12, p) == p - 1
        self.X = [pow(z, i, p) for i in range(24)]
        self.X1 = [pow(z, 2 * i, p) for i in range(12)]
        self.X2 = [pow(z, 4 * i, p) for i in range(6)]
        self.INV2 = pow(2, -1, p)
        self.E1, self.I1 = lagrange_tensor(
            self.X1, itertools.combinations(range(12), 3), p)
        self.E2, self.I2 = lagrange_tensor(
            self.X2, itertools.combinations(range(6), 2), p)
        self.PATHS = [(rng.randrange(p), rng.randrange(p)) for _ in range(14)]

    def fold(self, vals, points, gamma):
        p, h = self.p, len(vals) // 2
        return [((vals[j] + vals[j + h]) * self.INV2
                 + gamma * (vals[j] - vals[j + h]) * self.INV2
                 * pow(points[j], -1, p)) % p for j in range(h)]

    def dist(self, vals, E, I):
        fv = np.asarray(vals, dtype=np.int64)
        evals = np.einsum("smk,sk->sm", E, fv[I]) % self.p
        return len(vals) - (evals == fv).sum(axis=1).max()

    def tower_stats(self, f):
        d1s, d2s = [], []
        for g1, g2 in self.PATHS:
            v1 = self.fold(f, self.X, g1)
            d1s.append(self.dist(v1, self.E1, self.I1) / 12)
            v2 = self.fold(v1, self.X1, g2)
            d2s.append(self.dist(v2, self.E2, self.I2) / 6)
        even = all((f[j] - f[j + 12]) % self.p == 0 for j in range(12))
        return (np.mean(d1s), np.std(d1s), np.mean(d2s), np.std(d2s), even)

    def fiber_word(self, z1=0, z2=0):
        p = self.p
        e1 = z1 % p
        e2 = (z1 * z1 - z2) * self.INV2 % p
        return [(-(pow(a, 8, p) - e1 * pow(a, 7, p) + e2 * pow(a, 6, p))) % p
                for a in self.X]

    def pencil_word(self):
        p, n, k, t = self.p, 24, 6, 8
        common = rng.sample(range(n), k - 1)
        rest = [i for i in range(n) if i not in common]
        rng.shuffle(rest)
        f = [rng.randrange(p) for _ in range(n)]
        for li in range((n - (k - 1)) // 3):
            block = rest[li * 3:(li + 1) * 3]
            pts = {i: f[i] for i in common}
            pts[block[0]] = rng.randrange(p)
            Ts = sorted(pts)
            cw = [0] * n
            for tj in Ts:
                den = 1
                for l in Ts:
                    if l != tj:
                        den = den * (self.X[tj] - self.X[l]) % p
                coef = pts[tj] * pow(den, -1, p) % p
                for m_ in range(n):
                    num = 1
                    for l in Ts:
                        if l != tj:
                            num = num * (self.X[m_] - self.X[l]) % p
                    cw[m_] = (cw[m_] + coef * num) % p
            for i in block:
                f[i] = cw[i]
        return f


def census(tw):
    p, X = tw.p, tw.X
    X2 = [x * x % p for x in X]
    fib = Counter()
    for Ms in itertools.combinations(range(24), 8):
        fib[(sum(X[i] for i in Ms) % p, sum(X2[i] for i in Ms) % p)] += 1
    zmax, Xmax = max(fib.items(), key=lambda kv: kv[1])
    qmax = max(((z, c) for z, c in fib.items() if z[1] == 0 and z[0] != 0),
               key=lambda kv: kv[1])
    print(f"  census: X_(0,0)={fib[(0, 0)]}, argmax={Xmax} at z={zmax}, "
          f"best quarter-z fiber={qmax[1]} at {qmax[0]}, "
          f"A={735471 / p ** 2:.2f}")
    return fib, zmax, qmax[0]


def show(name, rows):
    r = np.array(rows, dtype=float)
    print(f"  {name:16s} D1={r[:, 0].mean():.3f} var1={r[:, 1].mean():.4f} | "
          f"D2={r[:, 2].mean():.3f} var2={r[:, 3].mean():.4f}"
          + ("  EVEN" if len(rows) == 1 and rows[0][4] else ""))


def run(p):
    print(f"\n=== n=24, m=8, k=6, p={p} (v2(p-1)={bin(p - 1)[::-1].index('1')},"
          f" A={735471 / p ** 2:.2f}) ===")
    tw = Tower(p)
    fib, zmax, zq = census(tw)
    show("fiber f0 (z=0)", [tw.tower_stats(tw.fiber_word())])
    show(f"quarter fq", [tw.tower_stats(tw.fiber_word(*zq))])
    if zmax not in ((0, 0), zq):
        show(f"argmax z={zmax}", [tw.tower_stats(tw.fiber_word(*zmax))])
    show("random", [tw.tower_stats([rng.randrange(p) for _ in range(24)])
                    for _ in range(40)])
    show("pencil", [tw.tower_stats(tw.pencil_word()) for _ in range(40)])


if __name__ == "__main__":
    run(577)
    run(1249)
