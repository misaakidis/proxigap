#!/usr/bin/env python3
"""cA05 -- the 2-adic tower: Conjecture A modulo 4 is one affine F_2-system per level, all governed by the flip operator (section
CA10 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 7 s.

Notation: N = 2^K, t = N/2 - 2, pi = 1 - zeta, A_c = F_2[Z/2^c] = Z[zeta_N]/pi^{2^c} for c <= K-1 (g = image of zeta, w = g - 1).
The level-c histogram of T is n_sigma = #{x in T : x = sigma mod 2^c}; Z^(c) = {T : D(T) = 0 mod pi^{2^c}}.  The flip operator of a
histogram nbar (CA9(b)) is l_nbar(g^rho) = C_nbar(g^rho), C(u) = sum_m (Dbar_{j-m,j'} + Dbar_{j,j'-m}) u^m, computed in A_{c-1}.

Claims asserted:

 (1) [P] Tower lemma.  For 1 <= c <= K-1: D mod pi^{2^c} depends only on the level-c histogram; if T' has the same level-(c-1)
     histogram nbar as T and is obtained by moving points from residue rho to rho + 2^{c-1} (mod 2^c), with beta = sum of g^rho over
     the moved points, then Dbar(T') - Dbar(T) = w^{2^{c-1}} l_nbar(beta) in A_c.  (Level K is CA9(b).)  Checked on random sets at
     N = 32 and 64, every level, random odd windows.
 (2) [P] Exact level count.  |Z^(c)| = sum over nbar in Z^(c-1) of sum over beta in V_supp with l_nbar(beta) = tau_nbar of
     prod_rho W_rho(beta_rho), W_rho(b) = sum_{k = b mod 2} C(L, n_rho - k) C(L, k), L = 2^{K-c}, tau_nbar the defect of the base
     refinement.  Checked equal to brute force at N = 16 for every level c = 1, 2, 3 and every one of the 12 odd windows.
 (3) [P] W_rho(0) - W_rho(1) = (-1)^{n/2} C(L, n/2) for n even and 0 for n odd (coefficient of x^n in (1 - x^2)^L); the pairing
     ratio C(L, n/2)/C(2L, n) is <= 1/3 for L >= 2 and 0 < n < 2L; checked for L <= 16.

The prize is not proved.
"""
import itertools
import os
import random
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA02_char2_descent import rot  # noqa: E402


def mul(a, b, M):
    r = 0
    while b:
        i = (b & -b).bit_length() - 1
        r ^= rot(a, i, M)
        b &= b - 1
    return r


def evec(residues, M, t):
    E = [1] + [0] * (t + 1)
    for r in residues:
        for k in range(t + 1, 0, -1):
            E[k] ^= rot(E[k - 1], r % M, M)
    return E


def Dbar(E, j, jp, M, t):
    G = lambda k: E[k] if 0 <= k <= t else 0
    return mul(G(j - 1), G(jp + 1), M) ^ mul(G(j), G(jp), M)


def C_eval(E, j, jp, M, t, u):
    G = lambda k: E[k] if 0 <= k <= t else 0
    D = lambda a, b: mul(G(a - 1), G(b + 1), M) ^ mul(G(a), G(b), M)
    r, up = 0, 1
    for m in range(1, j + jp + 3):
        up = mul(up, u, M)
        c = D(j - m, jp) ^ D(j, jp - m)
        if c:
            r ^= mul(c, up, M)
    return r


def b2(n, k):
    return 1 if 0 <= k <= n and (k & ~n) == 0 else 0


def kappa(t, j, jp):
    return (b2(t - 1, j - 2) & b2(t - 1, jp + 1)) ^ (b2(t - 1, j) & b2(t - 1, jp - 1))


def odd_windows(t):
    return [(j, jp) for j in range(t + 2) for jp in range(j, t + 1) if (j + jp) % 2]


def flip_vector(nbar_res, j, jp, H, t, rho):
    """l_nbar(g^rho) in A_{c-1} = F_2[Z/H]; for H = 1 (A_0 = F_2) it is kappa"""
    if H == 1:
        return kappa(t, j, jp)
    return C_eval(evec(nbar_res, H, t), j, jp, H, t, 1 << rho)


def check_tower_lemma():
    rng = random.Random(7)
    n = 0
    for K in (5, 6):
        N = 1 << K
        t = N // 2 - 2
        wins = odd_windows(t)
        for c in range(1, K):
            Mc, H = 1 << c, 1 << (c - 1)
            for _ in range(20):
                T = rng.sample(range(N), t)
                res = [x % Mc for x in T]
                B = [i for i in range(t) if rng.random() < 0.4]
                res2 = [(x + H) % Mc if i in B else x for i, x in enumerate(res)]
                E1, E2 = evec(res, Mc, t), evec(res2, Mc, t)
                for j, jp in rng.sample(wins, 6):
                    diff = Dbar(E1, j, jp, Mc, t) ^ Dbar(E2, j, jp, Mc, t)
                    lv = 0
                    for i in B:
                        lv ^= flip_vector([x % H for x in res], j, jp, H, t, res[i] % H)
                    pred = mul(lv, 1 | (1 << H), Mc)          # w^H = 1 + g^H
                    assert diff == pred, (N, c, j, jp)
                    n += 1
    print("(1) tower lemma holds on %d (set, level, window) triples at N = 32, 64" % n)


def check_level_count():
    K, N, t = 4, 16, 6
    allT = list(itertools.combinations(range(N), t))
    wins = odd_windows(t)
    for c in range(1, K):
        Mc, H, L = 1 << c, 1 << (c - 1), 1 << (K - c)
        for j, jp in wins:
            brute = sum(1 for T in allT if Dbar(evec(T, Mc, t), j, jp, Mc, t) == 0)
            tot = 0
            for comp in itertools.product(range(0, 2 * L + 1), repeat=H):
                if sum(comp) != t:
                    continue
                res = [r for r in range(H) for _ in range(comp[r])]
                if c >= 2 and Dbar(evec(res, H, t), j, jp, H, t) != 0:
                    continue
                x = Dbar(evec(res, Mc, t), j, jp, Mc, t)          # base refinement: every point at its lower residue
                assert x >> H == x & ((1 << H) - 1)               # x lies in w^H A_c
                tau = x & ((1 << H) - 1)
                supp = [r for r in range(H) if comp[r]]
                vecs = [flip_vector(res, j, jp, H, t, r) for r in supp]
                for b in range(1 << len(supp)):
                    s = 0
                    for i in range(len(supp)):
                        if b >> i & 1:
                            s ^= vecs[i]
                    if s != tau:
                        continue
                    w = 1
                    for i, r in enumerate(supp):
                        nn, par = comp[r], b >> i & 1
                        w *= sum(comb(L, nn - k) * comb(L, k) for k in range(nn + 1) if k % 2 == par and k <= L and nn - k <= L)
                    tot += w
            assert tot == brute, (c, j, jp, tot, brute)
        print("(2) N = 16, level c = %d: tower count = brute-force count of D = 0 mod pi^%d on all %d odd windows" % (c, 1 << c, len(wins)))


def check_bias():
    for L in range(1, 17):
        for n in range(0, 2 * L + 1):
            W = [sum(comb(L, n - k) * comb(L, k) for k in range(n + 1) if k % 2 == p and k <= L and n - k <= L) for p in (0, 1)]
            want = (-1) ** (n // 2) * comb(L, n // 2) if n % 2 == 0 else 0
            assert W[0] - W[1] == want and W[0] + W[1] == comb(2 * L, n)
            if L >= 2 and 0 < n < 2 * L and n % 2 == 0:
                assert 3 * comb(L, n // 2) <= comb(2 * L, n)     # pairing ratio <= 1/3
    print("(3) W(0) - W(1) = (-1)^{n/2} C(L, n/2) (n even), 0 (n odd); W(0) + W(1) = C(2L, n); pairing ratio <= 1/3 (L >= 2); L <= 16")


if __name__ == "__main__":
    check_tower_lemma()
    check_level_count()
    check_bias()
    print("cA05: all claims hold.")
