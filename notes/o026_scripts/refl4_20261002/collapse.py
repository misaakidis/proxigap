# Theorem check: r_3(G'') = -2^(m+1) i s_21(k) U(n_1),  U(n_1) = Q_2(2,...,2) + 2(n_1-2) Q_1(2,...,2)  (values at the coincident configuration y_i = 2).
import random
from math import factorial, comb as C
from shadow import build
def gcomb(e, j):
    r = 1
    for i in range(j): r *= (e - i)
    return r // factorial(j)
def nu_g(z):
    a, b = z
    if (a, b) == (0, 0): return None
    c = 0
    while (a + b) % 2 == 0:
        a, b = (a + b) // 2, (b - a) // 2; c += 1
    return c / 2
def nu2(x):
    x = abs(x); c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c
def U(n1):
    m = (n1 - 1) // 2
    e = [C(n1, k) * 2 ** k for k in range(n1 + 1)]
    a = sum(2 ** (m - j) * e[2 * j] for j in range(m + 1)); b = -sum(2 ** (m - j) * e[2 * j + 1] for j in range(m + 1))
    Q1 = e[1] * a + b; Q2 = e[3] * a + e[2] * b
    return Q2 + 2 * (n1 - 2) * Q1
def s21(ks):
    e1 = sum(ks); e2 = sum(ks[i] * ks[l] for i in range(len(ks)) for l in range(i + 1, len(ks)))
    e3 = sum(ks[i] * ks[l] * ks[r] for i in range(len(ks)) for l in range(i + 1, len(ks)) for r in range(l + 1, len(ks)))
    return e1 * e2 - e3
rng = random.Random(21); n0 = 128; labels = [1 + 4 * j for j in range(n0 // 4)]
ok = tot = 0
for n1 in (5, 7, 9, 11, 13, 15, 17, 19):
    m = (n1 - 1) // 2; u = U(n1)
    for _ in range(4):
        ks = [((l + n0 * rng.randint(0, 1) + n0) % (2 * n0)) - n0 for l in rng.sample(labels, n1)]
        Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
        r3 = (sum(a * gcomb(e, 3) for e, (a, b) in G2.items()), sum(b * gcomb(e, 3) for e, (a, b) in G2.items()))
        pred = (0, -(2 ** (m + 1)) * s21(ks) * u // 2)        # r_3 of G'' = r_3(G)/2 ; r_3(G) = -2^(m+2) i s21 U  -> G'': -2^(m+1) i s21 U
        exact = (r3 == pred); tot += 1; ok += exact
        print(f"n1={n1}: nu(r_3)={nu_g(r3)}  formula m+1+nu(s21)+nu(U) = {m+1}+{nu2(s21(ks))}+{nu2(u)} = {m+1+nu2(s21(ks))+nu2(u)}   exact equality r_3 = -2^(m+1) i s21 U: {exact}")
print(f"exact equality in {ok}/{tot}")
