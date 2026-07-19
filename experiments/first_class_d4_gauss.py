#!/usr/bin/env python3
"""First-provable-class, route 2: exact Gauss algebra via duplication.

FC2 of first_class_d4.py REFUTED the pointwise-Salie route (T_2(1,t) is not
angle-quantized).  Route 2 works at the SPECTRUM level, where everything is
classical: for d=4, eta = rho^2 the quadratic character, p = 1 mod 4,

  Stage 1 (Hasse-Davenport duplication):  g(chi^2) = chi(4) g(chi) g(chi eta) / g(eta)
  Stage 2 (rank-one kernel):  M_0(chi) = g(chi^2) g(conj chi)
           = (p / g_eta) * chi(-4) * g(chi eta)          for chi != trivial
     — the j=0 kernel spectrum is a SINGLE Gauss sum: rank one.
  Stage 3 (Jacobi line-collapse):  with A[chi] := chi(-4) g(chi eta),
     (A * A)[c] = (p-1) chi_c(-2) g(chi_c) + E_2[c],  |E_2| = O(p)
     (the la-sum of J(la eta, chi la~ eta) collapses to the single point
      x = 1/2 of the Jacobi integrand; E_2 = the <= 3 exceptional la).
  Stage 4 (rank-one triple):  (A * A * A)[c] = (p-1)^2 eta(3) chi_c(-4/3)
     g(chi_c eta) + E_3[c] — so C3_{(0,0,0)} is rank one up to explicit
     lower-order terms.
  Stage 5 (the reduction): S = <C3_000, C3_022> then Plancherels back to ONE
     t-line sum against the rank-one function  t -> eta(-4t) psi(-1/(4t)),
     which PAIRS with the closed form of conj(T_0) — the -1/(4t) phases
     cancel exactly — leaving explicit Gauss monomials + sums needing only
     trivial bounds.  This stage verifies the reduction numerically.

PREDICTIONS (registered before first run):
  GA1: duplication exact (up to the chi(4)-vs-conj orientation, resolved at
       p=29 and then FIXED for all p), 1e-9.
  GA2: M_0 rank-one form exact for all chi != 1, all p tested.
  GA3: (A*A)[c] - (p-1) chi_c(-2) g(chi_c) has magnitude <= C*p (not p^{1.5})
       for all c, i.e. the line-collapse main term is correct and the
       remainder is one order down.
  GA4: (A*A*A)[c] - (p-1)^2 eta(3) chi_c(-4/3) g(chi_c eta) has magnitude
       <= C p^2 for all c (main term correct, remainder one order down).
  GA5: |<rank-one part, C3_022>| captures S_class to within a factor 2 at
       every p (the (1-p) delta corrections and E-terms are subdominant),
       and the reduced t-line expression equals it to 1e-6 relative.
"""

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


class GaussAlg:
    def __init__(self, p):
        assert p % 4 == 1
        self.p, self.n = p, p - 1
        g = primitive_root(p)
        self.ind = np.zeros(p, dtype=np.int64)
        x = 1
        for k in range(self.n):
            self.ind[x] = k
            x = x * g % p
        a = np.arange(1, p)
        psi_a = np.exp(2j * np.pi * a / p)
        # G[e] = g(chi_e), chi_e(g^m) = exp(2 pi i e m / n)
        F = np.fft.fft(np.exp(2j * np.pi * np.array(
            [pow(g, m, p) for m in range(self.n)]) / p))
        self.G = np.empty(self.n, dtype=complex)
        self.G[0] = F[0]
        self.G[1:] = F[:0:-1]
        self.e_eta = self.n // 2
        self.e_rho = self.n // 4
        self.g_eta = self.G[self.e_eta]
        self.a = a
        self.psi_a = psi_a

    def chi(self, e, v):
        """chi_e(v) for v in F_p^x."""
        return np.exp(2j * np.pi * e * self.ind[v % self.p] / self.n)

    def M(self, j):
        k = np.arange(self.n)
        return self.G[(j * self.e_rho * 2 // 2 + 2 * k) % self.n] \
            * self.G[(-k) % self.n] if False else \
            self.G[(j * self.n // 4 + 2 * k) % self.n] * self.G[(-k) % self.n]

    def conv(self, *arrs):
        f = np.ones(self.n, dtype=complex)
        for u in arrs:
            f = f * np.fft.fft(u)
        return np.fft.ifft(f)


def run(p):
    print(f"\n=== p={p} ===")
    W = GaussAlg(p)
    n, G, e_eta = W.n, W.G, W.e_eta
    k = np.arange(n)

    # GA1: duplication, both orientations
    for sgn, name in [(1, "chi(4)"), (-1, "chi(4)^-1")]:
        pred = np.array([W.chi(sgn * e, 4) for e in k]) \
            * G[k] * G[(k + e_eta) % n] / W.g_eta
        err = np.abs(G[(2 * k) % n][1:] - pred[1:]).max()  # skip chi trivial?
        # exclude e where chi^2 trivial (e = 0, n/2)
        mask = (k != 0) & (k != e_eta)
        err = np.abs(G[(2 * k) % n][mask] - pred[mask]).max()
        print(f"GA1 duplication with {name}: max err {err:.2e}")

    # choose the passing orientation automatically
    for sgn in (1, -1):
        pred = np.array([W.chi(sgn * e, 4) for e in k]) \
            * G[k] * G[(k + e_eta) % n] / W.g_eta
        mask = (k != 0) & (k != e_eta)
        if np.abs(G[(2 * k) % n][mask] - pred[mask]).max() < 1e-6:
            dup_sgn = sgn
            break
    else:
        print("  duplication failed both ways — abort")
        return

    # GA2: rank-one M_0
    M0 = W.M(0)
    A = np.array([W.chi(dup_sgn * e, (-4) % p) for e in k]) * G[(k + e_eta) % n]
    pred = (p / W.g_eta) * A
    mask = k != 0
    err = np.abs(M0[mask] - pred[mask]).max()
    print(f"GA2 M_0 = (p/g_eta) chi(-4)^({dup_sgn}) g(chi eta): "
          f"max err {err:.2e}  (M_0(1) = {M0[0]:.3f})")
    # exact M0 = rank-one + delta correction
    delta0 = np.zeros(n, dtype=complex)
    delta0[0] = M0[0] - pred[0]
    M0_exact_err = np.abs(M0 - (pred + delta0)).max()
    print(f"    exact decomposition M_0 = rank1 + delta: err {M0_exact_err:.2e}")

    # GA3: A*A line collapse
    AA = W.conv(A, A)
    main2 = (n) * np.array([W.chi(dup_sgn * c, (-2) % p) for c in k]) * G[k]
    r2 = AA - main2
    print(f"GA3 A*A: max|main| {np.abs(main2).max():.3g}, "
          f"max|remainder| {np.abs(r2).max():.3g} "
          f"(p^1={p:.3g}, p^1.5={p**1.5:.3g})")

    # GA4: A*A*A
    AAA = W.conv(A, A, A)
    inv3 = pow(3, -1, p)
    u3 = (-4 * inv3) % p
    eta3 = W.chi(e_eta, 3)
    main3 = n ** 2 * eta3 * np.array([W.chi(dup_sgn * c, u3) for c in k]) \
        * G[(k + e_eta) % n]
    r3 = AAA - main3
    print(f"GA4 A*A*A: max|main| {np.abs(main3).max():.3g}, "
          f"max|remainder| {np.abs(r3).max():.3g} (p^2={p**2:.3g}, "
          f"p^2.5={p**2.5:.3g})")

    # GA5: assemble S for J=(0,0,0), J'=(0,2,2) and test rank-one capture
    M2 = W.M(2)
    C3_000 = W.conv(M0, M0, M0)
    C3_022 = W.conv(M0, M2, M2)
    S = (C3_000 * C3_022.conj()).sum()
    rank1_000 = (p / W.g_eta) ** 3 * main3
    S_rank1 = (rank1_000 * C3_022.conj()).sum()
    print(f"GA5 S = {abs(S):.4g} (C = {abs(S) / (p**6 * n**2.5):.4f}); "
          f"rank-one part {abs(S_rank1):.4g}; ratio "
          f"{abs(S_rank1) / max(abs(S), 1e-9):.3f}")
    # the reduced t-line form of the rank-one part:
    # sum_c chi_c(u) g(chi_c eta) conj(C3_022[c])
    #   = (p-1)^3 sum_t eta(u t) psi(1/(u t)) conj((T0 T2^2)(t))
    a = W.a
    t = np.arange(p)
    E2 = np.exp(2j * np.pi * np.outer(t, (a * a) % p) / p)
    eta_a = np.where(W.ind[a] % 2 == 0, 1.0, -1.0)
    T0 = E2 @ W.psi_a
    T2 = E2 @ (eta_a * W.psi_a)
    f022 = T0 * T2 * T2
    u = int(round((np.angle(np.array([W.chi(dup_sgn * 1, u3)]))[0]
                   * n / (2 * np.pi))))  # not needed; use u3 directly
    uu = u3 if dup_sgn == 1 else pow(u3, -1, p)
    tv = np.arange(1, p)
    ut = (uu * tv) % p
    inv_ut = np.array([pow(int(v), -1, p) for v in ut])
    fr1 = np.array([1.0 if W.ind[v] % 2 == 0 else -1.0 for v in ut]) \
        * np.exp(2j * np.pi * inv_ut / p)
    lhs = (main3 / n ** 2 / eta3 * C3_022.conj()).sum()
    rhs = n ** 2 * (fr1 * f022[1:].conj()).sum() / n ** 2 * n ** 2
    # careful bookkeeping: sum_c chi_c(u3) G[c+e_eta] conj(C3_022[c])
    #   with C3_022[c] = (p-1)^2 fhat(c), fhat(c) = sum_t f(t) chi_c(t)^-1
    #   = (p-1)^2 sum_c chi_c(u3) G[c+e_eta] conj(fhat(c))
    #   and sum_c chi_c(u3) G[c+e_eta] chi_c(t) = (p-1) eta(u3 t) psi(1/(u3 t))
    # so LHS = (p-1)^3 sum_t eta(u3 t) psi(1/(u3 t)) conj(f(t))
    rhs = n ** 3 * (fr1 * f022[1:].conj()).sum()
    rel = abs(lhs - rhs) / max(abs(rhs), 1e-9)
    print(f"    reduction to t-line: rel err {rel:.2e}")
    # the paired main term inside: eta(u3 t) psi(1/(u3 t)) vs conj(T0):
    # conj(T0) = eta(t) conj(g_eta) psi(1/(4t)) - 1; product with fr1:
    # eta(u3) conj(g_eta) psi((1/u3 + 1/4)/t) - eta(u3 t) psi(1/(u3 t))
    print(f"    phase check: 1/u3 + 1/4 mod p = "
          f"{(pow(u3, -1, p) + pow(4, -1, p)) % p} (0 <=> exact pairing)")


if __name__ == "__main__":
    for p in (29, 53, 101, 229):
        run(p)

# RESULTS (first run + GA6-GA8 follow-up, recorded):
#   GA1 PASS (chi(4) orientation, 1e-14). GA2 PASS (rank-one M_0, 1e-12).
#   GA3/GA4 PASS *EXACTLY* — remainders are MACHINE ZERO (1e-11), not O(p):
#     the Jacobi line-collapse identities are exact; A is closed under
#     convolution up to explicit rank-one data. THE discovery of the run.
#   GA5 PASS: reduction to the t-line exact (1e-13).
#   GA6 (follow-up): C3_000 = 4 explicit rank-one/delta terms, exact.
#   GA7: Sum_t |T_2|^4 = p*W, W/p^2 -> 2 (1.64/1.80/1.93/1.95), off-diagonal
#     |W_off|/p^{3/2} <= 0.9 decreasing — diagonal-dominated 4th moment.
#   GA8: S reconstructed from the 4 terms to 1e-13; per-term <= 0.16 p^{8.5}.
#   => THEOREM (notes/first_class_theorem.md): |S| <= C p^6 (p-1)^{5/2} for
#      J=(0,0,0), J'=(0,2,2), d=4 — the first proven non-paired class.
