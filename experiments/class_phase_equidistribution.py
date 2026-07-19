#!/usr/bin/env python3
"""Layer-2 probe: are the class phases equidistributed, and are they
Gauss-sum-shaped?  (brainstorm3_two_layers.md SS5 item 3)

Layer 2 of (V, k=3) needs sqrt-cancellation of Sum_{(J,J')} F_3(J;J') over
the twist coset.  Two mechanisms would deliver it:
  (a) UNIFORMITY: the phases theta(J,J') = arg F_3 equidistribute on the
      circle as the tuple varies (random-phase; enough, unstructured);
  (b) GAUSS SHAPE: theta follows an explicit Gauss-monomial law
      theta ~ arg[ prod_i g(rho^{j_i}) * conj(prod_i g(rho^{j'_i})) ] + const,
      in which case Layer 2 REDUCES to equidistribution of Gauss-sum angle
      patterns over the coset — a classical topic (Katz; Kummer-problem
      lineage), i.e. potentially provable with known technology.
The rank-one classes' proofs give (b) exactly for their leading terms; the
question is whether (b) persists for generic tuples.

PREDICTIONS (registered before first run):
  P1 (uniformity): over N = 400 random allowed non-paired tuples at
      (p,d) = (1009,28) and (4093,62), the circular Fourier coefficients
      c_m = |mean e^{i m theta}| satisfy c_m <= 2.5/sqrt(N) for m = 1..4
      (no macroscopic common direction at any low harmonic).
  P2 (Gauss shape, the interesting one): the residual concentration
      K = |mean e^{i(theta - theta_cand)}| with theta_cand =
      arg[prod g(rho^{j_i}) conj(prod g(rho^{j'_i}))] satisfies K >= 0.35
      (strong correlation) OR <= 0.15 (refuted); registered as a two-sided
      decision, no middle claim.
  P3 (shift covariance): for tuple pairs related by J -> J + e_slot (one
      slot +1, J' likewise to keep the selection rule), the phase
      INCREMENTS concentrate around the Gauss-angle increment
      arg g(rho^{j+1}) - arg g(rho^j): concentration >= 0.35 if P2 holds.
"""

import cmath
import itertools
import math
import random

import numpy as np

rng = random.Random(211)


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
        g = primitive_root(p)
        self.ind = np.zeros(p, dtype=np.int64)
        x = 1
        for k in range(p - 1):
            self.ind[x] = k
            x = x * g % p
        a = np.arange(1, p)
        self.a = a
        self.psi_a = np.exp(2j * np.pi * a / p)
        t = np.arange(p)
        self.E2 = np.exp(2j * np.pi * np.outer(t, (a * a) % p) / p)
        self.Tline = {}
        self.gauss = {}

    def T(self, j):
        j %= self.d
        if j not in self.Tline:
            w = np.exp(2j * np.pi * j * self.ind[self.a] / self.d)
            self.Tline[j] = self.E2 @ (w * self.psi_a)
        return self.Tline[j]

    def g_rho(self, j):
        j %= self.d
        if j not in self.gauss:
            w = np.exp(2j * np.pi * j * self.ind[self.a] / self.d)
            self.gauss[j] = (w * self.psi_a).sum()
        return self.gauss[j]

    def F3(self, J, Jp):
        p = self.p
        prod = np.ones(p, dtype=complex)
        for j in J:
            prod = prod * self.T(j)
        for j in Jp:
            prod = prod * self.T(j).conj()
        return (p - 1) / p ** 2 * prod[1:].sum()


def classify(J, Jp, d):
    if (sum(J) - sum(Jp)) % d != 0:
        return "forbidden"
    for perm in itertools.permutations(Jp):
        if all((J[i] - perm[i]) % d == 0 for i in range(3)):
            return "paired"
    return "nonpaired"


def sample_tuples(d, n):
    out = []
    while len(out) < n:
        J = tuple(rng.randrange(d) for _ in range(3))
        Jp = [rng.randrange(d) for _ in range(2)]
        Jp = tuple(Jp + [(sum(J) - sum(Jp)) % d])
        if classify(J, Jp, d) == "nonpaired":
            out.append((J, Jp))
    return out


def run(p, s, n=400):
    d = (p - 1) // s
    F = Fam(p, d)
    tuples = sample_tuples(d, n)
    vals = np.array([F.F3(J, Jp) for (J, Jp) in tuples])
    th = np.angle(vals)
    print(f"\n=== p={p}, d={d}, N={n} ===")
    # P1 uniformity harmonics
    for m in range(1, 5):
        cm = abs(np.exp(1j * m * th).mean())
        flag = "PASS" if cm <= 2.5 / math.sqrt(n) else "FAIL"
        print(f"P1 |c_{m}| = {cm:.4f}  (2.5/sqrt(N) = {2.5/math.sqrt(n):.4f}) {flag}")
    # P2 Gauss-shape residual concentration
    cand = np.array([
        cmath.phase(np.prod([F.g_rho(j) for j in J])
                    * np.conj(np.prod([F.g_rho(j) for j in Jp])))
        for (J, Jp) in tuples])
    for name, tc in [("cand", cand), ("-cand", -cand)]:
        K = abs(np.exp(1j * (th - tc)).mean())
        print(f"P2 residual concentration vs {name}: K = {K:.4f}")
    # P3 shift covariance
    incs, gincs = [], []
    for (J, Jp) in tuples[:150]:
        slot = rng.randrange(3)
        J2 = list(J); J2[slot] = (J2[slot] + 1) % d
        Jp2 = list(Jp); Jp2[0] = (Jp2[0] + 1) % d
        if classify(tuple(J2), tuple(Jp2), d) != "nonpaired":
            continue
        v1 = F.F3(J, Jp)
        v2 = F.F3(tuple(J2), tuple(Jp2))
        if abs(v1) < 1e-6 or abs(v2) < 1e-6:
            continue
        incs.append(cmath.phase(v2 / v1))
        gincs.append(cmath.phase(
            F.g_rho(J2[slot]) / F.g_rho(J[slot])
            * np.conj(F.g_rho(Jp2[0]) / F.g_rho(Jp[0]))))
    incs, gincs = np.array(incs), np.array(gincs)
    K3 = abs(np.exp(1j * (incs - gincs)).mean())
    K3raw = abs(np.exp(1j * incs).mean())
    print(f"P3 shift-increment concentration: vs Gauss increment K = {K3:.4f}"
          f"  (raw increments K = {K3raw:.4f}, n = {len(incs)})")


if __name__ == "__main__":
    run(1009, 36)
    run(4093, 66, n=300)

# RESULTS (first run, both domains):
#   P1 PASS all harmonics m=1..4 (|c_m| = 0.017-0.096 vs band 0.125/0.144):
#     the class phases are EQUIDISTRIBUTED — Layer 2's random-phase input is
#     measured-true at both d=28 and d=62.
#   P2 REFUTED (per the registered two-sided decision): K = 0.046/0.105 vs
#     cand, 0.020 vs -cand — all <= 0.15. The phases are NOT Gauss-monomial-
#     shaped; the rank-one classes' explicit leading phases are the
#     exception, not the rule.
#   P3 consistent: no shift covariance (K = 0.06-0.09 ~ 1/sqrt(n)).
# CONSEQUENCE: no reduction of Layer 2 to classical Gauss-angle
# equidistribution via a monomial law. Layer 2 is genuine mixing — the
# outreach ask stays "quantitative C&E / Mellin equidistribution over a
# coset, jointly in six slots", with these histograms as its evidence.
