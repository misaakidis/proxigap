#!/usr/bin/env python3
"""cA06 -- the flip operator of e_3 and the perturbation conjecture (section CA12 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).
Runtime about 2 s.

A = F_2[Z/M] = F_2[w]/w^M, M = N/2, t = M - 2 (so t = 2 mod 4), sigma_3: g -> g^3, Fr: b -> b^2.

Claims asserted:

 (1) [P] For the window e_3 the flip operator of any histogram n of size t (CA9(b), CA10(a)) is
         l_n = (sigma_3 - 1) + delta_n + alpha_n Fr,   delta_n = 1 + ebar_2(n),  alpha_n = ebar_1(n) = sum of the odd-multiplicity points,
     with delta_n, alpha_n in wA (because C(t,2) is odd and t is even).  Checked against C_n(g^r) on random folds at N = 32, 64.
 (2) [P] dim ker(sigma_3 - 1) = 2 log2 M - 1 (the <3>-orbits on Z/M).
 (3) [M] dim ker l_F <= 2 log2 M - 1 on random folds at N = 32, 64, 128, and dim ker((sigma_3 - 1) + delta + alpha Fr) <= 2 log2 M - 1 for
     random delta, alpha in wA, with equality attained; exhaustively over all 2^14 pairs (delta, alpha) at M = 8 the maximum is 5 = 2 log2 M - 1.
     (The perturbation conjecture of CA12: dim ker((sigma_3 - 1) + delta + alpha Fr) <= 2 log2 M - 1 for all delta, alpha in wA.)
     [X] (CA13(e), harness cA07 claim (4)): the conjecture is false -- delta = 0, alpha = g^7 + g^9 at M = 16 gives kernel 8, and a fold
     realises it; the samples above miss it.  The kernel that enters the count, on V_S1, stays small (<= 3 at N = 16, <= 5 at N = 32).

The prize is not proved.
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA02_char2_descent import rot  # noqa: E402
from cA04_window_newton import rankF2, random_fold, ebars, mulA  # noqa: E402


def operator_columns(M, delta, alpha):
    return [rot(1, 3 * r % M, M) ^ rot(1, r, M) ^ mulA(delta, rot(1, r, M), M) ^ mulA(alpha, rot(1, 2 * r % M, M), M)
            for r in range(M)]


def C_columns(E, M, t):
    """C_F(g^r) = ebar_2 g^r + ebar_1 g^{2r} + g^{3r} for the single window e_3"""
    return [mulA(E[2], rot(1, r, M), M) ^ mulA(E[1], rot(1, 2 * r % M, M), M) ^ rot(1, 3 * r % M, M) for r in range(M)]


def wpowers(M):
    p = [1]
    for _ in range(1, M):
        p.append(mulA(p[-1], 0b11, M))     # w = 1 + g
    return p


def valuation_ge1(x, M):
    # augmentation = parity of the number of g-basis terms
    return bin(x).count("1") % 2 == 0


def check():
    rng = random.Random(5)
    for M in (16, 32):
        t = M - 2
        for _ in range(60):
            fold = random_fold(M, t, rng)
            E = ebars(fold, M, t)
            delta, alpha = 1 ^ E[2], E[1]
            assert valuation_ge1(delta, M) and valuation_ge1(alpha, M)
            assert alpha == sum(1 << r for r in range(M) if fold[r] == 1)
            assert operator_columns(M, delta, alpha) == C_columns(E, M, t)
    print("(1) e_3: l_F = (sigma_3 - 1) + (1 + ebar_2) + ebar_1 Fr, both coefficients in wA, on random folds at N = 32, 64")
    for M in (16, 32, 64):
        low = 2 * (M.bit_length() - 1) - 1
        assert M - rankF2(operator_columns(M, 0, 0)) == low
        orbits = set()
        for r in range(M):
            o = frozenset((r * pow(3, k, M)) % M for k in range(M))
            orbits.add(o)
        assert len(orbits) == low
    print("(2) dim ker(sigma_3 - 1) = number of <3>-orbits on Z/M = 2 log2 M - 1 for M = 16, 32, 64")
    for M, nf, npert in ((16, 300, 400), (32, 300, 300), (64, 120, 120)):
        t = M - 2
        low = 2 * (M.bit_length() - 1) - 1
        worst_fold = max(M - rankF2(C_columns(ebars(random_fold(M, t, rng), M, t), M, t)) for _ in range(nf))
        W = wpowers(M)
        worst_pert = 0
        for _ in range(npert):
            d = 0
            a = 0
            for i in range(1, M):
                if rng.random() < 0.5:
                    d ^= W[i]
                if rng.random() < 0.5:
                    a ^= W[i]
            worst_pert = max(worst_pert, M - rankF2(operator_columns(M, d, a)))
        assert worst_fold <= low and worst_pert <= low, (M, worst_fold, worst_pert)
        print("(3) N = %d: max dim ker l_F over %d random folds = %d <= %d; over %d random (delta, alpha) in wA: %d"
              % (2 * M, nf, worst_fold, low, npert, worst_pert))


def check_exhaustive_m8():
    M, W, mx = 8, wpowers(8), 0
    for dm in range(1 << 7):
        for am in range(1 << 7):
            d = a = 0
            for i in range(7):
                if dm >> i & 1:
                    d ^= W[i + 1]
                if am >> i & 1:
                    a ^= W[i + 1]
            mx = max(mx, M - rankF2(operator_columns(M, d, a)))
    assert mx == 5
    print("(3) M = 8: over all 2^14 pairs (delta, alpha) in wA the largest kernel is 5 = 2 log2 M - 1")


if __name__ == "__main__":
    check()
    check_exhaustive_m8()
    print("cA06: all claims hold.")
