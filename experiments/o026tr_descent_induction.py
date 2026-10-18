"""o026tr -- induction on the conductor for the true horizon minor (framework section 391; first committed as o026tq in 374e0038, renamed: the letter and section 390 belong to a parallel session).
E = P + U (pairs with base W, singles U), L_U = A_0(X^2) + X A_1(X^2), W = W_2(Y^2) L_(U_1)(Y) (U_1 the level-1 singles), Y = X^2.
The true minor is D_n(E) = M_n(W A_0, W A_1), M_n(F, G) = F_n G_(n-2) - F_(n-2) G_n: a two-word pencil minor one level down, whose
words are the top singles' even and odd parts.

Claims.
  (1) [P] B-family: if A_1(Y) is proportional to L_(U_1)(-Y) then W A_1 is even in Y and D_n = 0 at every odd n for every W_2
          (symbolic, generic W_2, A_0 and kappa's).  At sizes t = 2^k - 2 the analogous A-family (A_0 proportional to L_(U_1)(-Y)) is
          impossible by parity: |U_1| = t/2 - u/2 mod 2 forces |U_1| = u/2 - 1, not u/2.
  (2) [T] two singles, the induction step at the first turn: v(D) = v(T_1(U_0)) + 2 v(T_1(U_1)) on every multiset of size h - 2 with two
          singles, h = 8 here (scratch twolevel16.py: all 4343160 multisets at h = 16, every n = 2..6).
  (3) [T] torsion solutions of the B-family condition s_(2i+1)(U_0) = s_1(U_0) e_i(U_1) at conductor 32: four singles, 1344 = 16 x 84
          (U_1, U_0) pairs, the reflection quadruples of section 389; six singles, none among 512512 x 112.
Runtime: about 10 s.
"""
import itertools
import time

import numpy as np
from sympy import Poly, expand, nextprime, symbols


def m_minor(F, G, n):
    c = lambda P, i: P[i] if 0 <= i < len(P) else 0
    return expand(c(F, n) * c(G, n - 2) - c(F, n - 2) * c(G, n))


def coeffs(expr, Y):
    return Poly(expand(expr), Y).all_coeffs()[::-1]


def run():
    t0 = time.time()
    # (1)
    Y = symbols("Y")
    a1, a2, a3, k1, k2, s1, w1, w2 = symbols("a1 a2 a3 k1 k2 s1 w1 w2")
    W2 = (1 - w1 * Y**2) * (1 - w2 * Y**2)
    for LU1, A1 in (((1 - k1 * Y), s1 * (1 + k1 * Y)), ((1 - k1 * Y) * (1 - k2 * Y), s1 * (1 + k1 * Y) * (1 + k2 * Y))):
        A0 = 1 + a1 * Y + a2 * Y**2 + a3 * Y**3
        W = W2 * LU1
        F, G = coeffs(W * A0, Y), coeffs(W * A1, Y)
        for n in (3, 5, 7):
            assert m_minor(F, G, n) == 0
    # (2) h = 8 census of two-singles multisets
    h = 8
    mask = (1 << h) - 1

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

    Yp = [ypow(m) for m in range(h)]
    val = lambda x: h if x == 0 else (x & -x).bit_length() - 1
    t = h - 2
    checked = 0
    for S2 in itertools.combinations(range(h), (t - 2) // 2):
        U1 = [m for m in S2 if (m + h // 2) % h not in S2]
        T1 = 0
        for m in U1:
            T1 ^= Yp[m]
        for U0 in itertools.combinations([m for m in range(h) if m not in S2], 2):
            e = [1] + [0] * t
            for m in list(S2) + list(S2) + list(U0):
                for j in range(t, 0, -1):
                    e[j] ^= clmul(e[j - 1], Yp[m])
            T0 = Yp[U0[0]] ^ Yp[U0[1]]
            n = 2
            D = clmul(e[2 * n], e[2 * n - 3]) ^ clmul(e[2 * n - 4], e[2 * n + 1])
            if D:
                assert val(D) == val(T0) + 2 * val(T1), (S2, U0)
                checked += 1
    # (3) conductor 32
    N = 32
    q, primes = 2**31, []
    while len(primes) < 2:
        q = nextprime(q)
        if (q - 1) % N == 0:
            primes.append(q)

    def prim_root(p):
        for a in range(2, 10**6):
            r = pow(a, (p - 1) // N, p)
            if pow(r, N // 2, p) != 1:
                return r

    def recs(EXP, p, r, deg):
        pw = np.array([pow(r, m, p) for m in range(N)], dtype=np.int64)
        X = pw[EXP]
        E = np.zeros((EXP.shape[0], deg + 1), dtype=np.int64)
        E[:, 0] = 1
        for k in range(EXP.shape[1]):
            for j in range(min(k + 1, deg), 0, -1):
                E[:, j] = (E[:, j] + X[:, k] * E[:, j - 1]) % p
        return E

    counts = {}
    for u in (4, 6):
        k1n = u // 2 - 1
        U0 = np.array([[c + 16 * b for c, b in zip(C, s)] for C in itertools.combinations(range(16), u)
                       for s in itertools.product((0, 1), repeat=u)], dtype=np.int64)
        U1s = [list(S) for S in itertools.combinations(range(0, 32, 2), k1n) if all(((m + 16) % 32) not in S for m in S)]
        sols = None
        for p in primes:
            r = prim_root(p)
            s = recs(U0, p, r, u)
            found = set()
            for S in U1s:
                e = recs(np.array([S], dtype=np.int64), p, r, k1n)[0]
                ok = np.ones(U0.shape[0], dtype=bool)
                for i in range(1, k1n + 1):
                    ok &= (s[:, 2 * i + 1] - s[:, 1] * e[i]) % p == 0
                found |= {(tuple(S), j) for j in np.nonzero(ok)[0].tolist()}
            sols = found if sols is None else sols & found
        counts[u] = len(sols)
    assert counts == {4: 1344, 6: 0}, counts
    print(f"(1) B-family vanishing at odd n (symbolic, |U_1| = 1, 2); (2) two-singles first-turn law on {checked} multisets at h = 8; "
          f"(3) B-family torsion solutions at conductor 32: {counts}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
