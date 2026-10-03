#!/usr/bin/env python3
r"""O026fs -- THE COLLAPSE COEFFICIENT: the certificate polynomial G'' of the reflection class at level 4 vanishes to order exactly 3 at the fully
collapsed configuration t = 1, and its third Taylor coefficient is
        r_3(G'') = - 2^(m+1) * i * s_21(k_1, ..., k_{n_1}) * U(n_1),
with s_21 = e_1 e_2 - e_3 the Schur function of the EXPONENTS and U(n_1) = Q_2(2,...,2) + 2(n_1 - 2) Q_1(2,...,2) the certificate quantities at the
coincident configuration y_i = 2.  Hence nu(r_3) = (n_1+1)/2 + nu(s_21(k)) + nu(U(n_1)), and (draft 43.4) the number of exact degenerations plus the
cofactor's constant-term valuation is this universal quantity   [P] + [T].

Draft notes/lanes/drafts/DRAFT_refl4_20261002.md, section 50.  Runtime ~40 s.  Exact arithmetic over Z[i].

 (a) [T] r_0 = r_1 = r_2 = 0 and r_3 equals the closed form exactly, on 4 random configurations for each n_1 in {5,7,...,19} at horizon 128.
 (b) [T] nu(U(n_1)) for n_1 = 5, 7, ..., 19:  12, 13, 14, 15, 17, 18, 19, 20.
 (c) [T] nu(s_21(k)) is 3, 4, 4, 3, 3 for n_1 = 5, 7, 9, 11, 13 on every configuration tried (k_i = 1 mod 4) and varies from n_1 = 15 on.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, time
from math import factorial, comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026fo_tower_lemma import build

def gcomb(e, j):
    r = 1
    for i in range(j): r *= (e - i)
    return r // factorial(j)
def nu2(x):
    x = abs(x); c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c
def U(n1):
    m = (n1 - 1) // 2
    e = [comb(n1, k) * 2 ** k for k in range(n1 + 1)]
    a = sum(2 ** (m - j) * e[2 * j] for j in range(m + 1)); b = -sum(2 ** (m - j) * e[2 * j + 1] for j in range(m + 1))
    Q1 = e[1] * a + b; Q2 = e[3] * a + e[2] * b
    return Q2 + 2 * (n1 - 2) * Q1
def s21(ks):
    e1 = sum(ks); e2 = sum(ks[i] * ks[l] for i in range(len(ks)) for l in range(i + 1, len(ks)))
    e3 = sum(ks[i] * ks[l] * ks[r] for i in range(len(ks)) for l in range(i + 1, len(ks)) for r in range(l + 1, len(ks)))
    return e1 * e2 - e3

def main():
    t0 = time.time()
    rng = random.Random(21); n0 = 128; labels = [1 + 4 * j for j in range(n0 // 4)]
    nus_U = []; nus_s = {}
    for n1 in range(5, 20, 2):
        m = (n1 - 1) // 2; u = U(n1); nus_U.append(nu2(u)); nus_s[n1] = set()
        for _ in range(4):
            ks = [((l + n0 * rng.randint(0, 1) + n0) % (2 * n0)) - n0 for l in rng.sample(labels, n1)]
            Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
            r = [(sum(a * gcomb(e, j) for e, (a, b) in G2.items()), sum(b * gcomb(e, j) for e, (a, b) in G2.items())) for j in range(4)]
            assert r[0] == r[1] == r[2] == (0, 0), ks
            assert r[3] == (0, -(2 ** (m + 1)) * s21(ks) * u), (ks, r[3])
            nus_s[n1].add(nu2(s21(ks)))
        print(f"n1={n1}: r_3 = -2^{m+1} i s21(k) U(n1) exactly (4 configurations); nu(U) = {nu2(u)}; nu(s21(k)) in {sorted(nus_s[n1])}")
    assert nus_U == [12, 13, 14, 15, 17, 18, 19, 20], nus_U
    assert all(nus_s[n1] == {v} for n1, v in ((5, 3), (7, 4), (9, 4), (11, 3), (13, 3)))
    print(f"all assertions hold;  {time.time() - t0:.0f} s")
    print("Nothing here bounds anything at the prize parameters.  The prize is not proved.")

if __name__ == "__main__":
    main()
