#!/usr/bin/env python3
"""Closing Theorem D at p = 1 mod 8 (rank2_cone_vanishing.md's [OPEN] row).

At p = 5 mod 8 the 90-degree rotation killed the circle sum and gave exact
values for R_o, R_m. At p = 1 mod 8 rotation is inert; we replace exactness
by two classical bounds, which is all Theorem D's assembly needs:

  (i)  CIRCLE WEIL.  S_circle = Sum_{u^2+v^2=1} rho(u)rho(v) = Sum_m rho(f(m)),
       f(m) = 2m(1-m^2)/(1+m^2)^2  (rational parametrization; rho(u)rho(v) =
       rho(uv)).  Weil for character sums of rational functions:
       |S_circle| <= C sqrt(p).  With the residue-free cone identity
       R_o = p*S_cone - g(rho)^2 g(eta),  S_cone = -S_circle, this gives
       |R_o| <= C p^{3/2} for ALL p = 1 mod 4.
  (ii) SALIE EXPANSION.  The t-sum in R_m is a Salie sum
       Sum_t eta(t) psi(alpha t + beta/t) = eta(alpha) g_eta Sum_{(2v)^2=
       alpha*4beta} psi(2v)  (exact), so with beta = 1/4:
       R_m = g_eta * (S_cone + Q),   Q = Sum_{x != 0} Sum_{a^2+b^2-c^2=x^2}
       rho(a)rho(b)eta(c) psi(a+b-c+x)
       — Q is a complete mixed character sum on the FIXED quadric 3-fold,
       Weil II => |Q| <= C p^{3/2}  =>  |R_m| <= C p^2.  Same for R_g
       (beta = -1/4, x^2 = -alpha).  R_gg keeps the spectral-C-S O(p^{5/2}).
  =>   THEOREM D' (unconditional over p = 1 mod 4): |<C3_J, C3_J'>| <=
       C p^6 (p-1)^{5/2} for J=(0,1,1), J'=(0,0,2), d=4.

PREDICTIONS (registered before first run):
  W0 (Salie calibration): Sum_t eta(t)psi(at+b/t) = eta(a) g_eta
      Sum_{(2v)^2=4ab} psi(2v) exactly, random (a,b), p in {17,29}.
  W1: parametrization identity S_circle = Sum_m rho(f(m)) exact (after
      accounting the excluded m with 1+m^2=0 and the uncovered point);
      |S_circle|/sqrt(p) <= 2.5 at all p = 1 mod 8 tested (17..1201).
  W2: cone identity R_o = p*S_cone - g(rho)^2 g(eta) exact at BOTH residue
      classes; at p = 5 mod 8 S_cone = 0 (re-check).
  W3: R_m = g_eta (S_cone + Q) and R_g = g_eta (S_cone + Q') EXACT (1e-9
      relative) at both residue classes.
  W4: |Q|/p^{3/2}, |Q'|/p^{3/2} <= 3 at all tested p (so |R_m|,|R_g| <= C p^2).
  W5 (assembly): class constant C(p) = |S|/(p^6 (p-1)^{5/2}) <= 0.5 at
      p = 1 mod 8 primes {17, 41, 73, 89, 97, 113, 233, 449}.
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


class Ctx:
    def __init__(self, p):
        assert p % 4 == 1
        self.p = p
        g = primitive_root(p)
        self.ind = np.zeros(p, dtype=np.int64)
        x = 1
        for k in range(p - 1):
            self.ind[x] = k
            x = x * g % p
        self.a = np.arange(1, p)
        self.rho = np.exp(2j * np.pi * self.ind[self.a] / 4)
        self.eta = np.where(self.ind[self.a] % 2 == 0, 1.0, -1.0)
        self.psi_a = np.exp(2j * np.pi * self.a / p)
        self.g_eta = (self.eta * self.psi_a).sum()
        self.g_rho = (self.rho * self.psi_a).sum()

    def rho_of(self, v):
        v %= self.p
        return 0 if v == 0 else np.exp(2j * np.pi * self.ind[v] / 4)

    def eta_of(self, v):
        v %= self.p
        return 0 if v == 0 else (1.0 if self.ind[v] % 2 == 0 else -1.0)


def salie_check(p):
    C = Ctx(p)
    rng = np.random.default_rng(3)
    for _ in range(8):
        a, b = int(rng.integers(1, p)), int(rng.integers(1, p))
        lhs = sum(C.eta_of(t) * np.exp(2j * np.pi * ((a * t + b * pow(t, -1, p)) % p) / p)
                  for t in range(1, p))
        rhs = 0
        for w in range(p):
            if (w * w) % p == (4 * a * b) % p:
                rhs += np.exp(2j * np.pi * w / p)
        rhs *= C.eta_of(a) * C.g_eta
        if abs(lhs - rhs) > 1e-6:
            return False
    return True


def pieces(p):
    """S_circle (direct + parametrized), S_cone, R_o, R_m, R_g, Q, Q'."""
    C = Ctx(p)
    # S_circle two ways
    sc_dir = 0
    for u in range(1, p):
        w = (1 - u * u) % p
        # v^2 = 1 - u^2
        for v in range(1, p):
            if (v * v) % p == w:
                sc_dir += C.rho_of(u * v)
    sc_par = 0
    for m in range(p):
        if (1 + m * m) % p == 0:
            continue
        num = (2 * m * (1 - m * m)) % p
        den = pow((1 + m * m) % p, -2, p)
        sc_par += C.rho_of(num * den)
    # cone sum (a,b,c != 0, a^2+b^2=c^2)  via A/B split
    A = np.zeros(p, dtype=complex)   # A[gam] = sum_{a^2+b^2=gam, ab!=0} rho(ab)psi(a+b)
    for a in range(1, p):
        for b in range(1, p):
            A[(a * a + b * b) % p] += C.rho_of(a * b) \
                * np.exp(2j * np.pi * ((a + b) % p) / p)
    s_cone = 0
    for c in range(1, p):
        s_cone += A[(c * c) % p] * C.eta_of(c) * np.exp(-2j * np.pi * c / p)
    # T-line objects
    t = np.arange(p)
    E2 = np.exp(2j * np.pi * np.outer(t, (C.a * C.a) % p) / p)
    T1 = E2 @ (C.rho * C.psi_a)
    T2 = E2 @ (C.eta * C.psi_a)
    Y = T1 ** 2 * T2.conj()
    tv = np.arange(1, p)
    invt = np.array([pow(int(x), -1, p) for x in tv])
    inv4 = pow(4, -1, p)
    eta_t = np.array([C.eta_of(int(x)) for x in tv])
    R_o = Y[1:].sum()
    R_m = (eta_t * np.exp(2j * np.pi * ((inv4 * invt) % p) / p) * Y[1:]).sum()
    R_g = (eta_t * np.exp(2j * np.pi * ((-inv4 * invt) % p) / p) * Y[1:]).sum()
    # Q via B[gam] = sum_{c,x != 0, c^2+x^2=gam} eta(c) psi(+-x - c)
    Bp = np.zeros(p, dtype=complex)
    Bm = np.zeros(p, dtype=complex)
    for c in range(1, p):
        ec = C.eta_of(c)
        pc = np.exp(-2j * np.pi * c / p)
        for x in range(1, p):
            gam = (c * c + x * x) % p
            Bp[gam] += ec * pc * np.exp(2j * np.pi * x / p)
    # Q  = sum_{a^2+b^2 = c^2 + x^2} rho(ab)psi(a+b) eta(c)psi(x - c)
    Q = (A * Bp).sum()
    # Q' : x^2 = -(alpha) => a^2+b^2-c^2 = -x^2 => a^2+b^2+x^2 = c^2
    Bq = np.zeros(p, dtype=complex)
    for x in range(1, p):
        px = np.exp(2j * np.pi * x / p)
        for c in range(1, p):
            gam = (c * c - x * x) % p
            Bq[gam] += C.eta_of(c) * np.exp(-2j * np.pi * c / p) * px
    Qp = (A * Bq).sum()
    return C, sc_dir, sc_par, s_cone, R_o, R_m, R_g, Q, Qp


def main():
    print("W0 Salie calibration:",
          "PASS" if (salie_check(17) and salie_check(29)) else "FAIL")
    print(f"\n{'p':>5} {'mod8':>4} {'|Sc|/vp':>8} {'par':>9} {'cone-id':>9} "
          f"{'Rm-id':>9} {'Rg-id':>9} {'|Q|/p1.5':>9} {'|Q~|/p1.5':>9}")
    for p in (17, 29, 41, 53, 73, 89, 97, 113, 229, 233, 449):
        C, scd, scp, sco, Ro, Rm, Rg, Q, Qp = pieces(p)
        cone_id = abs(Ro - (p * sco - C.g_rho ** 2 * C.g_eta)) \
            / max(abs(Ro), 1)
        rm_id = abs(Rm - C.g_eta * (sco + Q)) / max(abs(Rm), 1)
        rg_id = abs(Rg - C.g_eta * (sco + Qp)) / max(abs(Rg), 1)
        par = abs(scd - scp)
        print(f"{p:5d} {p % 8:4d} {abs(scd)/math.sqrt(p):8.3f} {par:9.2e} "
              f"{cone_id:9.2e} {rm_id:9.2e} {rg_id:9.2e} "
              f"{abs(Q)/p**1.5:9.3f} {abs(Qp)/p**1.5:9.3f}")

    print("\nW5 class constants at p = 1 mod 8 (full assembly):")
    for p in (17, 41, 73, 89, 97, 113, 233, 449):
        C = Ctx(p)
        n = p - 1
        # kernel spectra and convolution inner product (as in moment_assembly)
        g = primitive_root(p)
        F = np.fft.fft(np.exp(2j * np.pi * np.array(
            [pow(g, m, p) for m in range(n)]) / p))
        G = np.empty(n, dtype=complex)
        G[0] = F[0]
        G[1:] = F[:0:-1]
        k = np.arange(n)

        def M(j):
            return G[(j * n // 4 + 2 * k) % n] * G[(-k) % n]

        def conv(*arrs):
            f = np.ones(n, dtype=complex)
            for u in arrs:
                f = f * np.fft.fft(u)
            return np.fft.ifft(f)

        C3a = conv(M(0), M(1), M(1))
        C3b = conv(M(0), M(0), M(2))
        S = (C3a * C3b.conj()).sum()
        print(f"  p={p:4d}: C = {abs(S)/(p**6*n**2.5):.4f}")


if __name__ == "__main__":
    main()
