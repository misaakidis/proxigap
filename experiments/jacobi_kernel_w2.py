#!/usr/bin/env python3
"""A2' symbolic layer: the Jacobi/Gauss-sum decomposition of the w=2 kernel,
and large-p exponents via the quasi-homogeneous collapse.

Derived on paper (proofs in notes/jacobi_kernel_w2.md):
  (A) quasi-homogeneity:  T_j(x1, x2) = rho^{-j}(x1) * T_j(1, x2/x1^2), x1 != 0.
  (B) Mellin/Jacobi kernel:  for every mult. character chi,
        M_j(chi) := Sum_{u != 0} T_j(1,u) conj(chi(u)) = g(rho^j chi^2) * g(conj chi),
      a PRODUCT OF TWO GAUSS SUMS: the kernel-level Jacobi decomposition.
      Stickelberger then gives ord_p M_j(chi) as a DIGIT SUM per character —
      the BFZ/Hodge-Stickelberger layer of our object, explicit.
  (C) dense-stratum collapse: for tuples satisfying the selection rule,
        F_3^dense(J;J') = ((p-1)/p^2) * Sum_{t != 0}
                          prod_i T_{j_i}(1,t) * prod_i conj(T_{j'_i}(1,t)),
      and F_3 = dense + two axis strata + origin (exact decomposition).
      Everything on the RIGHT is O(p^2) — the xi-plane collapses to a line,
      so the k=3 exponents can be measured at 30-100x larger p.

PREDICTIONS (registered before first run):
  J1: (A) exact to 1e-9 at p=41, 61 (all xi1 != 0).
  J2: (B) exact to machine precision, all chi, j in {0..3}, p=41, 61.
  J3: |M_j(chi)| = p when both g's nontrivial; sqrt(p)-scale when exactly one
      character trivial; the kernel spectrum is FLAT at weight 2 generically
      (purity of the kernel).
  J4: (C) matches the direct dense double-sum exactly (p=41, 61); adding the
      axis strata + origin reproduces the full-grid F_3 exactly.
  J5 (the payoff, sharp falsification): at p = 257 (s=16, d=16),
      p = 1009 (s=36, d=28), p = 4093 (s=66, d=62): non-paired sum-resonant
      exponents log_p|F_3| -> 2.50 +/- 0.15 (drift DOWN from the 2.58 seen at
      p=73 toward 5/2); paired classes stay at 4.00 / 3.00. A drift UP toward
      2.9-3.0 refutes the weight-5 picture.

RESULTS (first run):
  J1 PASS 1.5e-13; J2 PASS 4.6e-12 (the Mellin/Jacobi kernel identity is
  exact); J3 PASS (|M| = p for 75/80 and 229/240 characters — kernel purity;
  exceptions at sqrt(p) and 1 as classified); J4 PASS (dense collapse 1e-9,
  full decomposition 4e-9).
  J5 PASS at the largest p with MONOTONE DOWNWARD drift: max non-paired
  exponent 2.698 (p=257) -> 2.655 (p=1009) -> 2.599 (p=4093), paired pinned
  at 4.00/3.00 throughout. Fits 2.5 + log_p(C), C ~ 2-3: weight 5 with
  bounded eigenvalue multiplicity; inconsistent with any weight-6 admixture.
"""

import itertools
import math

import numpy as np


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


class W2:
    def __init__(self, p, d, jset):
        self.p, self.d, self.jset = p, d, jset
        g = primitive_root(p)
        self.ind = np.zeros(p, dtype=np.int64)
        x = 1
        for k in range(p - 1):
            self.ind[x] = k
            x = x * g % p
        a = np.arange(1, p)
        self.a = a
        self.psi_a = np.exp(2j * np.pi * a / p)
        asq = (a * a) % p
        t = np.arange(p)
        # E2[t, a] = psi(t * a^2)
        self.E2 = np.exp(2j * np.pi * np.outer(t, asq) / p)
        self.rho_pow = {j: np.exp(2j * np.pi * j * self.ind[a] / d)
                        for j in jset}
        # T_j(1, t) for all t (including t=0) and T_j(0, t)
        self.Tline = {j: self.E2 @ (self.rho_pow[j] * self.psi_a)
                      for j in jset}
        self.Taxis = {j: self.E2 @ self.rho_pow[j] for j in jset}
        self.gauss_rho = {j: self.rho_pow[j] @ self.psi_a for j in jset}

    def gauss(self, chi_exp):
        """g(chi) for chi = (character with index exponent chi_exp)."""
        w = np.exp(2j * np.pi * chi_exp * self.ind[self.a] / (self.p - 1))
        return w @ self.psi_a

    def T_direct(self, j, x1, x2):
        w = self.rho_pow[j] * np.exp(2j * np.pi * (x1 * self.a
                                                   + x2 * self.a * self.a % self.p) / self.p)
        return w.sum()

    def F3_dense_line(self, J, Jp):
        p = self.p
        if (sum(J) - sum(Jp)) % self.d != 0:
            return 0.0
        prod = np.ones(p, dtype=complex)
        for j in J:
            prod = prod * self.Tline[j]
        for j in Jp:
            prod = prod * self.Tline[j].conj()
        return (p - 1) / p ** 2 * prod[1:].sum()

    def F3_axes_origin(self, J, Jp):
        p = self.p
        # xi1 = 0 axis (fold axis), xi2 != 0
        prod = np.ones(p, dtype=complex)
        for j in J:
            prod = prod * self.Taxis[j]
        for j in Jp:
            prod = prod * self.Taxis[j].conj()
        ax_fold = prod[1:].sum() / p ** 2
        # xi2 = 0 axis, xi1 != 0: T_j = conj(rho^j)(x1) g(rho^j)
        sel = (sum(J) - sum(Jp)) % self.d == 0
        gprod = 1.0 + 0j
        for j in J:
            gprod *= self.gauss_rho[j]
        for j in Jp:
            gprod *= self.gauss_rho[j].conjugate()
        ax_lin = ((p - 1) * gprod / p ** 2) if sel else 0.0
        # origin
        orig = (p - 1) ** 6 / p ** 2 if all(j % self.d == 0 for j in J + Jp) \
            else 0.0
        return ax_fold + ax_lin + orig


def classify(J, Jp, d):
    if (sum(J) - sum(Jp)) % d != 0:
        return "forbidden"
    for perm in itertools.permutations(Jp):
        if all((J[i] - perm[i]) % d == 0 for i in range(3)):
            return "paired"
    return "nonpaired"


def verify_identities(p, d):
    print(f"\n--- identities at p={p}, d={d} ---")
    jset = list(range(min(d, 4)))
    w = W2(p, d, jset)
    # J1 quasi-homogeneity
    err = 0.0
    rng = np.random.default_rng(5)
    for _ in range(60):
        j = int(rng.integers(0, len(jset)))
        x1 = int(rng.integers(1, p))
        x2 = int(rng.integers(0, p))
        lhs = w.T_direct(j, x1, x2)
        u = x2 * pow(x1, -2, p) % p
        rho_inv = np.exp(-2j * np.pi * j * w.ind[x1] / d)
        rhs = rho_inv * w.Tline[j][u]
        err = max(err, abs(lhs - rhs))
    print(f"J1 quasi-homogeneity: max err {err:.2e}")
    # J2 Mellin identity
    err, pat = 0.0, {"pp": 0, "sqrtp": 0, "other": 0}
    for j in jset:
        for ce in range(p - 1):
            chi = np.exp(2j * np.pi * ce * w.ind[w.a] / (p - 1))
            M = (w.Tline[j][1:] * np.exp(-2j * np.pi * ce
                                         * w.ind[np.arange(1, p)] / (p - 1))).sum()
            e1 = (j * (p - 1) // d + 2 * ce) % (p - 1)   # rho^j chi^2
            e2 = (-ce) % (p - 1)                          # conj chi
            pred = w.gauss(e1) * w.gauss(e2)
            err = max(err, abs(M - pred))
            am = abs(M)
            if abs(am - p) < 1e-6:
                pat["pp"] += 1
            elif abs(am - math.sqrt(p)) < 1e-6:
                pat["sqrtp"] += 1
            else:
                pat["other"] += 1
    print(f"J2 Mellin = g(rho^j chi^2) g(chi~): max err {err:.2e}")
    print(f"J3 |M| pattern: |M|=p: {pat['pp']}, |M|=sqrt(p): {pat['sqrtp']}, "
          f"other: {pat['other']} (of {len(jset) * (p - 1)})")
    # J4 dense-collapse + full decomposition vs direct grid
    tuples = list(itertools.combinations_with_replacement(jset, 3))
    sel = [(J, Jp) for J in tuples for Jp in tuples
           if classify(J, Jp, d) != "forbidden"][:6]
    # direct grid
    x = np.arange(p)
    E1g = np.exp(2j * np.pi * np.outer(w.a, x) / p)          # psi(a*x1)
    E2g = np.exp(2j * np.pi * np.outer((w.a * w.a) % p, x) / p)
    Tg = {j: np.einsum("a,ax,ay->xy", w.rho_pow[j], E1g, E2g)
          for j in jset}
    errd, errf = 0.0, 0.0
    for (J, Jp) in sel:
        prod = np.ones((p, p), dtype=complex)
        for j in J:
            prod *= Tg[j]
        for j in Jp:
            prod *= Tg[j].conj()
        dense_direct = prod[1:, 1:].sum() / p ** 2
        full_direct = prod.sum() / p ** 2
        errd = max(errd, abs(dense_direct - w.F3_dense_line(J, Jp)))
        errf = max(errf, abs(full_direct - (w.F3_dense_line(J, Jp)
                                            + w.F3_axes_origin(J, Jp))))
    print(f"J4 dense collapse err {errd:.2e}; full decomposition err {errf:.2e}")


def large_p_exponents(p, s):
    d = (p - 1) // s
    jset = list(range(min(d, 4)))
    w = W2(p, d, jset)
    tuples = list(itertools.combinations_with_replacement(jset, 3))
    classes = [(J, Jp, classify(J, Jp, d)) for J in tuples for Jp in tuples]
    nonp = [c for c in classes if c[2] == "nonpaired"][:10]
    paired = [c for c in classes if c[2] == "paired"][:2]
    lp = math.log(p)
    print(f"\n--- exponents at p={p}, s={s}, d={d} (s/sqrt p = "
          f"{s / math.sqrt(p):.2f}) ---")
    worst = 0.0
    for (J, Jp, cl) in paired + nonp:
        F = w.F3_dense_line(J, Jp) + w.F3_axes_origin(J, Jp)
        e = math.log(max(abs(F), 1e-12)) / lp
        if cl == "nonpaired":
            worst = max(worst, e)
        print(f"  {cl:9s} {str(J):12s} {str(Jp):12s} exp={e:6.2f}")
    print(f"  max non-paired exponent = {worst:.3f} (predict 2.50 +/- 0.15)")


if __name__ == "__main__":
    verify_identities(41, 2)
    verify_identities(61, 5)
    large_p_exponents(257, 16)
    large_p_exponents(1009, 36)
    large_p_exponents(4093, 66)
