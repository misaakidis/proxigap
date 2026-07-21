#!/usr/bin/env python3
"""
spectral_lemma_check.py -- audit the dense-range spectral lemma.

LEMMA (to prove):  S := sum_{(t,u)!=(0,0)} |P(t,u)|^6  =  o(n^6),
   P(t,u) = sum_{a in mu_n} e_p(t a + u a^2),   p^{2/3+eps} < n < p^{3/4}.
(equivalently p^{-2}S = o(n^6/p^2) = o(N_3).)

Checks:
 (1) exact moment inputs:  sum|P|^2 = p^2 n,   sum|P|^4 = p^2 (2n^2 - n)  [=p^2 R_2]
 (2) the pointwise condition the interpolation route needs:  M := max_{!=0}|P|  vs  n^2/p
     (crude bound M^2 * sum_{!=0}|P|^4 = o(n^6)  <=>  M = o(n^2/p))
 (3) crude bound vs truth for S, both against the target n^6
 (4) which side of the REAL crossover the point is on: D_3 = 6n^3-9n^2+4n  vs  N_3 = n^6/p^2
     (the conclusion R_3=(1+o(1))N_3 requires N_3 >> D_3, i.e. n > 6^{1/3} p^{2/3})
"""
import numpy as np
from sympy import isprime, primitive_root


def Pgrid(p, n):
    g = int(primitive_root(p)); d = (p - 1) // n
    h = pow(g, d, p)
    a = np.array([pow(h, k, p) for k in range(n)], dtype=np.int64)
    asq = a * a % p
    w = np.exp(2j * np.pi / p)
    X = np.empty((p, p), dtype=np.float64)
    for u in range(p):
        V = np.zeros(p, dtype=np.complex128)
        V[a] = w ** ((u * asq) % p)
        col = np.fft.fft(V)
        X[:, u] = col.real ** 2 + col.imag ** 2      # |P(.,u)|^2
    return X


def audit(p, n):
    X = Pgrid(p, n)                      # X = |P|^2
    S2 = X.sum(); S4 = (X ** 2).sum(); S6 = (X ** 3).sum()
    m = X.copy(); m[0, 0] = 0.0
    M2 = m.max(); M = np.sqrt(M2)         # max_{!=0}|P|
    S4off = (m ** 2).sum() if False else (X ** 2).sum() - X[0, 0] ** 2
    S6off = S6 - X[0, 0] ** 3
    D3 = 6 * n ** 3 - 9 * n ** 2 + 4 * n
    N3 = n ** 6 / p ** 2
    crude = M2 * S4off
    tgt = float(n) ** 6
    print(f"n={n:>4} p={p:>6}  n=p^{np.log(n)/np.log(p):.3f}")
    print(f"   moments exact?  sum|P|^2={S2:.6g} vs p^2 n={p**2*n:.6g}"
          f"   |  sum|P|^4={S4:.6g} vs p^2(2n^2-n)={p**2*(2*n**2-n):.6g}")
    print(f"   M=max_{{!=0}}|P| = {M:.1f}   n^2/p = {n**2/p:.1f}   ratio M/(n^2/p) = {M/(n**2/p):.1f}"
          f"   [need <<1]   n*p^-1/54 = {n*p**(-1/54):.1f}")
    print(f"   S_off = {S6off:.4g}   crude=M^2*S4off = {crude:.4g}   target n^6 = {tgt:.4g}")
    print(f"   S_off/n^6 = {S6off/tgt:.3f}   crude/n^6 = {crude/tgt:.3f}   [both need ->0]")
    print(f"   D_3={D3:.4g}  N_3={N3:.4g}   N_3/D_3 = {N3/D3:.3f}   [need >>1 for the claim]"
          f"   crossover n > 6^(1/3)p^(2/3) = {6**(1/3)*p**(2/3):.0f}")
    print()


if __name__ == "__main__":
    for (p, n) in [(257, 64), (449, 64), (769, 128), (1153, 128), (3329, 256)]:
        if (p - 1) % n == 0 and isprime(p):
            audit(p, n)
    # the nominal window vs powers of two: is it ever nonempty at enumerable p?
    print("nominal window (6^{1/3}p^{2/3}, p^{3/4}) and powers of 2 inside:")
    for p in [3329, 12289, 65537, 786433, 5767169]:
        lo, hi = 6 ** (1 / 3) * p ** (2 / 3), p ** 0.75
        pw = [2 ** k for k in range(4, 30) if lo < 2 ** k < hi]
        print(f"   p={p:>9}  window=({lo:.0f}, {hi:.0f})  powers of 2 inside: {pw}")
