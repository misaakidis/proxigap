"""The bilinear (Moebius) transform on both projective lines (scroll note, section 17).

Claims asserted:
  [P]/[T] domain side: for y = (ax+b)/(cx+d), RS[k] on X equals diag((cx+d)^(k-1)) RS[k] on phi(X); the set of bad
          challenges of a pencil (u, v) on X equals that of (u/m, v/m) on phi(X).  N = 8, k = 3, t = 2, p = 17 and 97,
          200 pencils with a planted bad challenge, random phi.
  [P]/[T] challenge side: the bad set of (alpha u + beta v, gamma u + delta v), infinity included, is the Moebius
          image of the bad set of (u, v).
  [P]/[T] reflection: x -> 1/x fixes mu_N and is complex conjugation there, so the gauge-fixed bipartite determinant
          D of section 10 satisfies conj(D) = eps * prod_rows x^-(k-1) * D: D is a real number times a 4N-th root of
          unity, and p | D at a prime P of Z[zeta] forces conj(P) | D.  N = 16, k = 4, M = 4: 200 of 200 configurations
          on mu_16 have quantised phase; on 16 random points of the unit circle none of 200.
  [T]     over F_p (p = 97, 193, 257): the determinant of a configuration vanishes iff that of the inverted
          configuration (x -> 1/x) vanishes, 3000 of 3000 per prime.
Runtime: about 2 minutes.
"""
import cmath, itertools, math, random
import numpy as np
random.seed(11)
def inv(a, p): return pow(a % p, -1, p)
def interp_eval(X, pts, vals, p, k):
    """values on all of X of the polynomial of degree < k through k points (Lagrange)"""
    out = []
    for x in X:
        s = 0
        for j, i in enumerate(pts):
            num = den = 1
            for l in pts:
                if l != i: num = num * (x - X[l]) % p; den = den * (X[i] - X[l]) % p
            s = (s + vals[j] * num * inv(den, p)) % p
        out.append(s)
    return out
def close(X, wd, p, k, t):
    n = len(X)
    for pts in itertools.combinations(range(n), k):
        c = interp_eval(X, pts, [wd[i] for i in pts], p, k)
        if sum(c[i] != wd[i] for i in range(n)) <= t: return True
    return False
def bad_set(X, u, v, p, k, t):
    B = {z for z in range(p) if close(X, [(a + z * b) % p for a, b in zip(u, v)], p, k, t)}
    if close(X, v, p, k, t): B.add("inf")
    return B
def mob(z, al, be, ga, de, p):
    """image of z under z -> (al z + be)/(ga z + de) on P^1(F_p)"""
    if z == "inf": return "inf" if ga % p == 0 else al * inv(ga, p) % p
    den = (ga * z + de) % p
    return "inf" if den == 0 else (al * z + be) * inv(den, p) % p
def test_invariance(p, trials):
    N, k, t = 8, 3, 2
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
    X = [pow(om, i, p) for i in range(N)]; sizes = []
    for _ in range(trials):
        v = [random.randrange(p) for _ in range(N)]; z0 = random.randrange(p)
        co = [random.randrange(p) for _ in range(k)]; cw = [sum(c * pow(x, e, p) for e, c in enumerate(co)) % p for x in X]
        err = [0] * N
        for i in random.sample(range(N), t): err[i] = random.randrange(1, p)
        u = [(cw[i] + err[i] - z0 * v[i]) % p for i in range(N)]          # u + z0 v is t-close
        B = bad_set(X, u, v, p, k, t); assert z0 in B; sizes.append(len(B))
        while True:                                                       # domain side
            a, b, c, d = (random.randrange(p) for _ in range(4))
            if (a * d - b * c) % p and all((c * x + d) % p for x in X): break
        Y = [(a * x + b) * inv(c * x + d, p) % p for x in X]; m = [pow(c * x + d, k - 1, p) for x in X]
        assert bad_set(Y, [ui * inv(mi, p) % p for ui, mi in zip(u, m)], [vi * inv(mi, p) % p for vi, mi in zip(v, m)], p, k, t) == B
        while True:                                                       # challenge side
            al, be, ga, de = (random.randrange(p) for _ in range(4))
            if (al * de - be * ga) % p: break
        # pencil member u + z v  ->  written in the new basis (u', v') = (al u + be v, ga u + de v)
        u2 = [(al * x + be * y) % p for x, y in zip(u, v)]; v2 = [(ga * x + de * y) % p for x, y in zip(u, v)]
        # u2 + z' v2 = (al + z' ga) u + (be + z' de) v  ~  u + z v  with  z = (de z' + be)/(ga z' + al)
        B2 = bad_set(X, u2, v2, p, k, t)
        assert {mob(z, de, be, ga, al, p) for z in B2} == B
    return sizes
def config(N, M, k, rows):
    """agreement pattern: 'rows' points lie in three of the M = 4 sets, the others in two"""
    pts = random.sample(range(N), rows); S = {}
    for x in range(N):
        S[x] = sorted(random.sample(range(M), 3 if x in pts else 2))
    return S
def matrix(X, S, zs, M, k, mul=lambda a, b: a * b, power=lambda x, e: x ** e):
    """gauge P_0 = P_1 = 0: unknowns P_2..P_{M-1}; one row per point lying in three sets"""
    R = []
    for x, s in S.items():
        if len(s) < 3: continue
        i0, i1, i2 = s; row = [0] * ((M - 2) * k)
        for i, co in ((i0, zs[i1] - zs[i2]), (i1, -(zs[i0] - zs[i2])), (i2, zs[i0] - zs[i1])):
            if i >= 2:
                for e in range(k): row[(i - 2) * k + e] = mul(co, power(X[x], e))
        R.append(row)
    return R
def detp(Mx, p):
    Mx = [r[:] for r in Mx]; n = len(Mx); d = 1
    for c in range(n):
        pr = next((r for r in range(c, n) if Mx[r][c] % p), None)
        if pr is None: return 0
        if pr != c: Mx[c], Mx[pr] = Mx[pr], Mx[c]; d = -d
        d = d * Mx[c][c] % p; iv = inv(Mx[c][c], p)
        for r in range(c + 1, n):
            f = Mx[r][c] * iv % p
            if f: Mx[r] = [(a - f * b) % p for a, b in zip(Mx[r], Mx[c])]
    return d % p
if __name__ == "__main__":
    for p in (17, 97):
        sz = test_invariance(p, 200)
        print(f"p={p}: bad set invariant under Moebius maps of the domain and of the challenge line, 200 of 200 pencils (sizes {min(sz)}..{max(sz)})")
    N, M, k = 16, 4, 4; zs = [0, 1, 3, 7]
    def quantised(X):
        q = 0; n = 0
        while n < 200:
            S = config(N, M, k, (M - 2) * k); D = np.linalg.det(np.array(matrix(X, S, zs, M, k), dtype=complex))
            if abs(D) < 1e-6: continue
            n += 1; ph = cmath.phase(D) * 4 * N / (2 * math.pi); q += abs(ph - round(ph)) < 1e-6
        return q
    sm = quantised([cmath.exp(2j * math.pi * i / N) for i in range(N)])
    rc = quantised([cmath.exp(2j * math.pi * random.random()) for _ in range(N)])
    print(f"phase of D a multiple of 2 pi/4N: mu_16 {sm} of 200, random points of the circle {rc} of 200")
    assert sm == 200 and rc == 0
    for p in (97, 193, 257):
        g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
        X = [pow(om, i, p) for i in range(N)]; Xi = [inv(x, p) for x in X]; zero = agree = 0
        for _ in range(3000):
            S = config(N, M, k, (M - 2) * k); z = random.sample(range(p), M)
            mm = lambda a, b: a * b % p; pw = lambda x, e: pow(x, e, p)
            d1 = detp(matrix(X, S, z, M, k, mm, pw), p); d2 = detp(matrix(Xi, S, z, M, k, mm, pw), p)
            zero += d1 == 0; agree += (d1 == 0) == (d2 == 0)
        print(f"p={p}: determinant vanishes in {zero} of 3000 configurations; vanishing agrees with the inverted configuration in {agree}")
        assert agree == 3000 and zero > 0
    print("PASS")
