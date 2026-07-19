#!/usr/bin/env python3
"""Rank-2 class (0,1,1) vs (0,0,2) at p=5 mod 8 — assembly verification.

Depends on notes/rank2_cone_vanishing.md Theorems A–C:
  A: Ro = -g(rho)^2 g(eta)           (|Ro|=p^{3/2})
  B: Rm = p g(rho)g(rho^3)/g(eta)     (|Rm|=p^{3/2})
  C: Sum_t |T1|^4 |T2|^2 <= C p^4     (diagonal + Weil off; => spectral CS
     gives |Rg|,|Rgg| = O(p^{5/2}))

Then Expr from T0 conj(T0)^2 expansion is O(p^{3.5}), hence
  |S| = |(p-1)^5 Expr| <= C' p^6 (p-1)^{5/2}.

Run: python3 experiments/rank2_class_assemble.py
"""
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


def run(p):
    assert p % 8 == 5
    n, g = p - 1, primitive_root(p)
    ind = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(n):
        ind[x] = k
        x = x * g % p
    a = np.arange(1, p)
    eta = np.where(ind[a] % 2 == 0, 1.0, -1.0)
    rho = np.exp(2j * np.pi * ind[a] / 4)
    psi = np.exp(2j * np.pi * a / p)
    F = np.fft.fft(np.exp(2j * np.pi * np.array(
        [pow(g, m, p) for m in range(n)]) / p))
    G = np.empty(n, dtype=complex)
    G[0], G[1:] = F[0], F[:0:-1]
    e_eta, e_rho = n // 2, n // 4
    gr, ge, gr3 = G[e_rho], G[e_eta], G[(3 * e_rho) % n]
    E2 = np.exp(2j * np.pi * np.outer(np.arange(p), (a * a) % p) / p)
    T0, T1, T2 = E2 @ psi, E2 @ (rho * psi), E2 @ (eta * psi)
    Y = (T1 ** 2 * T2.conj())[1:]
    tv = np.arange(1, p)
    invt = np.array([pow(int(t), -1, p) for t in tv])
    inv2, inv4 = pow(2, -1, p), pow(4, -1, p)
    eta_t = np.where(ind[tv] % 2 == 0, 1.0, -1.0)
    Rm = (eta_t * np.exp(2j * np.pi * ((inv4 * invt) % p) / p) * Y).sum()
    Ro = Y.sum()
    Rg = (eta_t * np.exp(2j * np.pi * (((-inv4) * invt) % p) / p) * Y).sum()
    Rgg = (np.exp(2j * np.pi * ((inv2 * invt) % p) / p) * Y).sum()
    S = n ** 5 * (T0[1:] * np.conj(T0[1:]) ** 2 * Y).sum()
    Expr = (p * np.conj(ge) * Rm - 2 * p * Ro + ge * Rg
            - np.conj(ge) ** 2 * Rgg + 2 * np.conj(ge) * Rm - Ro)
    m6 = np.sum(np.abs(T1[1:]) ** 4 * np.abs(T2[1:]) ** 2)
    N_match = n * n + n * (n - 1)
    r3m1 = (-1) ** (3 * (p - 1) // 4)
    S_all = gr ** 2 * (r3m1 * gr3) ** 2 * ge ** 2
    S0_diag = N_match * (n - 1)
    m6_pred = p * S0_diag - S_all
    cs = np.sqrt(n * m6)
    print(f"p={p}  A={abs(Ro + gr**2*ge)/max(abs(Ro),1)<1e-9}  "
          f"B={abs(Rm - p*gr*gr3/ge)/max(abs(Rm),1)<1e-9}")
    print(f"  m6/p^4={m6/p**4:.4f}  |m6-pred|/p^3.5="
          f"{abs(m6-m6_pred)/p**3.5:.4f}  |Rg|/CS={abs(Rg)/cs:.3f}")
    print(f"  |Expr|/p^3.5={abs(Expr)/p**3.5:.4f}  "
          f"C={abs(S)/(p**6*n**2.5):.4f}  "
          f"rec={abs(S - n**5*Expr)/max(abs(S),1):.1e}")


if __name__ == "__main__":
    for p in (29, 37, 53, 61, 101, 149, 173, 229, 269, 293, 373, 421):
        run(p)
