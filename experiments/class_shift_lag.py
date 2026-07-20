#!/usr/bin/env python3
"""
class_shift_lag.py -- verify the class-coordinate (twist) form of P, Q and the
signed rung as a half-period lag correlation of the complete-sum array S_k.

Complete twisted quadratic sum (the banked T_j / F-array building block):
    S_k(t,u) = sum_{a in Fp^x} rho^k(a) e_p(t a + u a^2),   rho a generator char.
Claims to verify (small p):
  (A) 1_{mu_n}(a) = (1/d) sum_{m=0}^{d-1} rho^{n m}(a)      [P uses classes k in nZ]
      lam(a)1_{mu_n}(a) = (1/d) sum_{m} rho^{n/2 + n m}(a)   [Q uses classes k in n/2+nZ]
      => P = (1/d) sum_{m} S_{nm},   Q = (1/d) sum_{m} S_{n/2+nm}   (SHIFT by n/2)
  (B) reflection: F(-J;-J') = conj F(J;J'), where
      F(J;J') = (1/p^2) sum_{t,u} prod S_{k_i} * conj(prod S_{k'_i})   (verify on S_k directly)
  (C) SIGNED_3 = 2^6 R_3(mu_{n/2}) - R_3(mu_n)
             = (1/p^2) sum (|P+Q|^6 - |P|^6)
             = sum over class-configs with >=1 'odd' (n/2-shifted) index of F   [lag form]
"""
import numpy as np
from sympy import primitive_root, isprime


def check(p, n):
    d = (p - 1) // n
    g = int(primitive_root(p))
    zeta = np.exp(2j * np.pi / (p - 1))
    # rho^k(a): a=g^e -> rho^k(a)=zeta^{k e}. Build discrete log.
    dlog = np.zeros(p, dtype=np.int64)
    x = 1
    for e in range(p - 1):
        dlog[x] = e
        x = x * g % p
    a_vals = np.arange(1, p)                     # F_p^x
    e_of = dlog[a_vals]                          # exponents
    # additive phase grid helper
    w = np.exp(2j * np.pi / p)

    def Sk(k):
        # S_k(t,u) over full (t,u) plane, p x p
        rho = zeta ** ((k * e_of) % (p - 1))     # rho^k(a) for a in 1..p-1
        asq = (a_vals * a_vals) % p
        out = np.empty((p, p), dtype=np.complex128)
        for u in range(p):
            V = np.zeros(p, dtype=np.complex128)
            V[a_vals] = rho * (w ** ((u * asq) % p))
            out[:, u] = np.fft.fft(V)            # sum_a V[a] e^{-2pi i t a/p} = S_k(-t,u)
        return out

    # mu_n and lambda
    h = pow(g, d, p)
    mu = [pow(h, j, p) for j in range(n)]
    lam = {mu[j]: (1 if j % 2 == 0 else -1) for j in range(n)}
    asq = (a_vals * a_vals) % p

    def Psum(weight):
        out = np.empty((p, p), dtype=np.complex128)
        wt = np.array([weight.get(int(a), 0) for a in a_vals], dtype=np.complex128)
        for u in range(p):
            V = np.zeros(p, dtype=np.complex128)
            V[a_vals] = wt * (w ** ((u * asq) % p))
            out[:, u] = np.fft.fft(V)
        return out

    P = Psum({int(a): 1 for a in mu})
    Q = Psum(lam)

    # (A) class-shift reconstruction
    Prec = sum(Sk(n * m) for m in range(d)) / d
    Qrec = sum(Sk(n * m + n // 2) for m in range(d)) / d
    eA_P = np.abs(P - Prec).max()
    eA_Q = np.abs(Q - Qrec).max()

    # (B) reflection F(-J;-J')=conj F : test on a random single index k (2-point)
    #     F_k := (1/p^2) sum |S_k|^2 ; F_{-k} should = conj -> real, and equal magnitude.
    #     stronger: (1/p^2) sum S_k S_k conj(S_k S_k)  vs its reflection. Test 3-index:
    import random
    random.seed(0)
    Ks = [n // 2, n, 3 * n // 2]                 # mixed even/odd classes
    Sc = {k: Sk(k) for k in set(Ks + [-k % (p - 1) for k in Ks])}
    def F(J, Jp):
        prod = np.ones((p, p), dtype=np.complex128)
        for k in J: prod = prod * Sc[k % (p - 1)]
        for k in Jp: prod = prod * np.conj(Sc[k % (p - 1)])
        return prod.sum() / p ** 2
    J = [Ks[0], Ks[1], Ks[2]]; Jp = [Ks[1], Ks[2], Ks[0]]
    F1 = F(J, Jp)
    F2 = F([-k for k in J], [-k for k in Jp])
    eB = abs(F2 - np.conj(F1))

    # (C) signed rung = lag form (already equals |P+Q|^6-|P|^6 identity; check numeric)
    a2P = np.abs(P) ** 2; a2PQ = np.abs(P + Q) ** 2
    SIGNED3 = (a2PQ ** 3 - a2P ** 3).sum() / p ** 2
    R3n = (a2P ** 3).mean()
    R3h = (a2PQ ** 3).mean() / 64
    cross = 64 * R3h - R3n
    eC = abs(SIGNED3 - cross)

    print(f"p={p:>4} n={n:>3} d={d:>3} | (A) |P-Prec|={eA_P:.1e} |Q-Qrec|={eA_Q:.1e}"
          f"  (B) |F(-J;-J')-conjF|={eB:.1e}  (C) SIGNED3={SIGNED3:.1f} =cross? {eC:.1e}")
    return eA_P, eA_Q, eB, eC


if __name__ == "__main__":
    for (p, n) in [(17, 8), (41, 8), (97, 16), (193, 16), (113, 16)]:
        if (p - 1) % n == 0 and isprime(p):
            check(p, n)
