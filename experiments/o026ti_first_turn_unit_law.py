"""o026ti -- the first-turn unit law of the rung-two minor, and the pairing lemma (framework section 381).
Unsigned configurations: multisets M of Z/h (h = N/2) with multiplicities at most two and |M| = t = h - 2 (the horizon model of o026tf
at conductor N = 2h: all 784 at h = 8, all 4343160 at h = 16); first-turn records in R = F_2[eps]/eps^h; the prize's minor is the
rung-two minor at offset two, D = e_n e_(n-3) + e_(n-2) e_(n-1) (n = t/2 + 1, characteristic two); e_1(M) = sum over the singles of y^m.

Claims.
  (1) [T] unit law: v(D(M)) = v(e_1(M)) for every multiset at h = 8 and h = 16, so D = e_1 * (unit) in the chain ring R, and in
          particular D(M) = 0 iff e_1(M) = 0 iff M has no singles (56 and 11440 multisets).
  (2) [P] consequence (the pairing lemma for the prize's minor): an exact zero of D(E) over Q(zeta_N) reduces modulo pi to a first-turn
          zero of D(M), hence, wherever (1) holds, E is a union of antipodal pairs; at conductors 16 and 32 the exact zero set of the untuned
          monomial pencil is exactly the paired stratum (o026tf), as (1) predicts.
  (3) [T] divisibility lemma: for every set S of even size 2 .. 8 in Z/16 (22818 sets) every odd record e_(2i+1)(S) has valuation at least
          v(e_1(S)), i.e. the odd part A_1 of the singles' locator lies in e_1(S) R[Y]; the even part carries no such constraint.
  (4) [P] the two-singles case in closed form: with singles {m_1, m_2} and doubles {c, d} at h = 8 the minor is
          e_1(M) * (b_1^2 + b_2)^2 with b_i the records of the doubles, and (b_1^2 + b_2)^2 = y^(2c+2d)(1 + y^(2(d-c)) + y^(-2(d-c))) has
          augmentation one, a unit (sympy over F_2[y]/(y^8 - 1)).
Runtime: about 1 min.
"""
import itertools
import sys
import time

import numpy as np
from sympy import GF, Poly, symbols


def census(h, t):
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
                v = int(clmul_vec(np.array([v], dtype=np.uint32), 1 | (1 << (1 << b)))[0])
        return v

    Y = [ypow(m) for m in range(h)]
    W = t + 2
    states = {0: np.zeros((1, W), dtype=np.uint32)}
    states[0][0, 0] = 1
    for m in range(h):
        new = {}
        remaining = h - 1 - m
        for s, P in states.items():
            for c in (0, 1, 2):
                s2 = s + c
                if s2 > t or t - s2 > 2 * remaining:
                    continue
                Q = P
                for _ in range(c):
                    Q2 = Q.copy()
                    Q2[:, 1:t + 1] ^= clmul_vec(Q[:, :t], Y[m])
                    Q = Q2
                if c == 1:
                    Q = Q.copy()
                    Q[:, t + 1] += 1
                new.setdefault(s2, []).append(Q)
        states = {s: np.concatenate(v, axis=0) for s, v in new.items()}
    return states[t], Y, mask


def clmul_cols(A, B, h, mask):
    r = np.zeros_like(A)
    for k in range(h):
        r ^= np.where((B >> k) & 1, (A << k) & mask, 0).astype(A.dtype)
    return r


def val(x, h):
    x = x.astype(np.int64)
    v = np.full(x.shape, h, dtype=np.int64)
    nz = x != 0
    v[nz] = np.log2(x[nz] & -x[nz]).astype(np.int64)
    return v


def run():
    t0 = time.time()
    counts = {}
    for h in (8, 16):
        t = h - 2
        n = t // 2 + 1
        E, Y, mask = census(h, t)
        singles = E[:, t + 1]
        D = clmul_cols(E[:, n], E[:, n - 3], h, mask) ^ clmul_cols(E[:, n - 2], E[:, n - 1], h, mask)
        assert np.array_equal(val(D, h), val(E[:, 1], h))  # (1)
        assert np.array_equal(D == 0, singles == 0)  # (1), (2)
        counts[h] = (E.shape[0], int((singles == 0).sum()))
    assert counts == {8: (784, 56), 16: (4343160, 11440)}, counts
    # (3) divisibility lemma at h = 16 over all even subsets of size 2..8
    h, mask = 16, (1 << 16) - 1

    def clmul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            a = (a << 1) & mask
            b >>= 1
        return r

    def ypow(m):
        v = 1
        for b in range(h.bit_length()):
            if (m >> b) & 1:
                v = clmul(v, 1 | (1 << (1 << b)))
        return v

    Y = [ypow(m) for m in range(h)]

    def v1(x):
        return h if x == 0 else (x & -x).bit_length() - 1

    checked = 0
    for u in (2, 4, 6, 8):
        for S in itertools.combinations(range(h), u):
            e = [1] + [0] * u
            for m in S:
                for j in range(u, 0, -1):
                    e[j] ^= clmul(e[j - 1], Y[m])
            v = v1(e[1])
            assert all(v1(e[i]) >= v for i in range(3, u, 2)), (S, e)  # (3)
            checked += 1
    assert checked == 22818
    # (4) two-singles closed form at h = 8 in F_2[y]/(y^8 - 1)
    y, X = symbols("y X")
    F2 = GF(2)
    mod = Poly(y**8 - 1, y, domain=F2)

    def red(p):
        return Poly(p, y, domain=F2).rem(mod)

    for (m1, m2, c, d) in ((0, 1, 2, 3), (1, 6, 2, 5), (3, 7, 0, 4), (2, 5, 1, 6)):
        A = Poly((1 + y**m1 * X) * (1 + y**m2 * X), X)
        B = Poly((1 + y**c * X) * (1 + y**d * X), X)
        L = (A * B * B)
        e = [red(cf) for cf in L.all_coeffs()[::-1]] + [Poly(0, y, domain=F2)] * 4
        Dm = red((e[4] * e[1] + e[2] * e[3]).as_expr())
        b1, b2 = red(y**c + y**d), red(y**(c + d))
        rhs = red((red(y**m1 + y**m2) * (b1 * b1 + b2) * (b1 * b1 + b2)).as_expr())
        assert Dm == rhs, (m1, m2, c, d)  # (4)
        unit = red(((b1 * b1 + b2) * (b1 * b1 + b2)).as_expr())
        assert sum(int(k) for k in unit.all_coeffs()) % 2 == 1  # augmentation one: a unit
    print(f"unit law v(D) = v(e_1) on all {counts[8][0]} multisets at h = 8 and all {counts[16][0]} at h = 16; zeros = no-singles multisets "
          f"({counts[8][1]}, {counts[16][1]}); odd records above v(e_1) on all 22818 even subsets of Z/16; two-singles closed form verified")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
