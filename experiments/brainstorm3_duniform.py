#!/usr/bin/env python3
"""Brainstorm round 3 checks: is the proof kit d-UNIFORM, does the all-odd
sector reduce, and how much cross-class cancellation does (V) still need?

Three hunches from staring at the proven kit (see brainstorm note):
 (H1) The d=4 tools never used d=4 — Weil/Deligne on the FIXED matching
      varieties is uniform in the ORDER of the twist characters. So
      per-class bounds should hold with the same O(1) constants at d=28, 62.
 (H2) The all-odd classes (not covered by the T_0-expansion kit) reduce via
      the conjugation relation T_{d-j}(t) = rho^j(-1) conj(T_j(-t)) — the
      missing classes are mixed moments of T_j at +-t, still fixed-variety.
 (H3) Per-class O(p^{5/2}) with absolute constants is NOT enough for (V):
      summing d^5 allowed classes gives O(p^{5/2}/d) ~ p^2 at d ~ sqrt(p),
      vs truth R_3 ~ D_3 ~ p^{3/2}. (V) needs a SECOND layer: sqrt-type
      cancellation ACROSS classes — measure how much is actually there.

PREDICTIONS (registered before first run):
  X1: T_3(t) = rho(-1) conj(T_1(-t)) exact (d=4), and generally
      T_{d-j}(t) = rho^j(-1) conj(T_j(-t)) at d=8 (p=41).
  X2: all-odd non-paired class (1,1,3) vs (3,3,3) at d=4:
      |F3|/p^{5/2} <= 1.5 across p in {29, 53, 101, 229, 449}.
  X3: at p=1009 (d=28) and p=4093 (d=62), over 300 sampled random allowed
      non-paired generic tuples: max |F3|/p^{5/2} <= 3.5 (same O(1) as the
      j<4 classes), mean <= 0.5.
  X4: cross-class cancellation is REAL and near-sqrt: the no-cancellation
      estimate (mean|F3| * allowed-fraction) overshoots the actual
      non-paired contribution to R_3 by a factor >= d^{0.3}; equivalently
      |sum of sampled F3| / sum|F3| <= 0.2.
"""

import itertools
import math
import random

import numpy as np

rng = random.Random(97)


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


class Fam:
    def __init__(self, p, d):
        self.p, self.d = p, d
        assert (p - 1) % d == 0
        g = primitive_root(p)
        self.ind = np.zeros(p, dtype=np.int64)
        x = 1
        for k in range(p - 1):
            self.ind[x] = k
            x = x * g % p
        a = np.arange(1, p)
        self.psi_a = np.exp(2j * np.pi * a / p)
        t = np.arange(p)
        self.E2 = np.exp(2j * np.pi * np.outer(t, (a * a) % p) / p)
        self.rho_pow = {}
        self.Tline = {}
        self.a = a

    def T(self, j):
        j %= self.d
        if j not in self.Tline:
            w = np.exp(2j * np.pi * j * self.ind[self.a] / self.d)
            self.Tline[j] = self.E2 @ (w * self.psi_a)
        return self.Tline[j]

    def F3_dense(self, J, Jp):
        p = self.p
        if (sum(J) - sum(Jp)) % self.d != 0:
            return 0.0
        prod = np.ones(p, dtype=complex)
        for j in J:
            prod = prod * self.T(j)
        for j in Jp:
            prod = prod * self.T(j).conj()
        return (p - 1) / p ** 2 * prod[1:].sum()


def x1():
    ok = True
    for (p, d) in [(29, 4), (53, 4), (41, 8)]:
        F = Fam(p, d)
        for j in range(1, d):
            lhs = F.T(d - j)
            sgn = np.exp(2j * np.pi * j * F.ind[p - 1] / d)  # rho^j(-1)
            rhs = sgn * F.T(j)[(-np.arange(p)) % p].conj()
            if not np.allclose(lhs, rhs, atol=1e-8):
                ok = False
    print(f"X1 conjugation T_(d-j)(t) = rho^j(-1) conj(T_j(-t)): "
          f"{'PASS' if ok else 'FAIL'}")


def x2():
    print("X2 all-odd class (1,1,3) vs (3,3,3), d=4:")
    for p in (29, 53, 101, 229, 449):
        F = Fam(p, 4)
        v = F.F3_dense((1, 1, 3), (3, 3, 3))
        print(f"   p={p:4d}: |F3|/p^2.5 = {abs(v)/p**2.5:.3f}")


def classify(J, Jp, d):
    if (sum(J) - sum(Jp)) % d != 0:
        return "forbidden"
    for perm in itertools.permutations(Jp):
        if all((J[i] - perm[i]) % d == 0 for i in range(3)):
            return "paired"
    return "nonpaired"


def x3_x4(p, s, nsamp=300):
    d = (p - 1) // s
    F = Fam(p, d)
    vals = []
    while len(vals) < nsamp:
        J = tuple(rng.randrange(d) for _ in range(3))
        rem = (sum(J)) % d
        Jp = [rng.randrange(d) for _ in range(2)]
        j3 = (rem - sum(Jp)) % d
        Jp = tuple(Jp + [j3])
        if classify(J, Jp, d) != "nonpaired":
            continue
        vals.append(F.F3_dense(J, Jp))
    va = np.array(vals)
    mx, mean = np.abs(va).max() / p ** 2.5, np.abs(va).mean() / p ** 2.5
    coh = abs(va.sum()) / np.abs(va).sum()
    # actual R_3 vs diagonal/annealed
    x = np.arange(p)
    mu = sorted({pow(primitive_root(p), d * i, p) for i in range(s)})
    A1 = np.exp(2j * np.pi * np.outer(np.array(mu), x) / p)
    A2 = np.exp(2j * np.pi * np.outer(np.array([m * m % p for m in mu]), x) / p)
    P = A1.T @ A2
    R3 = (np.abs(P) ** 6).sum() / p ** 2
    D3 = 6 * s ** 3  # leading diagonal
    N3 = s ** 6 / p ** 2
    # no-cancellation estimate of the non-paired contribution:
    # (#allowed nonpaired ~ d^5) * mean|F3| / d^6
    est = mean * p ** 2.5 / d
    actual_np = max(R3 - (D3 + N3), 1e-9)
    print(f"X3/X4 p={p}, s={s}, d={d}: max|F3|/p^2.5={mx:.3f} "
          f"mean={mean:.3f} | coherence |sum|/sum|.|={coh:.3f}")
    print(f"      R_3={R3:.4g} vs D_3+N_3={D3 + N3:.4g} "
          f"(ratio {R3/(D3+N3):.2f}); no-cancel np estimate={est:.4g}, "
          f"actual np residual={actual_np:.4g} "
          f"-> cross-class suppression factor {est/actual_np:.1f} "
          f"(d^0.3={d**0.3:.1f}, sqrt(d)={math.sqrt(d):.1f})")


if __name__ == "__main__":
    x1()
    x2()
    x3_x4(1009, 36)
    x3_x4(4093, 66, nsamp=200)
