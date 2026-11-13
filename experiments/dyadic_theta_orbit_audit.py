#!/usr/bin/env python3
"""Audit for section 17 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.

Signed singles as an ideal lattice.  d = N/2, J = odd exponents, g of order
N in F_p.  For c in {-1,0,1}^d put C(X) = sum c_v X^v; the odd power-sum
conditions p_j(A) = 0 (j in J) on a set A with signed-singles vector c are
C(g^j) = 0 mod p, i.e. c lies in the lattice a = prod_j (p, zeta - g^j).
The dual vectors are w(xi) = (f_xi(g^v)/p mod 1)_v, xi in F_p^|J|, and the
ternary count of weight s is

    T_s = p^-|J| sum over xi of e_s(2 cos 2 pi w_v(xi)).

Claims asserted (numpy):

  1. The Fourier formula equals direct enumeration of {-1,0,1}^8 at N = 16,
     p = 97, 113, 193, J = (1, 3).
  2. At N = 32, J = (1, 3), p = 97, 193, 257, 353: every T_s, s >= 1, is a multiple of
     32 (rotation c -> zeta c, a negacyclic shift, acts freely).
  3. The theta mechanism is falsified there: the shortest nonzero dual
     vector has torus length > 0.5 at every one of these primes, and at
     s = 8 the 128 shortest dual vectors carry less than three quarters of
     the deviation T_s - C(d,s) 2^s / p^2 (less than a third at p = 97, 193;
     at p = 97 with the wrong sign).
  4. Orbit counts T_s/32 are consistent with Poisson at the random-model
     mean C(d,s) 2^s / (32 p^2): over the entries with mean >= 0.3 at these
     four primes, sum (k - lam)^2 / lam is within 2 sqrt(2n) of n.
     (A scratch run over all 14 primes p = 1 mod 32 below 1500 gives 15.8
     over 13 entries.)

Runtime: about half a minute.  Requires numpy.
"""
import itertools
import math
from math import comb

import numpy as np


def gen(N, p):
    for a in range(2, p):
        g = pow(a, (p - 1) // N, p)
        if pow(g, N // 2, p) == p - 1:
            return g


def fourier(N, p, J):
    d = N // 2
    g = gen(N, p)
    pts = [pow(g, v, p) for v in range(d)]
    pw = np.array([[pow(x, j, p) for x in pts] for j in J], dtype=np.int64)
    grids = np.meshgrid(*[np.arange(p, dtype=np.int64)] * len(J), indexing="ij")
    XI = np.stack([gg.ravel() for gg in grids], axis=1)
    w = (XI @ pw) % p / p
    Cm = 2 * np.cos(2 * np.pi * w)
    E = np.zeros((Cm.shape[0], d + 1))
    E[:, 0] = 1
    for v in range(d):
        E[:, 1:] = E[:, 1:] + E[:, :-1] * Cm[:, v:v + 1]
    tor = np.minimum(w, 1 - w)
    norm = np.sqrt((tor ** 2).sum(1))
    return E, norm


def main():
    J = (1, 3)
    # 1. Fourier formula vs enumeration at N = 16
    for p in (97, 113, 193):
        N, d = 16, 8
        E, _ = fourier(N, p, J)
        T = np.rint(E.sum(0) / p ** len(J)).astype(int)
        g = gen(N, p)
        direct = [0] * (d + 1)
        for c in itertools.product((-1, 0, 1), repeat=d):
            if all(sum(cv * pow(g, j * v, p) for v, cv in enumerate(c)) % p == 0
                   for j in J):
                direct[sum(1 for cv in c if cv)] += 1
        assert list(T) == direct, (p, list(T), direct)
    print("1. T_s = p^-|J| sum_xi e_s(2cos 2 pi w) matches enumeration at N=16")

    N, d = 32, 16
    chi, n = 0.0, 0
    for p in (97, 193, 257, 353):
        E, norm = fourier(N, p, J)
        T = E.sum(0) / p ** 2
        Ti = np.rint(T).astype(int)
        assert np.allclose(T, Ti, atol=1e-6)
        assert Ti[0] == 1 and all(t % 32 == 0 for t in Ti[1:])    # 2
        order = np.argsort(norm[1:]) + 1
        assert norm[order[0]] > 0.5                               # 3
        s = 8
        dev = Ti[s] - comb(d, s) * 2 ** s / p ** 2
        k128 = E[order[:128], s].sum() / p ** 2
        assert abs(k128) < 0.75 * abs(dev), (p, dev, k128)
        if p in (97, 193):
            assert abs(k128) < abs(dev) / 3, (p, dev, k128)
        for s in range(2, d // 2 + 1):
            lam = comb(d, s) * 2 ** s / p ** 2 / 32
            if lam >= 0.3:
                k = Ti[s] / 32
                chi += (k - lam) ** 2 / lam
                n += 1
        print(f"   p={p}: shortest dual {norm[order[0]]:.3f}; s=8 deviation "
              f"{dev:+.1f}, 128 shortest dual vectors {k128:+.1f}")
    assert abs(chi - n) <= 2 * math.sqrt(2 * n), (chi, n)
    print("2-3. counts are multiples of 32; no short dual vectors; the "
          "shortest 128 do not carry the deviation")
    print(f"4. orbit counts: sum (k-lam)^2/lam = {chi:.1f} over n = {n} "
          f"entries (Poisson)")
    print("PASS")


if __name__ == "__main__":
    main()
