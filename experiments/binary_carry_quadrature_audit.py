#!/usr/bin/env python3
"""Audit for section 33 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

For T = {zeta^(a_t)} on the unit circle, theta_t = 2 pi a_t / N, n = |T|, put

    G(phi) = prod over t of sin((phi - theta_t)/2).

G is real, changes sign exactly at T, and e_j(T) is, up to a unit and the
factor 2^n, its Fourier coefficient at the frequency f = j - n/2.

Claims asserted (floating point; margins stated in the code):

  1. |e_j(T)| = 2^n |mean of G(phi) e^(-i f phi)| on 300 random sets.
  2. Flip identity: the derivative of mean(G e^(-i f phi)) in theta_t is -1/2
     times the same mean for the set with theta_t replaced by theta_t - pi.
  3. Positive quadrature criterion.  Let K = max(j, n-j).  If a measure with
     non-negative weights integrates every trigonometric polynomial of
     degree <= K as Lebesgue measure does, and it is carried by the set
     where V = G cos(f phi + psi) has one sign, and it charges a point where
     V != 0, then e_j(T) != 0.
     (a) Equal weights on M > K equally spaced nodes: at N = 16 it certifies
         every middle coefficient (j = 4) of the 192 complete sections that
         lie in no open half circle.
     (b) Weights found by linear programming on a grid of 1024 points:
         at N = 16 it certifies every instance (T, j), j <= n/2, of the
         pair-free sets of sizes 6, 7 in no open half circle that (a) with
         the scratch parameters did not reach (192 instances), and at N = 32
         it certifies the middle coefficient j = 8 of 12 seeded complete
         sections in no open half circle.
     (c) Soundness: neither form certifies any of the 116 zeros among the
         subsets of Z/16 of size <= 4.

Longer scratch runs (same code, larger parameters): the equal-weight form
certifies none of the 716 zeros among subsets of Z/16 of size <= 6 and 3,968
of the 4,160 instances (T, j <= n/2) over the 1,344 pair-free sets in no open
half circle; the linear-programming form certifies none of the 212 zeros
among subsets of Z/16 of size <= 5, and at N = 32 (12 seeded sets of each
size 6, 8, ..., 16, every j <= n/2) it certifies 386 of 396 instances: all
252 with j >= 3, and all but 10 with j = 1, 2.

Runtime: about one minute.  Requires numpy and scipy.
"""
import itertools
import math
import random
import sys

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import binary_carry_coincidence_audit as base  # noqa: E402


def G_values(theta, phi):
    return np.prod(np.sin((phi[..., None] - theta) / 2), axis=-1)


def equal_weight(N, T, j, m_max=40, n_off=240, n_psi=48):
    n = len(T)
    f = j - n / 2
    for a in range(1, N, 2):
        theta = np.array(sorted((a * t) % N for t in T)) * 2 * math.pi / N
        for M in range(max(j, n - j) + 1, m_max + 1):
            offs = (np.arange(n_off) + 0.5) / n_off * (2 * math.pi / M)
            phi = offs[:, None] + (np.arange(M) * 2 * math.pi / M)[None, :]
            G = G_values(theta, phi)
            psis = [0.0] if f == 0 else np.arange(n_psi) * math.pi / n_psi
            for psi in psis:
                V = G * np.cos(f * phi + psi)
                lo, hi = V.min(axis=1), V.max(axis=1)
                if (((lo > -1e-12) & (hi > 1e-9))
                        | ((hi < 1e-12) & (lo < -1e-9))).any():
                    return True
    return False


def lp_weights(N, T, j, grid=1024, n_psi=12):
    n = len(T)
    f = j - n / 2
    K = max(j, n - j)
    phi = (np.arange(grid) + 0.5) * 2 * math.pi / grid
    ks = np.arange(1, K + 1)
    for a in range(1, N, 2):
        theta = np.array(sorted((a * t) % N for t in T)) * 2 * math.pi / N
        G = G_values(theta, phi)
        psis = [0.0] if f == 0 else [i * math.pi / n_psi for i in range(n_psi)]
        for psi in psis:
            V = G * np.cos(f * phi + psi)
            for sg in (1, -1):
                idx = np.where(sg * V > 0)[0]
                if len(idx) < 2 * K + 1:
                    continue
                p = phi[idx]
                A = np.vstack([np.ones(len(idx))]
                              + [np.cos(k * p) for k in ks]
                              + [np.sin(k * p) for k in ks])
                b = np.zeros(2 * K + 1)
                b[0] = 1
                r = linprog(-sg * V[idx], A_eq=A, b_eq=b, bounds=(0, None),
                            method="highs")
                if r.status == 0 and -r.fun > 1e-9:
                    return True
    return False


def coefficient(theta, f, grid=4096):
    phi = np.arange(grid) * 2 * math.pi / grid
    return np.mean(G_values(theta, phi) * np.exp(-1j * f * phi))


def main():
    rng = random.Random(33)

    # 1: G carries the coefficients
    for _ in range(300):
        N = rng.choice((16, 32, 64))
        n = rng.randint(2, 10)
        T = rng.sample(range(N), n)
        x = np.exp(2j * math.pi * np.array(T) / N)
        e = np.poly(-x)                      # e[j] = e_j(x)
        theta = 2 * math.pi * np.array(T) / N
        for j in range(n + 1):
            c = coefficient(theta, j - n / 2)
            assert abs(abs(e[j]) - 2 ** n * abs(c)) < 1e-7 * (1 + abs(e[j]))
    print("1. |e_j| = 2^n |Fourier coefficient of G at j - n/2|: 300 sets")

    # 2: the flip identity
    for _ in range(200):
        n = rng.randint(2, 9)
        theta = np.array([rng.uniform(0, 2 * math.pi) for _ in range(n)])
        t = rng.randrange(n)
        f = rng.randint(0, n) - n / 2
        h = 1e-5
        up, dn, fl = theta.copy(), theta.copy(), theta.copy()
        up[t] += h
        dn[t] -= h
        fl[t] -= math.pi
        deriv = (coefficient(up, f) - coefficient(dn, f)) / (2 * h)
        assert abs(deriv + 0.5 * coefficient(fl, f)) < 1e-7
    print("2. d/d theta_t of the coefficient = -1/2 coefficient of the "
          "flipped set: 200 cases")

    # 3a: equal weights, middle coefficient of complete sections at N = 16
    N = 16
    hard = [T for T in base.pair_free_sets(N)
            if len(T) >= 3 and not base.in_semicircle(N, T)]
    sections = [T for T in hard if len(T) == 8]
    assert len(sections) == 192
    assert all(equal_weight(N, T, 4) for T in sections)
    print("3a. equal-weight rule certifies e_4 for all 192 complete sections "
          "at N=16 in no open half circle")

    # 3b: linear programming where the scratch equal-weight run stopped
    left = 0
    for T in hard:
        if len(T) in (6, 7):
            j = {6: 3, 7: 2}[len(T)]
            if not equal_weight(N, T, j, m_max=24, n_off=120, n_psi=24):
                left += 1
                assert lp_weights(N, T, j), (T, j)
    print(f"3b. linear-programming rule certifies the {left} instances at "
          f"N=16 left by the equal-weight rule")
    rng2 = random.Random(7)
    done = 0
    while done < 12:
        T = sorted(c + (16 if rng2.random() < 0.5 else 0) for c in range(16))
        if base.in_semicircle(32, T):
            continue
        assert lp_weights(32, T, 8), T
        done += 1
    print("    and e_8 for 12 seeded complete sections at N=32")

    # 3c: soundness on true zeros
    zeros = 0
    for s in range(2, 5):
        for T in itertools.combinations(range(N), s):
            e = base.esym(N, T, s)
            for j in range(1, s):
                if not any(e[j]):
                    zeros += 1
                    assert not equal_weight(N, list(T), j, m_max=16,
                                            n_off=60, n_psi=12), (T, j)
                    assert not lp_weights(N, list(T), j, grid=512,
                                          n_psi=6), (T, j)
    assert zeros == 116
    print(f"3c. neither rule certifies any of the {zeros} zeros among "
          f"subsets of Z/16 of size <= 4")
    print("PASS")


if __name__ == "__main__":
    main()
