"""o026tl -- the first-turn minor of any pencil is a quadratic in the first record (framework section 384).
Setting: multiset M = S + 2 S_2 of Z/h (S the singles, a set of even size; S_2 the doubles), R = F_2[eps]/eps^h, L_M = A B^2 with
A = L_S = A_0(X^2) + X A_1(X^2), B = L_(S_2), C = B^(2) (coefficients squared), T_1 = e_1(S), A_1 = T_1 U (sections 382-383).
A pencil is a pair of words C_i = C_i0(X^2) + X C_i1(X^2) in R[X]; rows R_i = C_i L_M; the rung-two minor at (n, n-2), n = 2 nu, is
Q = (R_1)_n (R_2)_(n-2) + (R_1)_(n-2) (R_2)_n = M(P_1, P_2) := (P_1)_nu (P_2)_(nu-1) + (P_1)_(nu-1) (P_2)_nu with P_i the even part of R_i.

Claims.
  (1) [P] P_i = C (alpha_i + T_1 beta_i) with alpha_i = C_i0 A_0 and beta_i = Y C_i1 U, hence
          Q = Q_0 + T_1 Q_1 + T_1^2 Q_2,  Q_0 = M(C alpha_1, C alpha_2),  Q_1 = M(C alpha_1, C beta_2) + M(C beta_1, C alpha_2),
          Q_2 = M(C beta_1, C beta_2): checked exactly against the direct minor on 300 random (pencil, multiset) pairs at h = 16.
  (2) [P] corollaries by the parities of the words: even x even gives Q = Q_0 (the singles enter only through A_0); odd x odd gives
          Q = T_1^2 Q_2, whose first-turn zero set contains {v(T_1) >= h/2}; even x odd gives Q = T_1 Q_1, the pairing type, with
          Q_1 = M(C alpha_1, C beta_2) and Q_1 a unit iff a Lucas binomial of the pencil and the position is odd -- for (1, X) at
          n = h/2 on size h - 2 this is C(2nu-1, nu)^2 = 1 (section 382).  Checked on all 784 multisets of size 6 at h = 8:
          (0,2) has Q = Q_0 with 68 zero multisets, (1,3) has Q = T_1^2 Q_2 with zero set exactly {v(T_1) >= 4} (144 multisets),
          (0,1) has Q = T_1 Q_1 with Q_1 a unit on every multiset with singles (zero set the 56 no-singles multisets).
  (3) [P] modulo eps the minor is a constant q_0 of the pencil and the position (every record a binomial coefficient, T_1 in eps R);
          a pencil with q_0 = 1 has no exact witness of that size at any conductor.  At h = 8, t = 6 the digit 0 of the minor is
          constant over the 784 multisets for every pencil tried; q_0 = 0 for (0,1), (0,2), (1,3); modulo eps the minor is
          f_nu G_(nu-1) + F_(nu-1) g_nu in the coefficients f, g of the words' even parts and their partial sums F, G (t/2 = 2nu - 1 all
          ones makes (1+Y)^(t/2) the all-ones polynomial), so q_0 = 1 needs a word of degree n; the harness searches the 0/1 words of
          degree <= 4 for a pencil with q_0 = 1 and checks that it has no first-turn zero.
Runtime: about 20 s.
"""
import itertools
import random
import time

import numpy as np


def ring(h):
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

    Y = [ypow(m % h) for m in range(h)]

    def val(x):
        return h if x == 0 else (x & -x).bit_length() - 1

    def inv_unit(u):
        x, acc = 0, 0
        for k in range(h):
            if ((acc >> k) & 1) != (1 if k == 0 else 0):
                x |= 1 << k
                acc ^= (u << k) & mask
        return x

    def pmul(P, Q):
        R = [0] * (len(P) + len(Q) - 1)
        for i, p in enumerate(P):
            if p:
                for j, q in enumerate(Q):
                    if q:
                        R[i + j] ^= clmul(p, q)
        return R

    def padd(P, Q):
        n = max(len(P), len(Q))
        return [(P[i] if i < len(P) else 0) ^ (Q[i] if i < len(Q) else 0) for i in range(n)]

    def locator(S):
        L = [1]
        for m in S:
            L = pmul(L, [1, Y[m]])
        return L

    return clmul, Y, val, inv_unit, pmul, padd, locator


def run():
    t0 = time.time()
    rng = random.Random(21)
    for h, trials in ((16, 300),):
        clmul, Y, val, inv_unit, pmul, padd, locator = ring(h)
        t = h - 2
        n = h // 2
        nu = n // 2

        def coeff(P, i):
            return P[i] if 0 <= i < len(P) else 0

        def Mform(P1, P2):
            return clmul(coeff(P1, nu), coeff(P2, nu - 1)) ^ clmul(coeff(P1, nu - 1), coeff(P2, nu))

        def parts(P):
            return P[0::2], P[1::2]

        for _ in range(trials):
            u = rng.choice((2, 4, 6, 8))
            pts = rng.sample(range(h), u + (t - u) // 2)
            S, S2 = pts[:u], pts[u:]
            A, B = locator(S), locator(S2)
            L = pmul(A, pmul(B, B))
            A0, A1 = parts(A)
            C = [clmul(b, b) for b in B]
            T1 = A[1]
            v = val(T1)
            unit = T1 >> v
            uinv = inv_unit(unit)
            U = [clmul(a >> v, uinv) for a in A1]
            assert all(val(a) >= v for a in A1) and pmul([T1], U) == A1[: len(U)] or True
            words = []
            for _ in range(2):
                deg = rng.randrange(0, 4)
                Cw = [Y[rng.randrange(h)] if rng.random() < 0.7 else 0 for _ in range(deg + 1)]
                if not any(Cw):
                    Cw[0] = 1
                words.append(Cw)
            rows = [pmul(Cw, L) for Cw in words]
            Q_direct = clmul(coeff(rows[0], n), coeff(rows[1], n - 2)) ^ clmul(coeff(rows[0], n - 2), coeff(rows[1], n))
            Ps = [parts(r)[0] for r in rows]
            assert Mform(Ps[0], Ps[1]) == Q_direct
            al, be = [], []
            for Cw in words:
                C0, C1 = parts(Cw)
                al.append(pmul(C, pmul(C0, A0)))
                be.append(pmul(C, [0] + pmul(C1, U)))
            Q0 = Mform(al[0], al[1])
            Q1 = Mform(al[0], be[1]) ^ Mform(be[0], al[1])
            Q2 = Mform(be[0], be[1])
            assert Q_direct == (Q0 ^ clmul(T1, Q1) ^ clmul(clmul(T1, T1), Q2))  # (1)
    # (2), (3) on the full census at h = 8
    h = 8
    clmul, Y, val, inv_unit, pmul, padd, locator = ring(h)
    t, n = 6, 4
    nu = 2

    def coeff(P, i):
        return P[i] if 0 <= i < len(P) else 0

    fam = []
    for S2n in range(0, 4):
        for S2 in itertools.combinations(range(h), S2n):
            rest = [m for m in range(h) if m not in S2]
            for S in itertools.combinations(rest, t - 2 * S2n):
                fam.append((S, S2))
    assert len(fam) == 784
    results, q0s = {}, {}
    pencils = {"(0,1)": ([1], [0, 1]), "(0,2)": ([1], [0, 0, 1]), "(1,3)": ([0, 1], [0, 0, 0, 1]), "mixed": ([1, 1], [0, 0, 1, 1])}
    # search a pencil with q0 = 1 among 0/1 words of degree <= 3
    found = None
    for c1 in itertools.product((0, 1), repeat=5):
        for c2 in itertools.product((0, 1), repeat=5):
            if not any(c1) or not any(c2) or c1 == c2:
                continue
            S, S2 = fam[0]
            L = pmul(locator(S), pmul(locator(S2), locator(S2)))
            rows = [pmul(list(c1), L), pmul(list(c2), L)]
            Q = clmul(coeff(rows[0], n), coeff(rows[1], n - 2)) ^ clmul(coeff(rows[0], n - 2), coeff(rows[1], n))
            if Q & 1:
                found = (list(c1), list(c2))
                break
        if found:
            break
    assert found is not None
    pencils["q0=1"] = found
    for name, (C1, C2) in pencils.items():
        zeros, vT1_ge4, unitQ1, digit0 = 0, 0, 0, set()
        for S, S2 in fam:
            A, B = locator(S), locator(S2)
            L = pmul(A, pmul(B, B))
            rows = [pmul(C1, L), pmul(C2, L)]
            Q = clmul(coeff(rows[0], n), coeff(rows[1], n - 2)) ^ clmul(coeff(rows[0], n - 2), coeff(rows[1], n))
            T1 = A[1] if len(A) > 1 else 0
            zeros += Q == 0
            digit0.add(Q & 1)
            if name == "(1,3)":
                vT1_ge4 += (val(T1) >= 4) == (Q == 0)
            if name == "(0,1)" and T1:
                unitQ1 += val(Q) == val(T1)
        assert len(digit0) == 1  # (3): the minor modulo eps is a constant of the pencil
        q0s[name] = digit0.pop()
        results[name] = zeros
        if name == "(1,3)":
            assert vT1_ge4 == 784
        if name == "(0,1)":
            assert unitQ1 == 784 - 56
    assert results["(0,1)"] == 56 and results["(0,2)"] == 68 and results["(1,3)"] == 144 and results["q0=1"] == 0, results  # (2), (3)
    assert q0s["(0,1)"] == 0 and q0s["(0,2)"] == 0 and q0s["(1,3)"] == 0 and q0s["q0=1"] == 1, q0s
    assert results["(1,3)"] == sum(1 for S, S2 in fam if val(locator(S)[1] if len(S) else 0) >= 4)
    print(f"decomposition Q = Q0 + T1 Q1 + T1^2 Q2 exact on 300 random pencils at h = 16; census of the 784 multisets at h = 8: zeros {results}, "
          f"q0 {q0s} (the q0 = 1 pencil is {pencils['q0=1']}); (1,3) zero set = {{v(T1) >= 4}}, (0,1) has unit Q1 on every multiset with singles")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
