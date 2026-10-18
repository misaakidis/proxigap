"""o026tu -- the exact half at the answer rung's level 256, rung three, in its conductor-32 model (framework section 395).
Section 392: at level 256 the answer rung reads rung three, rank[e_(s+i)(E), e_(s+i+4)(E)]_(i=0,1,2) <= 1 (two minors) on 125-subsets
E of mu_256 with fewer than 61 antipodal pairs.  Model: conductor 32, size 13 = h - 3, every window start s = 0..7.

Claims.
  (1) [T] for every s the exact witnesses (two 31-bit proxy primes, after a first-turn filter over all 3465840 multisets) are exactly
          1120 = C(8, 3) x 20 configurations, three mu_4-cosets plus one free point (6 pairs, the model of 62 pairs); no witness has 5 or
          fewer pairs.
  (2) [P] if both virtual configurations A = W A_0 and B = W A_1 are paired at level one with U pair-free of odd size u, then |U_1| = 0 and
          L_U(X) = G_0(X^4) + s_1 X G_1(X^4): u = 1 is the mu_4-coset family (B is proportional to A, a witness at every s), u = 3 is
          impossible (e_3 = 0 would need a zero point), u = 5 needs e_2(U) = e_3(U) = 0, i.e. p_2 = p_1^2 and p_3 = p_1^3.
  (3) [T] no pair-free 5-subset of mu_N has e_2 = e_3 = 0 at N = 32 and 64 (scratch e23.py: none among 243984384 at N = 128).
  (4) [T] the ratio of the u = 1 family at s = 0 is gamma = e_4/e_0 = e_4 of the coset part, independent of the free point: at most
          56 distinct values on the 1120 witnesses.
Runtime: about 2 min.
"""
import collections
import itertools
import time

import numpy as np
from sympy import nextprime


def primes(N, k=2):
    q, out = 2**31, []
    while len(out) < k:
        q = nextprime(q)
        if (q - 1) % N == 0:
            out.append(q)
    return out


def power_table(p, N):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // N, p)
        if pow(r, N // 2, p) != 1:
            break
    return np.array([pow(r, m, p) for m in range(N)], dtype=np.int64)


def census_multisets(h, t):
    mask = (1 << h) - 1

    def clmul_vec(A, c):
        r = np.zeros_like(A)
        for k in range(h):
            if (c >> k) & 1:
                r ^= (A << k) & mask
        return r

    def ypow(m):
        v = 1
        for b in range(h.bit_length()):
            if (m >> b) & 1:
                v = int(clmul_vec(np.array([v], dtype=np.uint64), 1 | (1 << (1 << b)))[0])
        return v

    Y = [ypow(m) for m in range(h)]
    W = t + 3
    states = {0: np.zeros((1, W), dtype=np.uint64)}
    states[0][0, 0] = 1
    for m in range(h):
        new = {}
        remaining = h - 1 - m
        for sz, P in states.items():
            for c in (0, 1, 2):
                s2 = sz + c
                if s2 > t or t - s2 > 2 * remaining:
                    continue
                Q = P
                for _ in range(c):
                    Q2 = Q.copy()
                    Q2[:, 1:t + 1] ^= clmul_vec(Q[:, :t], Y[m])
                    Q = Q2
                if c == 1:
                    Q = Q.copy()
                    Q[:, t + 1] |= np.uint64(1 << m)
                if c == 2:
                    Q = Q.copy()
                    Q[:, t + 2] |= np.uint64(1 << m)
                new.setdefault(s2, []).append(Q)
        states = {sz: np.concatenate(v, axis=0) for sz, v in new.items()}

    def clmul_cols(A, B):
        r = np.zeros_like(A)
        for k in range(h):
            r ^= np.where((B >> k) & 1, (A << k) & mask, 0).astype(A.dtype)
        return r

    return states[t], clmul_cols


def exact_records(EXP, p, pw, t):
    X = pw[EXP]
    R = np.zeros((EXP.shape[0], t + 1), dtype=np.int64)
    R[:, 0] = 1
    for k in range(EXP.shape[1]):
        for j in range(min(k + 1, t), 0, -1):
            R[:, j] = (R[:, j] + X[:, k] * R[:, j - 1]) % p
    return R


def run():
    t0 = time.time()
    h, t = 16, 13
    N = 2 * h
    E, clmul_cols = census_multisets(h, t)
    assert E.shape[0] == 3465840
    PR = [(p, power_table(p, N)) for p in primes(N)]
    per_s = {}
    ratio_vals = None
    for s in range(0, t - 6 + 1):
        M1 = clmul_cols(E[:, s], E[:, s + 5]) ^ clmul_cols(E[:, s + 1], E[:, s + 4])
        M2 = clmul_cols(E[:, s + 1], E[:, s + 6]) ^ clmul_cols(E[:, s + 2], E[:, s + 5])
        rows = []
        for i in np.nonzero((M1 == 0) & (M2 == 0))[0]:
            sm, dm = int(E[i, t + 1]), int(E[i, t + 2])
            sing = [c for c in range(h) if (sm >> c) & 1]
            dbl = [c for c in range(h) if (dm >> c) & 1]
            for sh in itertools.product((0, 1), repeat=len(sing)):
                rows.append(dbl + [c + h for c in dbl] + [c + h * b for c, b in zip(sing, sh)])
        EXP = np.array(rows, dtype=np.int64)
        ok = np.ones(EXP.shape[0], dtype=bool)
        for p, pw in PR:
            R = exact_records(EXP, p, pw, t)
            ok &= ((R[:, s] * R[:, s + 5] - R[:, s + 1] * R[:, s + 4]) % p == 0) & ((R[:, s + 1] * R[:, s + 6] - R[:, s + 2] * R[:, s + 5]) % p == 0)
        wit = EXP[ok]
        kinds = collections.Counter()
        for Ew in wit:
            S = set(Ew.tolist())
            npairs = sum(1 for x in S if x < h and x + h in S)
            mu4 = sum(1 for c in range(8) if all(((c + 8 * j) % 32) in S for j in range(4)))
            kinds[(npairs, mu4)] += 1
        per_s[s] = dict(kinds)
        if s == 0:
            p, pw = PR[0]
            R = exact_records(wit, p, pw, t)
            ratio_vals = len(set((R[:, 4] * pow(1, -1, p) % p).tolist()))
    assert all(v == {(6, 3): 1120} for v in per_s.values()), per_s  # (1)
    assert ratio_vals <= 56, ratio_vals  # (4)
    # (3)
    for N2 in (32, 64):
        h2 = N2 // 2
        PR2 = [(p, power_table(p, N2)) for p in primes(N2)]
        classes = np.array(list(itertools.combinations(range(h2), 5)), dtype=np.int64)
        sheets = np.array(list(itertools.product((0, 1), repeat=5)), dtype=np.int64)
        hits = 0
        for i0 in range(0, classes.shape[0], 20000):
            EXP = (classes[i0:i0 + 20000][:, None, :] + h2 * sheets[None, :, :]).reshape(-1, 5)
            ok = np.ones(EXP.shape[0], dtype=bool)
            for p, pw in PR2:
                R = exact_records(EXP, p, pw, 3)
                ok &= (R[:, 2] == 0) & (R[:, 3] == 0)
            hits += int(ok.sum())
        assert hits == 0, (N2, hits)
    print(f"(1) rung three at conductor 32, size 13: for every s = 0..7 the exact witnesses are 1120, all 3 mu_4-cosets + 1 point; "
          f"(3) no pair-free 5-set with e_2 = e_3 = 0 at N = 32, 64; (4) u = 1 family at s = 0: {ratio_vals} distinct ratios")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
