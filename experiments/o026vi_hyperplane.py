#!/usr/bin/env python3
"""
o026vi — Conjecture L for hyperplanes: the recursion, the symmetric (easy) direction, and the exact existence criterion for coordinate
hyperplanes (round note §202; results by lane G).

Runtime: about 30 s.

Setting.  A hyperplane W_c = {sigma : <c, sigma> = 0} in the coefficient coordinates of degree-t polynomials, i.e. one linear relation
sum_k c_k e_k(T) = 0 on t-subsets T of mu_N, N = 2^m; q = (1 - zeta) the prime above 2.

Claims.
(1) [P] Recursion.  With T = T_e ⊔ zeta T_o and S^i c = (c_{k+i})_k, <c, e(T)> = sum_i zeta^i e_i(T_o) <S^i c, e(T_e)>, so one hyperplane becomes two
    conditions over Q(zeta_{N/2}), bilinear in (e(T_o), e(T_e)); for a frozen odd class it is a linear system of codimension <= 2 on e(T_e).
    The recursion closes in the class of Conjecture L but does not terminate a count (the sum over T_o has 2^{N/2} terms).
(2) [P] Coordinate hyperplanes: e_j has a characteristic-0 zero on t-subsets of mu_N iff C(t, j) is even.  Only if: every point is
    1 mod q, so e_j(T) = C(t, j) mod q.  If: Lucas gives a bit b of j absent from t; with M = 2^{b+1}, j mod M > t mod M, and q cosets of
    mu_M plus r = t mod M free points have e_j = 0 (the coset part's generating polynomial is a polynomial in z^M).  Checked: every (t, j) at
    N = 16 by exhaustion, and the constructed padded coset zero exactly at N = 32 and 64 for every (t, j) with C(t, j) even, t <= 24.
(3) [P] General integer hyperplanes: if sum_k c_k C(t, k) is odd there is no zero (same reduction mod q).  Checked on 300 random integer
    c at N = 16 by exhaustion over all t-sets.
(4) [D] The hard direction is anti-concentration with exponential savings.  The sporadic zeros of e_{t/2} found by the peer session (round
    note §198.3, about 2^{0.36N}) are value coincidences between an exponential ratio map on antipodal bulks and a polynomial-size set of
    four-point values, so "non-symmetric zeros <= 2^{o(N)}" is false and Conjecture L must be stated as <= N^{O(1)} max_H |Div_t ∩ W^H|.

The prize is not proved.
"""
import itertools
import math
import random

import numpy as np


def esyms(A, N, jmax=None):
    jmax = len(A) if jmax is None else jmax
    r = np.zeros((jmax + 1, N), dtype=np.int64)
    r[0, 0] = 1
    for a in A:
        r[1:] = r[1:] + np.roll(r[:-1], a, axis=1)
    return r[:, : N // 2] - r[:, N // 2:]


def all_e16():
    N = 16
    S = np.arange(1 << N, dtype=np.int64)
    bits = ((S[:, None] >> np.arange(N)) & 1).astype(np.int8)
    hist = np.zeros((len(S), N + 1, N), dtype=np.int32)
    hist[:, 0, 0] = 1
    for a in range(N):
        m = bits[:, a].astype(bool)
        sub = hist[m]
        sub[:, 1:, :] += np.roll(sub[:, :-1, :], a, axis=2)
        hist[m] = sub
    return bits.sum(1), hist[:, :, : N // 2] - hist[:, :, N // 2:]


def padded_zero(N, t, j):
    """the construction of (2): q cosets of mu_M plus r free points, M = 2^{b+1} for a bit b of j absent from t"""
    b = next(b for b in range(N.bit_length()) if (j >> b) & 1 and not (t >> b) & 1)
    M = 2 ** (b + 1)
    q, r = divmod(t, M)
    assert j % M > t % M
    reps = list(range(q))                         # coset reps c, cosets {c + k N/M}
    A = [c + k * (N // M) for c in reps for k in range(M)]
    free = [x for x in range(N) if x not in A][: r]
    A = A + free
    assert len(set(A)) == t
    return A


def main():
    size, E = all_e16()
    N = 16
    for t in range(1, N):
        sel = size == t
        for j in range(1, t + 1):
            has = bool((~np.any(E[sel, j], axis=1)).any())
            assert has == (math.comb(t, j) % 2 == 0), (t, j)
    print("(2) N=16: e_j has a zero on t-sets iff C(t, j) is even, every (t, j)")
    for N in (32, 64):
        n = 0
        for t in range(1, min(N - 1, 25)):
            for j in range(1, t + 1):
                if math.comb(t, j) % 2 == 0:
                    A = padded_zero(N, t, j)
                    assert not esyms(A, N, j)[j].any(), (N, t, j)
                    n += 1
        print("(2) N=%d: the padded coset construction gives an exact zero for all %d (t, j) with C(t, j) even, t <= 24" % (N, n))
    rnd = random.Random(202)
    N = 16
    checked = 0
    for _ in range(300):
        t = rnd.randrange(2, 14)
        c = [rnd.randrange(-2, 3) for _ in range(t + 1)]
        if sum(ck * math.comb(t, k) for k, ck in enumerate(c)) % 2 == 0:
            continue
        sel = size == t
        vals = sum(ck * E[sel, k].astype(np.int64) for k, ck in enumerate(c))
        assert np.all(np.any(vals, axis=1)), (t, c)
        checked += 1
    print("(3) N=16: %d random integer hyperplanes with odd sum c_k C(t, k), none has a zero" % checked)
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
