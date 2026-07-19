#!/usr/bin/env python3
"""First-provable-class attempt (moment_assembly_w2.md SS4): d=4, j in {0,2},
class J=(0,0,0) vs J'=(0,2,2) — non-paired, sum-resonant (0 = 4 mod 4).

Strategy: at j in {0,2} both kernel functions have CLASSICAL closed forms:
  T_0(1,t) = Sum_a psi(t a^2 + a)          = eta(t) g_eta psi(-1/(4t)) - 1
  T_2(1,t) = Sum_a eta(a) psi(t a^2 + a)   = a SALIE-type sum
(eta = quadratic character, g_eta = +sqrt(p) for p = 1 mod 4).  If T_2 has the
Salie shape  T_2 = U(t) g_eta (psi(x) + psi(-x))  with |U|=1 an explicit unit
and x = x(t) satisfying an algebraic relation x^2 = beta/t, then the class
t-sum  Sum_t T_0^3 conj(T_0) conj(T_2)^2  expands into terms
const * (eta-unit) * psi(c/t) * {2, psi(2x), psi(-2x)}, and the substitution
t = beta/x^2 turns every x-term into a COMPLETE QUADRATIC GAUSS SUM in x —
the whole class is exactly evaluable: the first proven non-paired class.

PREDICTIONS (registered before first run):
  FC1: T_0 closed form exact (1e-9) at all t, all p = 1 mod 4 tested.
  FC2 (Salie quantization): for every t with T_2 != 0,
       |T_2|/(2 sqrt p) = |cos(2 pi m / p)| for an INTEGER m (1e-6), and the
       vanishing set {t : T_2 = 0} is a coset condition eta(beta t) = -1
       (exactly (p-1)/2 +- O(1) points).
  FC3 (algebraic relation): m(t)^2 * t mod p is CONSTANT (= beta) across all
       non-vanishing t; candidate beta a simple rational (like -1/16 or 1/4).
  FC4 (unit): U(t) = T_2 / (g_eta (psi(x)+psi(-x))) has |U| = 1 and equals
       c0 * rho^k(t) * psi(gamma/t) for constants (c0, k, gamma) discovered
       at p=29 and CONFIRMED at p in {53, 101, 229}.
  FC5 (class constant): C(p) = |F_3(J;J')| / p^{5/2} converges to an O(1)
       constant across p in {29, 53, 101, 229, 1009, 4001} — the explicit
       constant of the first proven class (predict C in [0.5, 8], stable
       within a factor 2 for p >= 101).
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


class D4:
    def __init__(self, p):
        assert p % 4 == 1
        self.p = p
        g = primitive_root(p)
        n = p - 1
        self.ind = np.zeros(p, dtype=np.int64)
        x = 1
        for k in range(n):
            self.ind[x] = k
            x = x * g % p
        a = np.arange(1, p)
        self.a = a
        self.eta = np.where(self.ind[a] % 2 == 0, 1.0, -1.0)
        self.rho = np.exp(2j * np.pi * self.ind[a] / 4)   # order-4 character
        psi_a = np.exp(2j * np.pi * a / p)
        self.g_eta = (self.eta * psi_a).sum()
        t = np.arange(p)
        E2 = np.exp(2j * np.pi * np.outer(t, (a * a) % p) / p)
        self.T0 = E2 @ psi_a
        self.T2 = E2 @ (self.eta * psi_a)

    def eta_of(self, v):
        return 1.0 if self.ind[v % self.p] % 2 == 0 else -1.0


def discover(p, verbose=True):
    D = D4(p)
    n, inv4 = p - 1, pow(4, -1, p)
    # FC1
    err = 0.0
    for t in range(1, p):
        pred = D.eta_of(t) * D.g_eta \
            * np.exp(2j * np.pi * ((-pow(4 * t, -1, p)) % p) / p) - 1
        err = max(err, abs(D.T0[t] - pred))
    print(f"p={p}: FC1 T_0 closed form: max err {err:.2e} "
          f"(g_eta = {D.g_eta.real:+.3f}{D.g_eta.imag:+.3f}i)")
    # FC2/FC3
    xs, zeros, quant_err = {}, [], 0.0
    for t in range(1, p):
        v = abs(D.T2[t]) / (2 * math.sqrt(p))
        if v < 1e-8:
            zeros.append(t)
            continue
        m = math.acos(max(-1.0, min(1.0, v))) * p / (2 * np.pi)
        quant_err = max(quant_err, abs(m - round(m)))
        xs[t] = round(m) % p
    betas = {(x * x * t) % p for t, x in xs.items() if x != 0}
    print(f"  FC2 quantization err {quant_err:.2e}; zeros: {len(zeros)} "
          f"(vs (p-1)/2 = {(p - 1) // 2})")
    print(f"  FC3 x^2 t mod p: {len(betas)} distinct value(s): "
          f"{sorted(betas)[:4]}")
    beta = betas.pop() if len(betas) == 1 else None
    if beta is not None:
        # express beta as simple fraction a/b mod p
        for num in range(-8, 9):
            for den in (1, 2, 4, 8, 16):
                if num % p == 0 and beta != 0:
                    continue
                if (num * pow(den, -1, p)) % p == beta:
                    print(f"       beta = {num}/{den} mod p")
                    num_den = (num, den)
                    break
            else:
                continue
            break
        zero_ok = all(D.eta_of(beta * pow(t, -1, p) % p) < 0 for t in zeros)
        print(f"       vanishing set = {{eta(beta/t) = -1}}: {zero_ok}")
    # FC4: unit discovery
    if beta is None:
        return None
    U = {}
    for t, x in xs.items():
        s = np.exp(2j * np.pi * x / p) + np.exp(-2j * np.pi * x / p)
        if abs(s) < 1e-9:
            continue
        U[t] = D.T2[t] / (D.g_eta * s)
    uerr = max(abs(abs(u) - 1) for u in U.values())
    print(f"  FC4 |U| = 1: max dev {uerr:.2e}")
    # fit U = c0 * rho^k(t) * psi(gamma / t)
    best = None
    for k in range(4):
        for gnum in range(-4, 5):
            for gden in (1, 2, 4, 8):
                gam = (gnum * pow(gden, -1, p)) % p
                c0s = []
                ok = True
                for t, u in U.items():
                    rk = np.exp(2j * np.pi * k * D.ind[t] / 4)
                    ph = np.exp(2j * np.pi * (gam * pow(t, -1, p) % p) / p)
                    c0s.append(u / (rk * ph))
                c0s = np.array(c0s)
                if np.abs(c0s - c0s[0]).max() < 1e-6:
                    best = (k, gnum, gden, c0s[0])
                    break
            if best:
                break
        if best:
            break
    if best:
        k, gn, gd, c0 = best
        print(f"  FC4 unit: U(t) = c0 * rho^{k}(t) * psi(({gn}/{gd})/t), "
              f"c0 = {c0:.4f}")
    else:
        print("  FC4 unit: no fit in the simple family — record raw and refit")
    return best


def class_constant(p):
    """F_3 for J=(0,0,0), J'=(0,2,2) via the t-line (+ axes ignored: report
    dense part; axes are lower order)."""
    D = D4(p)
    prod = D.T0 ** 3 * D.T0.conj() * (D.T2.conj()) ** 2
    F3d = (p - 1) / p ** 2 * prod[1:].sum()
    return abs(F3d) / p ** 2.5, F3d


if __name__ == "__main__":
    for p in (29, 53, 101, 229):
        discover(p)
        print()
    print("FC5 class constant C(p) = |F3_dense| / p^{5/2}:")
    for p in (29, 53, 101, 229, 1009, 4001):
        C, F = class_constant(p)
        print(f"  p={p:5d}: C = {C:.4f}   (phase {math.degrees(math.atan2(F.imag, F.real)):+7.1f} deg)")
