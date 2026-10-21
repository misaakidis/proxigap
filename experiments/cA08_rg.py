#!/usr/bin/env python3
"""cA08 -- the renormalization step for the flip operator (section CA14 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).
Runtime about 3 s.

A_c = F_2[Z/2^c] = F_2[w]/w^{2^c}; for a histogram n (multiset on Z/2^c, size t = N/2 - 2) and an odd window, the flip operator
is l(g^r) = C(g^r) with C(u) = sum_m C_m u^m (CA9(b), CA10).  Its Euler derivative is (theta C)(u) = sum_{m odd} C_m u^m, the
operator theta l = sum_{m odd} C_m sigma_m (sigma_m: g -> g^m), with no Frobenius term.

Claims asserted:

 (1) [P] RG step.  On the fine ideal I = w^{2^{c-1}} A_c (= A_{c-1} as a module), l acts as w^{2^{c-1}} (theta l reduced to A_{c-1}):
     the even-m terms (Frobenius twists) vanish there.  Checked on random sets at N = 32, 64, every level, random windows.
 (2) [P] Graded bound.  Filtering A_c by the ideals w^{2^i} A_c gives pieces F_2, F_2, A_1, ..., A_{c-1} on which l acts as
     kappa_1, kappa_2, theta l|A_1, ..., theta l|A_{c-1}; hence
         dim ker l <= [kappa_1 = 0] + [kappa_2 = 0] + sum_{i=1}^{c-1} dim ker(theta l | A_i).
     Checked on random sets for e_3, e_7, D_{2,9}, D_{5,8} (N = 32) and e_3, e_7, D_{3,6} (N = 64), every level.
 (3) [T] For e_3 at t = 2 mod 4, theta l = sigma_3 - lambda with lambda = ebar_2 a unit; exhaustively over all lambda in 1 + wA_i
     for i = 3, 4: dim ker(sigma_3 - lambda) <= 2i - 1 = dim of the sigma_3-fixed part (equality at lambda = 1).
     With (2) this gives dim ker l <= (c-1)^2 + 3 for e_3 at level c, if (3) holds for all i.

The prize is not proved.
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA05_tower import mul, evec, rot  # noqa: E402
from cA04_window_newton import rankF2  # noqa: E402
from cA06_e3_operator import wpowers  # noqa: E402


def b2(n, k):
    return 1 if 0 <= k <= n and (k & ~n) == 0 else 0


def coeffs(res, Mc, t, j, jp):
    E = evec(res, Mc, t)
    G = lambda k: E[k] if 0 <= k <= t else 0
    D = lambda a, b: mul(G(a - 1), G(b + 1), Mc) ^ mul(G(a), G(b), Mc)
    return {m: D(j - m, jp) ^ D(j, jp - m) for m in range(1, j + jp + 3)}


def columns(Cm, Mc, odd_only=False):
    out = []
    for r in range(Mc):
        v = 0
        for m, c in Cm.items():
            if c and (m % 2 or not odd_only):
                v ^= mul(c, rot(1, m * r, Mc), Mc)
        out.append(v)
    return out


def reduce(x, Mc, Mi):
    y = 0
    for r in range(Mc):
        if x >> r & 1:
            y ^= 1 << (r % Mi)
    return y


def check_rg_step():
    rng = random.Random(4)
    n = 0
    for K in (5, 6):
        N = 1 << K
        t = N // 2 - 2
        wins = [(j, jp) for j in range(t + 2) for jp in range(j, t + 1) if (j + jp) % 2]
        for c in range(2, K):
            Mc, H = 1 << c, 1 << (c - 1)
            wH = 1 | (1 << H)
            for _ in range(10):
                T = rng.sample(range(N), t)
                Cm = coeffs([x % Mc for x in T], Mc, t, *rng.choice(wins))
                for r in range(H):
                    x = mul(wH, rot(1, r, Mc), Mc)
                    full = odd = 0
                    for m, cm in Cm.items():
                        if not cm:
                            continue
                        img = 0
                        for s in range(Mc):
                            if x >> s & 1:
                                img ^= rot(1, m * s, Mc)
                        full ^= mul(cm, img, Mc)
                        if m % 2:
                            odd ^= mul(cm, rot(1, m * r, Mc), Mc)
                    assert full == mul(wH, odd, Mc)
                    n += 1
    print("(1) l(w^H b) = w^H (theta l)(b) on the fine ideal: %d checks at N = 32, 64" % n)


def check_graded_bound():
    rng = random.Random(2)
    n = 0
    for K, (j, jp) in ((5, (0, 3)), (5, (0, 7)), (5, (2, 9)), (5, (5, 8)), (6, (0, 3)), (6, (0, 7)), (6, (3, 6))):
        N = 1 << K
        t = N // 2 - 2
        k1 = (b2(t - 1, j - 2) & b2(t - 1, jp + 1)) ^ (b2(t - 1, j) & b2(t - 1, jp - 1))
        for _ in range(12):
            T = rng.sample(range(N), t)
            for c in range(1, K):
                Mc = 1 << c
                Cc = coeffs([x % Mc for x in T], Mc, t, j, jp)
                kc = Mc - rankF2(columns(Cc, Mc))
                bound = 2 * (1 - k1)
                for i in range(1, c):
                    Mi = 1 << i
                    Ci = {m: reduce(v, Mc, Mi) for m, v in Cc.items()}
                    bound += Mi - rankF2(columns(Ci, Mi, odd_only=True))
                assert kc <= bound, (K, j, jp, c, kc, bound)
                n += 1
    print("(2) graded bound dim ker l <= [k1=0] + [k2=0] + sum_i dim ker(theta l | A_i): %d checks, no violation" % n)


def check_e3_galois():
    for i in (3, 4):
        M = 1 << i
        W = wpowers(M)
        worst = 0
        for dm in range(1 << (M - 1)):
            lam = 1
            for k in range(M - 1):
                if dm >> k & 1:
                    lam ^= W[k + 1]
            cols = [rot(1, 3 * r % M, M) ^ mul(lam, rot(1, r, M), M) for r in range(M)]
            worst = max(worst, M - rankF2(cols))
        assert worst == 2 * i - 1
        print("(3) i = %d: max over all lambda in 1 + wA_i of dim ker(sigma_3 - lambda) = %d = 2i - 1" % (i, worst))


if __name__ == "__main__":
    check_rg_step()
    check_graded_bound()
    check_e3_galois()
    print("cA08: all claims hold.")
