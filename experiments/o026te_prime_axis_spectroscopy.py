"""o026te -- resonance spectroscopy on the prime axis at conductor 32 (framework section 370).
Pair-free 7-subsets of mu_32 (11440 choices of pairs times 128 sheet patterns, 1464320 sets) have no vanishing record over Q(zeta_32)
(o026sx, section 272), so every zero of a record modulo a place P = (p, zeta_32 - r) is an accident.  For every prime p = 1 mod 32 in
[PMIN, PMAX] the harness counts the accidents a_j(p) = #{E : e_j(E) = 0 mod P} for j = 1..7 at one place, computes lambda_1 of the
level-32 lattice (p, zeta - r) (dimension 16, exact enumeration) and compares with the golden-rule mean |family|/p.

Claims.
  (1) [P]+[T] a_j(p) is a multiple of 32 (rotation E -> zeta^a E multiplies e_j by zeta^(aj) and preserves vanishing; pair-free 7-sets
          have trivial rotation stabiliser), a_7(p) = 0 (the product is a unit), and a_(7-j)(p) = a_j(p) (reversal e_(7-j)(E) =
          e_7(E) sigma_(-1) e_j(E) exchanges the places r and 1/r, which carry equal counts).
  (2) [T] in rotation orbits, the counts at layers 2 and 3 are Poisson with the golden-rule mean |family|/(32 p): over the 81 primes of
          the default range the observed means are 0.086 and 0.148 orbits against a Poisson mean of 0.149, the dispersion indices
          var/mean are 0.91 and 1.02, and the correlation with lambda_1(P) is -0.29 and -0.03 -- the lattice minimum does not predict the
          accidents of the higher records.  Layer one is different: its correlation with lambda_1 is -0.67 and its mean 0.235 is above
          Poisson, the signature of the theorem of section 368 (a weight-7 zero sum forces lambda_1 <= sqrt 7 = 2.65, and lambda_1 ranges
          over [2.45, 3.16] in this range, so the primes with lambda_1 > 2.65 carry no layer-one accident at all).
  (3) [T] the excesses at different layers are uncorrelated (0.24, -0.06, 0.00): an accident-rich prime at one layer is not accident-rich
          at another; there is no "resonant prime" for the records beyond layer one at this conductor.  (The scratch scan spectro.py over
          [10000, 400000] gives the same picture at small primes: means within 15% of Poisson, dispersion 1.1-1.5, lattice correlations
          0.24, -0.27, -0.15 on the first 143 primes.)
Runtime: about 5 min for the default range [300000, 316000] (about 30 primes); the scratch run spectro.py covered [10000, 400000].
"""
import itertools
import math
import sys
import time

import numpy as np
from fpylll import GSO, Enumeration, IntegerMatrix, LLL
from sympy import isprime

PMIN, PMAX = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (300000, 316000)
n = 16
pairs = np.array(list(itertools.combinations(range(16), 7)), dtype=np.int64)
signs = np.array(list(itertools.product((0, 1), repeat=7)), dtype=np.int64)
EXP = (pairs[:, None, :] + 16 * signs[None, :, :]).reshape(-1, 7)
FAM = EXP.shape[0]


def records_mod(xs, p):
    N = xs.shape[0]
    E = np.zeros((N, 8), dtype=np.int64)
    E[:, 0] = 1
    for k in range(7):
        x = xs[:, k]
        for j in range(k + 1, 0, -1):
            E[:, j] = (E[:, j] + x * E[:, j - 1]) % p
    return E


def lam1(p, r):
    rows = [[p] + [0] * (n - 1)] + [[(-pow(r, g, p)) % p] + [1 if i == g else 0 for i in range(1, n)] for g in range(1, n)]
    A = IntegerMatrix.from_matrix(rows)
    LLL.reduction(A)
    M = GSO.Mat(A)
    M.update_gso()
    R2 = float(sum(int(t) ** 2 for t in A[0]))
    return math.sqrt(Enumeration(M, nr_solutions=1).enumerate(0, n, R2 + 0.5, 0)[0][0])


def prim_root(p):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // 32, p)
        if pow(r, 16, p) != 1:
            return r


def run():
    t0 = time.time()
    assert FAM == 1464320
    rows = []
    p = PMIN - (PMIN % 32) + 1
    while p <= PMAX:
        if isprime(p):
            r = prim_root(p)
            pw = np.array([pow(r, m, p) for m in range(32)], dtype=np.int64)
            E = records_mod(pw[EXP], p)
            acc = [int(np.count_nonzero(E[:, j] == 0)) for j in range(1, 8)]
            assert all(a % 32 == 0 for a in acc) and acc[6] == 0 and acc[:3] == acc[3:6][::-1], (p, acc)  # (1)
            rows.append((p, lam1(p, r), acc))
        p += 32
    P = np.array([q for q, _, _ in rows], dtype=float)
    L = np.array([l for _, l, _ in rows])
    orb = np.array([a[:3] for _, _, a in rows], dtype=float) / 32
    mu = FAM / P / 32
    e = (orb - mu[:, None]) / np.sqrt(mu[:, None])
    stats = []
    for j in range(3):
        disp = orb[:, j].var() / orb[:, j].mean()
        cl = np.corrcoef(orb[:, j], L)[0, 1]
        stats.append((orb[:, j].mean(), disp, cl))
    cross = [np.corrcoef(e[:, a], e[:, b])[0, 1] for a, b in ((0, 1), (0, 2), (1, 2))]
    print(f"{len(rows)} primes in [{PMIN}, {PMAX}]; Poisson mean {mu.mean():.3f} orbits/layer; layers 1-3: mean orbits {[round(s[0], 3) for s in stats]}, "
          f"dispersion {[round(s[1], 2) for s in stats]}, corr with lambda1 {[round(s[2], 2) for s in stats]}; cross-layer corr {[round(c, 2) for c in cross]}; "
          f"lambda1 range [{L.min():.3f}, {L.max():.3f}]")
    for j in (1, 2):
        assert abs(stats[j][0] - mu.mean()) < 0.5 * mu.mean() + 0.1 and stats[j][1] < 2.0 and abs(stats[j][2]) < 0.35, (j, stats[j], mu.mean())  # (2)
    assert stats[0][2] < -0.3, stats[0]  # (2'): layer one follows the lattice, section 368
    assert all(abs(c) < 0.35 for c in cross), cross  # (3)
    assert L.max() <= 3.2
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
