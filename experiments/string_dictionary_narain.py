#!/usr/bin/env python3
"""
Harness for notes/STRING_DICTIONARY_NARAIN_20260925.md — the three string objects
of the programme and the Narain reading of THE_REDUCTION §7a.

Claims encoded (each an assert below):

  (A) [P] The domain's own SL2 (lit_sweep35 §3: S = DFT, T = chirp e^{-i pi j^2/n}) is the
      complex conjugate of the modular data of the rank-one lattice theory V_{sqrt(n) Z}:
      its n characters chi_j = theta_j / eta, theta_j(tau) = sum_m q^{(j+nm)^2/(2n)},
      satisfy chi(-1/tau) = S chi(tau) with S_jk = e^{-2 pi i jk/n}/sqrt(n) and
      chi(tau+1) = diag(e^{2 pi i (j^2/(2n) - 1/24)}) chi(tau).  With the c/24 phase,
      (S T~)^3 = S^2 exactly (a genuine SL2(Z) representation); without it,
      (S T)^3 = e^{2 pi i/8} S^2, i.e. c = 1 mod 8 — the corpus's zeta_8 / semion class,
      realised minimally by ONE compact boson (c = 1).  Gauss–Milgram: sigma = 1.
  (B) [P] The accident lattice p = (p, zeta - alpha) in Z[zeta_{2d}] (power basis) is the
      Construction-A lattice of the [d, d-1]_p code C_alpha = ker(x -> sum x_i alpha^i),
      and the CSS pair (C_alpha, C_alpha^perp) gives, by Kawabata–Nishioka–Okuda Thm 3.8,
      the Lorentzian lattice (Lambda_A(C) + Lambda_A(C^perp))/sqrt(p) with off-diagonal
      metric: the Gram block M = A B^T / p is integral with det = +-1 and zero diagonal,
      so the lattice is even and self-dual — a Narain lattice L + L*, L = p/sqrt(p)-scaled.
      Multiplication by zeta (a signed cyclic shift) preserves the lattice, and every
      Galois map sigma_g (a signed permutation) carries p_alpha onto p_{alpha^{g^{-1}}}:
      all d primes above p give isometric tori, hence one Narain CFT.  The power basis is
      the trace form up to the factor d (2-power cyclotomics).
  (C) [P] Narain factorisation at imaginary tau, B = 0, covolume-1 L:
      Theta_{L+L*}(it) = Theta_L(it) Theta_{L*}(it) = t^{-d/2} Theta_L(it) Theta_L(i/t)
      (Poisson), checked on the accident lattice at (d, p) = (4, 17).  So a bound
      Theta_L <= Theta_{Z^d} (the Regev–Stephens-Davidowitz conjecture of THE_REDUCTION
      §7a) is a bound Z_L(it) <= Z_{Z^d}(it) on the string partition function.
  (D) [D, heuristic] At the prize ray (d = 128, log2 p = 255): the l2 ball of radius
      sqrt(128) has volume 2^257.7 against det 2^255, so ~2^2.7 light states are expected
      (the ordinary spectral gap sits at the Minkowski edge — axiom A4), while the ternary
      cube has 3^128 = 2^202.9 points, expected 2^-52.1 (the corpus's 2^-52): the prize is
      a charge-selected gap, not the CFT spectral gap.

Runtime: under 10 seconds.  Pure numpy.  The prize is not proved.
"""
import math

import numpy as np

TAU = 0.13 + 1.07j


# ---------------------------------------------------------------- (A) c = 1 boson
def eta(tau, K=400):
    q = np.exp(2j * np.pi * tau)
    return np.exp(2j * np.pi * tau / 24) * np.prod([1 - q**k for k in range(1, K)])


def chars(n, tau, M=60):
    ms = np.arange(-M, M + 1)
    th = np.array([np.sum(np.exp(2j * np.pi * tau * (j + n * ms) ** 2 / (2 * n))) for j in range(n)])
    return th / eta(tau)


def check_boson(n):
    j = np.arange(n)
    S = np.exp(-2j * np.pi * np.outer(j, j) / n) / math.sqrt(n)
    T = np.diag(np.exp(2j * np.pi * j**2 / (2 * n)))
    Tt = np.exp(-2j * np.pi / 24) * T
    C = S @ S  # charge conjugation j -> -j
    assert np.allclose(C, np.eye(n)[(-j) % n]), "S^2 is not charge conjugation"
    assert np.allclose(chars(n, -1 / TAU), S @ chars(n, TAU), atol=1e-9), "S-transform of characters"
    assert np.allclose(chars(n, TAU + 1), Tt @ chars(n, TAU), atol=1e-9), "T-transform of characters"
    ST3 = np.linalg.matrix_power(S @ Tt, 3)
    assert np.allclose(ST3, C, atol=1e-10), "(S T~)^3 != S^2"
    ST3_bare = np.linalg.matrix_power(S @ T, 3)
    assert np.allclose(ST3_bare, np.exp(2j * np.pi / 8) * C, atol=1e-10), "(S T)^3 != zeta_8 S^2"
    milgram = np.sum(np.exp(2j * np.pi * j**2 / (2 * n))) / math.sqrt(n)
    assert abs(milgram - np.exp(2j * np.pi / 8)) < 1e-10, "Gauss–Milgram sigma != 1"
    # the corpus's pair (lit_sweep35 §3) is the complex conjugate: S_c = zeta^{jk}/sqrt(n), T_c = e^{-i pi j^2/n}
    S_c = np.exp(2j * np.pi * np.outer(j, j) / n) / math.sqrt(n)
    T_c = np.diag(np.exp(-1j * np.pi * j**2 / n))
    assert np.allclose(np.conj(S_c), S) and np.allclose(np.conj(T_c), T), "corpus S,T not the conjugate pair"


# ---------------------------------------------------------------- (B) Narain from the accident lattice
def order2d_element(d, p):
    for a in range(2, p):
        if pow(a, 2 * d, p) == 1 and pow(a, d, p) == p - 1:
            return a
    raise ValueError


def ideal_basis(d, p, a):
    A = np.zeros((d, d), dtype=object)
    A[0, 0] = p
    for i in range(1, d):
        A[i, i] = 1
        A[i, 0] = -pow(a, i, p)
    return A


def in_ideal(x, d, p, a):
    return sum(int(x[i]) * pow(a, i, p) for i in range(d)) % p == 0


def det_int(M):
    # exact integer determinant by fraction-free Bareiss
    M = [list(map(int, r)) for r in M]
    n = len(M)
    sign, prev = 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    M[k], M[r] = M[r], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for jj in range(k + 1, n):
                M[i][jj] = (M[i][jj] * M[k][k] - M[i][k] * M[k][jj]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def zeta_mult(x):
    d = len(x)
    return np.array([-x[d - 1]] + list(x[: d - 1]), dtype=object)


def sigma(g, x):
    d = len(x)
    y = np.zeros(d, dtype=object)
    for i in range(d):
        e = (g * i) % (2 * d)
        if e < d:
            y[e] += x[i]
        else:
            y[e - d] -= x[i]
    return y


def check_narain(d, p):
    a = order2d_element(d, p)
    A = ideal_basis(d, p, a)
    assert all(in_ideal(A[i], d, p, a) for i in range(d)), "basis not in p"
    assert det_int(A) == p, "covolume of p is not p"
    B = np.zeros((d, d), dtype=object)
    B[0] = [pow(a, i, p) for i in range(d)]
    for i in range(1, d):
        B[i, i] = p
    assert abs(det_int(B)) == p ** (d - 1)
    AB = A.dot(B.T)
    assert all(int(v) % p == 0 for v in AB.flat), "C and C^perp not orthogonal mod p"
    M = AB // p
    assert abs(det_int(M)) == 1, "Narain Gram block not unimodular"
    # full Gram [[0,M],[M^T,0]]: zero diagonal => even; det = +-1 => self-dual
    assert all(in_ideal(zeta_mult(A[i]), d, p, a) for i in range(d)), "zeta* does not preserve p"
    primes = set()
    for g in range(1, 2 * d, 2):
        ginv = pow(g, -1, 2 * d)
        b = pow(a, ginv, p)
        assert all(in_ideal(sigma(g, A[i]), d, p, b) for i in range(d)), "Galois image not the conjugate prime"
        primes.add(b)
    assert len(primes) == d, "Galois orbit does not reach all d primes above p"
    # power basis = trace form / d
    z = np.exp(1j * np.pi * np.arange(1, 2 * d, 2) / d)  # the d primitive 2d-th roots
    for i in range(d):
        for jj in range(d):
            tr = np.sum(z ** (i - jj)).real
            assert abs(tr - (d if i == jj else 0)) < 1e-9, "power basis not trace-orthogonal"
    return a


# ---------------------------------------------------------------- (C) Narain theta factorisation
def theta_pair(d, p, a, t):
    s2 = p ** (2 / d)  # L = p_ideal / p^{1/d}: covolume 1
    # Theta_L(it): x in p_ideal, |x|^2 / s2
    R = 12
    grid = np.array(np.meshgrid(*[np.arange(-R, R + 1)] * (d - 1), indexing="ij")).reshape(d - 1, -1).T
    r0 = (-(grid @ np.array([pow(a, i, p) for i in range(1, d)]))) % p
    thL = lambda u: sum(
        np.sum(np.exp(-np.pi * u * ((r0 + p * zz) ** 2 + np.sum(grid**2, axis=1)) / s2)) for zz in range(-3, 3)
    )
    # Theta_{L*}(it): L* = p^{1/d} * p_ideal^*, p_ideal^* = Lambda_A(C^perp)/p; |y|^2 * s2 / p^2
    h = np.array([pow(a, i, p) for i in range(d)])
    zs = np.array(np.meshgrid(*[np.arange(-4, 4)] * d, indexing="ij")).reshape(d, -1).T
    thLs = 0.0
    for lam in range(p):
        y = (lam * h) % p + p * zs
        thLs += np.sum(np.exp(-np.pi * t * np.sum(y**2, axis=1) * s2 / p**2))
    return thL(t), thLs, thL(1 / t)


def check_theta():
    d, p = 4, 17
    a = order2d_element(d, p)
    for t in (0.7, 1.0, 1.4):
        tl, tls, tl_inv = theta_pair(d, p, a, t)
        rhs = t ** (-d / 2) * tl_inv
        assert abs(tls - rhs) / rhs < 1e-9, f"Poisson fails at t={t}: {tls} vs {rhs}"
        assert tl * tls > 1.0


# ---------------------------------------------------------------- (D) heuristics at the prize ray
def check_heuristics():
    d, log2p = 128, 255
    log2_ball = (d / 2) * math.log2(math.pi * d) - math.lgamma(d / 2 + 1) / math.log(2)
    log2_cube = d * math.log2(3)
    assert abs(log2_ball - 257.7) < 0.1, log2_ball
    assert abs(log2_cube - 202.9) < 0.1, log2_cube
    assert abs((log2_ball - log2p) - 2.7) < 0.1
    assert abs((log2_cube - log2p) + 52.1) < 0.1
    return log2_ball, log2_cube


if __name__ == "__main__":
    for n in (8, 16, 32):
        check_boson(n)
    print("(A) c = 1 boson: S, T of V_{sqrt(n)Z} characters, (ST~)^3 = S^2, (ST)^3 = zeta_8 S^2, sigma = 1  [n = 8,16,32]")
    for d, p in ((4, 17), (8, 17), (16, 97)):
        a = check_narain(d, p)
        print(f"(B) Narain L+L* from p = ({p}, zeta - {a}) in Z[zeta_{2*d}]: even unimodular; zeta*, Galois isometries; {d} primes -> one CFT")
    check_theta()
    print("(C) Theta_{L+L*}(it) = t^{-d/2} Theta_L(it) Theta_L(i/t)  [(4,17), t = 0.7, 1, 1.4]")
    b, c = check_heuristics()
    print(f"(D) prize ray: l2 ball 2^{b:.1f} (expected 2^{b-255:.1f}), ternary cube 2^{c:.1f} (expected 2^{c-255:.1f})")
    print("All asserts pass. The prize is not proved.")
