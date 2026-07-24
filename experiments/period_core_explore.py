#!/usr/bin/env python3
"""PERIOD-CORE exploration: verify the exact decomposition of F_3 and the
count-reduction of the aggregate. Conventions == kappa3_autocorr_measure.py.

  T_j(t)   = sum_{a in F_p^x} rho^j(a) psi(a + t a^2),  t in F_p (INCLUDING t=0)
  G_J(t)   = T_{j1}(t) T_{j2}(t) T_{j3}(t)
  F_3(J;K) = sum_{t in F_p^x} G_J(t) conj(G_K(t))          (t != 0, dense line)

CLAIMS TO VERIFY (derived analytically in the note):
  D1  T_j(0) = g(rho^j)   [the t=0 value is a single Gauss sum]
  D2  F_3(J;K) = p*Q(J;K) - L(J) conj(L(K)),  L(J)=prod_i g(rho^{j_i}),
      Q(J;K) = sum_{a,b in (F_p^x)^3 : sum a^2 = sum b^2} prod rho^{j}(a) conj(rho^{k}(b)) psi(sum a - sum b)
      [proof: Parseval on F_p (additive), Q = (1/p)[F_3 + G_J(0)conj(G_K(0))], G_J(0)=L(J)]
  D3  Sum_{res} Q = d^5 (p*N_eq - N_all),
      N_all = #{r1,r2,r3,q1,q2 in mu_s : r1^2+r2^2+r3^2 = q1^2+q2^2+1}
      N_eq  = N_all AND r1+r2+r3 = q1+q2+1
  D4  Sum_{sigma} |W^L_sigma|^2 = d^5 sum_m |eta_m|^6,
      eta_m = sum_{x: ind(x)=m mod d} psi(x)   (Gaussian periods)
      W^L_sigma = sum_{J: sum j = sigma} L(J)
  D5  p | L(J)conj(L(K)) for non-paired resonant (=> p | F_3, GK2 re-derived)
"""
import itertools
import math
import cmath
import numpy as np

TAU = 2j * math.pi


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def build_Tj_full(p, d):
    """T_j(t) for t in {0,1,...,p-1} (t=0 included), shape (d, p)."""
    g = primitive_root(p)
    a = np.empty(p - 1, dtype=np.int64)
    x = 1
    for i in range(p - 1):
        a[i] = x
        x = x * g % p
    a2 = (a * a) % p
    ind = {int(a[i]): i for i in range(p - 1)}  # discrete log base g
    psi_a = np.exp(TAU * a / p)
    jj = np.arange(d)
    rho = np.exp(TAU * np.outer(jj, np.arange(p - 1)) / d)  # rho^j(g^i)=zeta_d^{ji}
    weighted = rho * psi_a[None, :]                          # (d, p-1)
    T = np.empty((d, p), dtype=np.complex128)
    tvals = np.arange(p)
    quad = np.exp(TAU * np.outer(tvals, a2) / p)             # (p, p-1) psi(t a^2)
    T[:, :] = weighted @ quad.T
    return T, g, ind


def gauss_rho(p, d):
    """g(rho^j) = sum_a rho^j(a) psi(a) for j in Z/d.  g(rho^0)=-1."""
    g = primitive_root(p)
    a = np.empty(p - 1, dtype=np.int64)
    x = 1
    for i in range(p - 1):
        a[i] = x
        x = x * g % p
    psi_a = np.exp(TAU * a / p)
    jj = np.arange(d)
    rho = np.exp(TAU * np.outer(jj, np.arange(p - 1)) / d)
    return (rho * psi_a[None, :]).sum(axis=1)               # (d,)


def mu_s(p, d):
    """the subgroup mu_s of order s=(p-1)/d as a list of residues."""
    g = primitive_root(p)
    s = (p - 1) // d
    h = pow(g, d, p)  # generator of mu_s
    out, x = [], 1
    for _ in range(s):
        out.append(x)
        x = x * h % p
    return out


def periods_eta(p, d):
    """eta_m = sum_{x in F_p^x : ind_g(x) = m mod d} psi(x), m in Z/d."""
    g = primitive_root(p)
    eta = np.zeros(d, dtype=np.complex128)
    x = 1
    for i in range(p - 1):
        eta[i % d] += cmath.exp(TAU * x / p)
        x = x * g % p
    return eta


def verify(p, d):
    assert (p - 1) % d == 0
    s = (p - 1) // d
    T, g, ind = build_Tj_full(p, d)
    gr = gauss_rho(p, d)

    # --- D1: T_j(0) = g(rho^j)
    d1 = float(np.abs(T[:, 0] - gr).max())

    # F_3 on the dense line (t != 0)
    Tline = T[:, 1:]  # (d, p-1)

    def G(J):
        return Tline[J[0]] * Tline[J[1]] * Tline[J[2]]

    def F3(J, K):
        return complex(np.vdot(G(K), G(J)))  # sum_t G_J conj(G_K)

    def L(J):
        return gr[J[0]] * gr[J[1]] * gr[J[2]]

    # --- D2: F_3 = p Q - L conj(L), with Q computed via Parseval including t=0
    # Q(J;K) = (1/p) sum_{t in F_p} G_J(t) conj(G_K(t))
    def Qfull(J, K):
        GJ = T[J[0]] * T[J[1]] * T[J[2]]
        GK = T[K[0]] * T[K[1]] * T[K[2]]
        return complex(np.vdot(GK, GJ)) / p  # sum over ALL t /p

    # test D2 on random resonant classes
    rng = np.random.default_rng(0)
    d2err = 0.0
    d5err = 0.0
    trials = []
    for _ in range(30):
        J = tuple(int(x) for x in rng.integers(0, d, 3))
        # pick K sum-resonant
        K = tuple(int(x) for x in rng.integers(0, d, 3))
        K = (K[0], K[1], (sum(J) - K[0] - K[1]) % d)
        lhs = F3(J, K)
        rhs = p * Qfull(J, K) - L(J) * np.conj(L(K))
        d2err = max(d2err, abs(lhs - rhs))
        # D5: p | L conj(L) for non-paired
        paired = any(all((J[i] - perm[i]) % d == 0 for i in range(3))
                     for perm in itertools.permutations(K))
        if not paired:
            trials.append(abs(L(J) * np.conj(L(K))) )
    # For D5 we check the p-adic statement via F_3/p integrality later; here just note magnitude.

    # --- D3: Sum_res Q = d^5 (p N_eq - N_all)
    # Sum_res Q via engine: Sum_res F_3 = AGG ; Sum_res Q = (AGG + Sum_sigma|W^L|^2)/p
    # Compute AGG via stripe identity: AGG = (1/d) sum_m sum_t |V_m(t)|^6
    Vm = np.fft.fft(Tline, axis=0)  # V_m(t) = sum_j Tline_j e^{-2pi i jm/d}
    AGG = float((np.abs(Vm) ** 6).sum() / d)

    # Sum_sigma |W^L_sigma|^2 with W^L_sigma = sum_{J: sum j = sigma} L(J)
    # L(J)=gr[j1]gr[j2]gr[j3]; group by sigma = (j1+j2+j3) mod d
    WL = np.zeros(d, dtype=np.complex128)
    for j1 in range(d):
        for j2 in range(d):
            for j3 in range(d):
                WL[(j1 + j2 + j3) % d] += gr[j1] * gr[j2] * gr[j3]
    sumWL2 = float((np.abs(WL) ** 2).sum())

    SumresQ_engine = (AGG + sumWL2) / p

    # N_all, N_eq by brute force over mu_s^5 (only small s)
    Hs = mu_s(p, d)
    N_all = 0
    N_eq = 0
    if s ** 5 <= 6_000_000:
        Hs2 = [(r, (r * r) % p) for r in Hs]
        for r1, r1s in Hs2:
            for r2, r2s in Hs2:
                for r3, r3s in Hs2:
                    S2 = (r1s + r2s + r3s) % p
                    S1 = (r1 + r2 + r3) % p
                    for q1, q1s in Hs2:
                        for q2, q2s in Hs2:
                            if (q1s + q2s + 1) % p == S2:
                                N_all += 1
                                if (q1 + q2 + 1) % p == S1:
                                    N_eq += 1
        SumresQ_count = d ** 5 * (p * N_eq - N_all)
        d3err = abs(SumresQ_engine - SumresQ_count) / max(abs(SumresQ_count), 1)
    else:
        SumresQ_count = None
        d3err = float('nan')

    # --- D4: Sum_sigma |W^L_sigma|^2 = d^5 sum_m |eta_m|^6
    eta = periods_eta(p, d)
    rhs_d4 = d ** 5 * float((np.abs(eta) ** 6).sum())
    d4err = abs(sumWL2 - rhs_d4) / max(abs(rhs_d4), 1)

    print(f"=== p={p} d={d} s={s} ===")
    print(f"  D1 |T_j(0)-g(rho^j)|max         = {d1:.2e}")
    print(f"  D2 |F_3 - (pQ - L conjL)|max    = {d2err:.2e}")
    print(f"  D3 SumresQ engine={SumresQ_engine:.6g}  count={SumresQ_count}  relerr={d3err:.2e}")
    print(f"     N_all={N_all}  N_eq={N_eq}   6*s^2={6*s*s}")
    print(f"  D4 sum|W^L|^2={sumWL2:.6g}  d^5 sum|eta|^6={rhs_d4:.6g}  relerr={d4err:.2e}")
    print(f"     sum_m|eta_m|^2={float((np.abs(eta)**2).sum()):.4g} (expect p-s={p-s})")
    return dict(p=p, d=d, s=s, N_all=N_all, N_eq=N_eq, AGG=AGG, sumWL2=sumWL2)


if __name__ == "__main__":
    for (p, d) in [(13, 3), (13, 2), (31, 3), (31, 5), (41, 5), (37, 3), (43, 3)]:
        verify(p, d)
