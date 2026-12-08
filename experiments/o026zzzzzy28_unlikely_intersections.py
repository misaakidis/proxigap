"""Round note §392: bad poles are unlikely intersections of the shifted-label curve with subgroups of the torus; the
structured set is the finite Bombieri-Masser-Zannier set; accidents are vertical components with small-prime support
(about thirty seconds).

Claims.
 (a) [P] Psi_n(beta) = (beta - y)_{y in H} parametrises a rational curve C_n in G_m^n, in no translate of a proper
     subtorus.  A relation v at beta means Psi_n(beta) in T_v = ker(x^v); rank k means a codimension-k subgroup.
     By Bombieri-Masser-Zannier (1999, cited), points of C_n in codimension >= 1 subgroups have bounded height and
     points in codimension >= 2 subgroups form a finite set S_n (the structured set).
 (b) [T] n = 16, relations of length <= 5: rank distribution {1: 218,496, 2: 7,552, 3: 1,504, 4: 512, 5: 128, 6: 128,
     7: 128}; S_16 has 9,952 points (8,256 on the unit circle), all counts multiples of 32, max |beta| < 2^3.3.
 (c) [P] Two relation polynomials with no common root in characteristic 0 and a third: a common root at a prime P
     means P contains the elimination ideal J, so N(P) divides gcd(N Res_12, N Res_13).
 (d) [T] 400 random triples of 3- and 4-swaps at n = 16: 95.5% have gcd with odd part 1; the largest odd parts are
     squares of small primes q = -1 mod 16 (431^2, 191^2, 127^2) or 113^2, 97^2, 3^8 (all <= 2^17.5), against
     resultant norms near 2^39 (scratch run; 60 triples re-run here).
"""
import itertools, collections, math, random
import numpy as np
import sympy as sp


def bmz(n=16, smax=5):
    z = np.exp(2j * np.pi / n); roots = collections.defaultdict(list)
    for s in range(2, smax + 1):
        cls = collections.defaultdict(list)
        for t in itertools.combinations(range(n), s): cls[sum(t) % n].append(t)
        for lst in cls.values():
            for A, B in itertools.combinations(lst, 2):
                if set(A) & set(B): continue
                Q = np.trim_zeros((np.poly(z ** np.array(A)) - np.poly(z ** np.array(B)))[:-1], 'f')
                if len(Q) < 2: continue
                v = np.zeros(n, int); v[list(A)] = 1; v[list(B)] = -1
                for r in np.roots(Q):
                    a = np.angle(r) / (2 * np.pi) * 2 * n
                    if abs(r) < 1e-9 or abs(r) > 1e6 or (abs(abs(r) - 1) < 1e-7 and abs(a - round(a)) < 1e-5): continue
                    roots[(round(r.real, 10), round(r.imag, 10))].append(v)
    rk = collections.Counter(); S = []
    for key, vs in roots.items():
        k = np.linalg.matrix_rank(np.array(vs, float)); rk[k] += 1
        if k >= 2: S.append(key)
    return dict(rk), S


def gcd_triples(trials=60, n=16):
    h = n // 2; X = sp.symbols('x')
    def mul(a, b):
        c = [0] * h
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        k = i + j
                        if k < h: c[k] += ai * bj
                        else: c[k - h] -= ai * bj
        return c
    add = lambda a, b: [x + y for x, y in zip(a, b)]; sub = lambda a, b: [x - y for x, y in zip(a, b)]
    def zeta(e):
        e %= n; v = [0] * h; v[e % h] = 1 if e < h else -1; return v
    def esym(S, j):
        t = [0] * h
        for c in itertools.combinations(S, j): t = add(t, zeta(sum(c)))
        return t
    def Q(A, B): s = len(A); return [[((-1) ** (s - j)) * x for x in sub(esym(A, j), esym(B, j))] for j in range(1, s)]
    def det(M):
        if len(M) == 1: return M[0][0]
        t = [0] * h
        for j in range(len(M)):
            term = mul(M[0][j], det([row[:j] + row[j + 1:] for row in M[1:]])); t = add(t, term) if j % 2 == 0 else sub(t, term)
        return t
    def res(Q1, Q2):
        d1, d2 = len(Q1) - 1, len(Q2) - 1; N = d1 + d2; M = [[[0] * h for _ in range(N)] for _ in range(N)]
        for i in range(d2):
            for k, c in enumerate(reversed(Q1)): M[i][i + k] = c
        for i in range(d1):
            for k, c in enumerate(reversed(Q2)): M[d2 + i][i + k] = c
        return det(M)
    norm = lambda a: abs(int(sp.resultant(sum(c * X ** i for i, c in enumerate(a)), X ** h + 1, X)))
    cls = collections.defaultdict(list)
    for s in (3, 4):
        for t in itertools.combinations(range(n), s): cls[(s, sum(t) % n)].append(t)
    sw = [(A, B) for l in cls.values() for A, B in itertools.combinations(l, 2) if not set(A) & set(B)]
    random.seed(4); odd1 = tot = 0; mx = 0
    for _ in range(trials):
        (a1, b1), (a2, b2), (a3, b3) = random.sample(sw, 3)
        c2, c3 = res(Q(a1, b1), Q(a2, b2)), res(Q(a1, b1), Q(a3, b3))
        if not any(c2) or not any(c3): continue
        g = math.gcd(norm(c2), norm(c3))
        while g % 2 == 0: g //= 2
        tot += 1; odd1 += g == 1; mx = max(mx, g)
    return odd1, tot, mx


if __name__ == "__main__":
    rk, S = bmz(); print("(b) rank distribution:", rk, " |S_16| =", len(S))
    assert rk.get(7) == 128 and len(S) == 9952 and all(c % 32 == 0 for k, c in rk.items() if k >= 3)
    assert max(abs(complex(*k)) for k in S) < 2 ** 3.3
    o, t, mx = gcd_triples(); print(f"(d) gcd odd part 1 in {o}/{t} triples; largest odd gcd {mx}")
    assert o / t > 0.85 and mx < 2 ** 18
    print("All asserts pass.  The prize is not proved.")
