# The third Taylor coefficient of G'' at the collapse t = 1:  r_3 = sum_k c_k C(k,3) over Z[i].  Is its 2-adic valuation universal in n_1?
import sys, random
from math import factorial
def comb(e, j):
    r = 1
    for i in range(j): r *= (e - i)
    return r // factorial(j)
from shadow import build
def nu(z):
    a, b = z
    if a == 0 and b == 0: return None
    c = 0
    while (a + b) % 2 == 0:
        a, b = (a + b) // 2, (b - a) // 2; c += 1
    return c / 2
rng = random.Random(5)
for n0 in (32, 64, 128):
    labels = [1 + 4 * j for j in range(n0 // 4)]
    for n1 in (5, 7, 9, 11):
        if n1 > n0 // 4 - 1: continue
        vals = set(); low = {}
        for _ in range(6):
            ks = [((l + n0 * rng.randint(0, 1) + n0) % (2 * n0)) - n0 for l in rng.sample(labels, n1)]
            Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
            r = [(sum(a * comb(e, j) for e, (a, b) in G2.items()), sum(b * comb(e, j) for e, (a, b) in G2.items())) for j in range(4)]
            assert r[0] == (0, 0) and r[1] == (0, 0) and r[2] == (0, 0), ("lower coefficients not zero", ks, r[:3])
            vals.add(nu(r[3]))
        print(f"horizon {n0}, n1={n1}: nu(r_3) over 6 configurations = {sorted(vals)}")
