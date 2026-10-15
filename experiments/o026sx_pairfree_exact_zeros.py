"""o026sx -- exact rigidity of small pair-free sets: at conductor 32, over ALL pair-free e-subsets of mu_32 (one vertex per antipodal pair,
e = 4, 6, 8; 29120, 512512 and 3294720 sets), no record e_j(T), 1 <= j <= e-1, vanishes exactly in Z[zeta_32] (exact integer arithmetic in
Z^16 mod x^16 + 1).  Every exact zero of a record needs an antipodal pair or a larger set: Lam-Leung's balance (framework section 263,
Theorem 1) holds at every layer for sets of size at most 8, not only at layer 1.  This is check A of framework section 272 (places note
section 52); the resonance scan of check B (primes 1 mod 64 up to 3500, 2^22 sheet patterns each) is a scratch run reported there.

Claims.
  (1) [T] e = 4: 29120 pair-free sets, 0 exact zeros at layers 1..3.
  (2) [T] e = 6: 512512 sets, 0 exact zeros at layers 1..5.
  (3) [T] e = 8: 3294720 sets, 0 exact zeros at layers 1..7.
Runtime: about 3 min.
"""
import itertools
import time

import numpy as np

n, h = 32, 16


def mult_matrices():
    M = np.zeros((n, h, h), dtype=np.int32)
    for a in range(n):
        s, b = (1 if a < h else -1), a % h
        for i in range(h):
            j = i + b
            if j < h:
                M[a, j, i] = s
            else:
                M[a, j - h, i] = -s
    return M


def exact_zero_counts(e, M):
    combs = np.array(list(itertools.combinations(range(h), e)), dtype=np.int64)
    sheets = np.array([[(m >> k) & 1 for k in range(e)] for m in range(2 ** e)], dtype=np.int64)
    A_all = (combs[:, None, :] + h * sheets[None, :, :]).reshape(-1, e)
    S = A_all.shape[0]
    zeros = np.zeros(e + 1, dtype=np.int64)
    for st in range(0, S, 200000):
        A = A_all[st:st + 200000]
        m = A.shape[0]
        C = np.zeros((m, e + 1, h), dtype=np.int32)
        C[:, 0, 0] = 1
        for k in range(e):
            Mk = M[A[:, k]]
            for j in range(e, 0, -1):
                C[:, j, :] += np.einsum('mij,mj->mi', Mk, C[:, j - 1, :])
        zeros += (~C.any(axis=2)).sum(axis=0)
    return S, zeros


def run():
    t0 = time.time()
    M = mult_matrices()
    expected = {4: 29120, 6: 512512, 8: 3294720}
    for e in (4, 6, 8):
        S, zeros = exact_zero_counts(e, M)
        assert S == expected[e], (e, S)
        assert all(zeros[j] == 0 for j in range(1, e)), (e, zeros)
        print(f"e = {e}: {S} pair-free sets, exact zeros per layer {list(int(z) for z in zeros[1:e])}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
