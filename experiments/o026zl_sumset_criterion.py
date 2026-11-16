#!/usr/bin/env python3
"""o026zl -- one criterion for the structured cases: the sumset of the error set with a window.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 11.  Runtime about 20 seconds,
standard library only, seeded.  N = 64, k = 4, p = 193, window G = {0, g, ..., 5g} with g odd
(a rotation of order 64 >= k), D = 11.  Rotation-window decoding (o026zq) is guaranteed when
N - |T - G| > D, and T - G is a sumset.

Claims encoded by the asserts ([T], 12 seeded trials per case, g chosen to minimise |T - G|).
In every trial the planted codeword is recovered exactly when N - |T - G| > D:
  recovered (12/12): an arc of 40; mu_4 + an arc of 8 (a coset progression, 32 points);
     two step-5 progressions; random sets of 12 and of 8;
  not recovered (0/12): mu_8 + an arc of 4 (32 points); a union of 8 random cosets of mu_4
     (32 points); random sets of 32.

The prize is not proved.
"""
import random, math
def solve(M, rhs, p):          # returns (one solution or None, dimension of solution space)
    rows, cols = len(M), len(M[0]); M = [r[:] + [b] for r, b in zip(M, rhs)]; piv = []; r = 0
    for col in range(cols):
        pr = next((i for i in range(r, rows) if M[i][col] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; inv = pow(M[r][col], -1, p); M[r] = [x * inv % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][col] % p: f = M[i][col]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(col); r += 1
    if any(M[i][cols] % p for i in range(r, rows)): return None, -1
    sol = [0] * cols
    for i, col in enumerate(piv): sol[col] = M[i][cols]
    return sol, cols - r
def nullvec(M, p):
    rows, cols = len(M), len(M[0]); M = [r[:] for r in M]; piv = []; r = 0
    for col in range(cols):
        pr = next((i for i in range(r, rows) if M[i][col] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; inv = pow(M[r][col], -1, p); M[r] = [x * inv % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][col] % p: f = M[i][col]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(col); r += 1
    free = next(c for c in range(cols) if c not in piv); v = [0] * cols; v[free] = 1
    for i, col in enumerate(piv): v[col] = (-M[i][free]) % p
    return v
def trial(p, N, k, s, g, T, rnd):
    z = next(pow(a, (p - 1) // N, p) for a in range(2, p) if pow(pow(a, (p - 1) // N, p), N // 2, p) == p - 1)
    X = [pow(z, i, p) for i in range(N)]
    D = (N - 1 + s * (k - 2)) // (s + 1) + 1
    f = [rnd.randrange(p) for _ in range(k)]
    u = [sum(c * pow(x, j, p) for j, c in enumerate(f)) % p for x in X]
    for i in T: u[i] = (u[i] + rnd.randrange(1, p)) % p
    n0, n1 = D + 1, D - k + 2
    M = [[pow(X[i], d, p) for d in range(n0)] + [u[(i + g * j) % N] * pow(X[i], d, p) % p for j in range(s) for d in range(n1)] for i in range(N)]
    Q = nullvec(M, p); A0 = Q[:n0]; A = [Q[n0 + j * n1:n0 + (j + 1) * n1] for j in range(s)]
    gam = pow(z, g, p)
    # coefficient of X^d in sum_j A_j(X) * P(gamma^j X), linear in the coefficients c_m of P
    L = [[0] * k for _ in range(D + 1)]
    for j in range(s):
        for m in range(k):
            w = pow(gam, j * m, p)
            for d, a in enumerate(A[j]):
                L[d + m][m] = (L[d + m][m] + a * w) % p
    sol, dim = solve(L, [(-a) % p for a in A0], p)
    bad = set()
    for j in range(s): bad |= {(i - g * j) % N for i in T}
    isf = sol is not None and all(sum(L[d][m] * f[m] for m in range(k)) % p == (-A0[d]) % p for d in range(D + 1))
    return D, N - len(bad), dim, isf


if __name__ == "__main__":
    p, N, k, s = 193, 64, 4, 6
    D = (N - 1 + s * (k - 2)) // (s + 1) + 1
    rnd = random.Random(4)

    def sumset(T, g):
        return len({(a - g * j) % N for a in T for j in range(s)})

    cases = [("arc of 40", list(range(5, 45)), 12),
             ("mu_4 + arc of 8", sorted({(a + 16 * j) % N for a in range(8) for j in range(4)}), 12),
             ("mu_8 + arc of 4", sorted({(a + 8 * j) % N for a in range(4) for j in range(8)}), 0),
             ("8 random cosets of mu_4", "cosets", 0),
             ("two step-5 progressions", sorted({(3 + 5 * i) % N for i in range(20)} | {(4 + 5 * i) % N for i in range(20)}), 12),
             ("random 32", 32, 0), ("random 12", 12, 12), ("random 8", 8, 12)]
    for name, T, want in cases:
        ok = agree = 0
        for _ in range(12):
            if T == "cosets":
                TT = sorted({(c + 16 * j) % N for c in rnd.sample(range(16), 8) for j in range(4)})
            elif isinstance(T, int):
                TT = rnd.sample(range(N), T)
            else:
                TT = T
            g = min(range(1, N, 2), key=lambda q: sumset(TT, q))
            sz = sumset(TT, g)
            rec = trial(p, N, k, s, g, TT, rnd)[3]
            ok += rec
            agree += rec == (N - sz > D)
        assert agree == 12 and ok == want, (name, ok, agree)
        print(f"{name:<26} recovered {ok}/12, criterion agrees 12/12")
    print("PASS")
