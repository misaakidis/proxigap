r"""Geometric series for the incidences.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 150.   [m]_p = 1 + p + ... + p^(m-1).
  GS1  ALL incidences between lines and the spaces W_T, exactly: for one T at the rung a (t = N - a) the lines that pierce W_T number  [t]_p * p^(t-1) * [a]_p  and the
       lines inside W_T number [t]_p [t-1]_p / [2]_p, out of [N]_p [N-1]_p / [2]_p lines.  Brute force over every line of P^3(F_17), (n, N) = (8, 4), a = 1, 2, 3.
       Consequence: the piercing probability is p^(1-a) (1 + O(1/p)): along the rungs the accidental incidences are a geometric series of ratio 1/p
  GS2  the SYMMETRIC incidences along the fold tower: a correlated agreement on R = a union of cosets of mu_M (coefficients constant on cosets), |R| = t + M < N, contributes
       exactly 1 + t/M incidences at the rung a, their certificates being pullbacks (R minus one coset): (16,4), a = 8: M = 1, 2, 4 gives 5, 3, 2 = 1 + t/2^i.
       The series stops at M = a, where |R| = N is no longer a constraint: there the line is the periodic line and carries n/M bad points, one per coset
"""
import sys, itertools, random, math
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006cd_control import wald_setup, all_lines
from ns1006a_section_free_frame import Dom
from ns1006cu_toy_game_16_8 import bad_points
q = lambda m, p: (p ** m - 1) // (p - 1)
def GS1():
    n, N, p = 8, 4, 17
    for a in (1, 2, 3):
        t = N - a; pts, E, inv = wald_setup(n, p, t); M = E.shape[0]; pierce = inside = lines = 0
        for U, W in all_lines(p):
            for s in range(0, len(U), 50000):
                u = U[s:s + 50000]; w = W[s:s + 50000]; B = u.shape[0]
                Lu = np.zeros((B, M, a), dtype=np.int64); Lw = np.zeros((B, M, a), dtype=np.int64)
                for i in range(a):
                    for j in range(t + 1):
                        Lu[:, :, i] += u[:, None, i + t - j] * E[None, :, j]; Lw[:, :, i] += w[:, None, i + t - j] * E[None, :, j]
                Lu %= p; Lw %= p
                zero = (Lu == 0).all(axis=2) & (Lw == 0).all(axis=2)
                minors = np.ones((B, M), dtype=bool)
                for i in range(a):
                    for j in range(i + 1, a): minors &= ((Lu[:, :, i] * Lw[:, :, j] - Lu[:, :, j] * Lw[:, :, i]) % p == 0)
                if a == 1: minors[:] = True
                inside += int(zero.sum()); pierce += int((minors & ~zero).sum()); lines += B
        nT = math.comb(n, t)
        assert lines == q(N, p) * q(N - 1, p) // q(2, p)
        assert pierce == nT * q(t, p) * p ** (t - 1) * q(a, p), (a, pierce)
        assert inside == nT * (q(t, p) * q(t - 1, p) // q(2, p) if t >= 2 else 0)
        print(f"PASS GS1  (8,4), p = 17, a = {a}: over all {lines} lines, piercing incidences = C(8,{t}) [t]_p p^(t-1) [a]_p = {pierce}; containments = {inside}; rate per (line, T) = {pierce/(lines*nT):.3e} ~ p^(1-a) = {p**(1-a):.3e}")
def GS2():
    p = 1179649; rng = random.Random(6)
    for (n, k, a, periods) in ((16, 4, 8, (1, 2, 4)), (16, 8, 4, (1, 2))):
        N = n - k; D = Dom(n, p, k, a); t = D.t; out = {}
        for Mper in periods:
            assert t + Mper < N                                                # the agreement set is a genuine constraint
            cos = lambda c: [(c + j * (n // Mper)) % n for j in range(Mper)]
            for _ in range(15):
                reps = rng.sample(range(n // Mper), (t + Mper) // Mper); R = [x for c in reps for x in cos(c)]; A = {}; B = {}
                for c in reps:
                    va, vb = rng.randrange(1, p), rng.randrange(1, p)
                    for x in cos(c): A[x], B[x] = va, vb
                u = [sum(A[x] * pow(D.pts[x], i, p) for x in R) % p for i in range(N)]; w = [sum(B[x] * pow(D.pts[x], i, p) for x in R) % p for i in range(N)]
                bp, ca = bad_points(D, u, w)
                assert ca == 0 and len(bp) == 1 + t // Mper
                assert all(any(set(T) == set(R) - set(cos(c)) for c in reps) for L in bp.values() for T in L)
            out[Mper] = 1 + t // Mper
        print(f"PASS GS2  (n,k,a) = ({n},{k},{a}), t = {t}: symmetric agreements of period M give 1 + t/M incidences, certificates = R minus one coset: {out}")
    D = Dom(16, p, 8, 4); N = 8                                                # the boundary M = a: |R| = t + M = N is no constraint, and the line is the periodic one
    u = [1, 0, 0, 0, 0, 0, 0, 0]; w = [0, 0, 0, 0, 1, 0, 0, 0]; bp, ca = bad_points(D, u, w)
    assert len(bp) == 4 and all(len(L) == 1 and {x % 4 for x in L[0]} == {L[0][0] % 4} for L in bp.values())
    print("PASS GS2  at M = a the agreement set fills the space (|R| = N): the series ends and the line is the periodic line (e_0, e_4), n/M = 4 bad points, one per coset of mu_4")
if __name__ == "__main__":
    GS1(); GS2()
