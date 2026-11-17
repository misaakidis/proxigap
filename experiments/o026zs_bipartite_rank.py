#!/usr/bin/env python3
"""o026zs -- the bipartite system of a family of bad challenges, and its rank on the smooth domain.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 6.  Runtime about 2 seconds,
standard library only, seeded.  Challenges i = 1..M with values z_i and agreement sets A_i
(size a) in mu_N; S_x = {i : x in A_i}.

[P] A pencil for which every z_i is bad with agreement set A_i exists iff there are polynomials
P_i of degree < k such that, for every point x, the points (z_i, P_i(x)), i in S_x, are collinear.
This is a linear system in (P_i) with |S_x| - 2 rows at every x with |S_x| >= 3; its solutions
P_i = P_0 + z_i V (dimension 2k) are correlated agreement.

Claims encoded by the asserts ([M], N = 16, k = 4, a = 8, prime 2147483489 as a stand-in for
characteristic 0, challenges drawn at random).
1. For 200 random families and 200 families of antipodally symmetric sets (M in {5, 6, 7}), the
   dimension of the non-trivial solutions on the smooth domain equals the dimension for the same
   family and challenges on a random 16-point set, in every case.
2. For M = 7 and M = 8 random families (100 each) on the smooth domain the non-trivial dimension
   is max(0, (M - 2)k - rows) = 0 in every case.

The prize is not proved.
"""
import random, itertools
def isprime(n): return n > 1 and all(n % q for q in range(2, int(n**.5) + 1))
def rank(Mx, p):
    Mx = [r[:] for r in Mx]; rk = 0
    if not Mx: return 0
    for col in range(len(Mx[0])):
        pr = next((i for i in range(rk, len(Mx)) if Mx[i][col] % p), None)
        if pr is None: continue
        Mx[rk], Mx[pr] = Mx[pr], Mx[rk]; inv = pow(Mx[rk][col], -1, p); Mx[rk] = [x * inv % p for x in Mx[rk]]
        for i in range(len(Mx)):
            if i != rk and Mx[i][col] % p: f = Mx[i][col]; Mx[i] = [(x - f * y) % p for x, y in zip(Mx[i], Mx[rk])]
        rk += 1
        if rk == len(Mx): break
    return rk
def system(X, sets, zs, k, p):
    M = len(sets); rows = []
    for xi, x in enumerate(X):
        S = [i for i in range(M) if xi in sets[i]]
        mono = [pow(x, e, p) for e in range(k)]
        for j in S[2:]:
            i1, i2 = S[0], S[1]; row = [0] * (M * k)
            for i, coef in ((i1, zs[i2] - zs[j]), (i2, zs[j] - zs[i1]), (j, zs[i1] - zs[i2])):
                for e in range(k): row[i * k + e] = coef * mono[e] % p
            rows.append(row)
    return rows
def nontrivial(X, sets, zs, k, p):
    R = system(X, sets, zs, k, p); M = len(sets)
    return M * k - rank(R, p) - 2 * k, len(R)


N, k, a = 16, 4, 8
BIG = 2147483489


def domain(p, smooth, rnd):
    if smooth:
        g = next(r for r in range(2, 200) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1)
        om = pow(g, (p - 1) // N, p)
        return [pow(om, i, p) for i in range(N)]
    return rnd.sample(range(1, p), N)


def family(M, sym, rnd):
    if not sym:
        return [set(rnd.sample(range(N), a)) for _ in range(M)]
    out = []
    for _ in range(M):
        h = rnd.sample(range(N // 2), a // 2)
        out.append(set(h) | {x + N // 2 for x in h})
    return out


if __name__ == "__main__":
    assert isprime(BIG) and BIG % N == 1
    rnd = random.Random(21)
    for sym in (False, True):
        same = 0
        for _ in range(200):
            M = rnd.choice((5, 6, 7))
            sets = family(M, sym, rnd)
            zs = rnd.sample(range(BIG), M)
            a1 = nontrivial(domain(BIG, True, rnd), sets, zs, k, BIG)[0]
            a2 = nontrivial(domain(BIG, False, rnd), sets, zs, k, BIG)[0]
            same += a1 == a2
        assert same == 200, (sym, same)
        print(f"1  {'antipodal' if sym else 'random'} families: smooth domain = random point set in {same}/200")
    for M in (7, 8):
        ok = 0
        for _ in range(100):
            nt, rows = nontrivial(domain(BIG, True, rnd), family(M, False, rnd), rnd.sample(range(BIG), M), k, BIG)
            ok += nt == max(0, (M - 2) * k - rows) == 0
        assert ok == 100, (M, ok)
        print(f"2  M = {M}: generic count, no non-trivial solution, in {ok}/100")
    print("PASS")
