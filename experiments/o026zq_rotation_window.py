#!/usr/bin/env python3
"""o026zq -- rotation-window decoding on the smooth domain: what the rotation x -> zeta x proves, and where it stops.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 4.  Runtime about 20 seconds,
standard library only, seeded.  RS[k] on mu_N in F_p, gamma = zeta^g of multiplicative order at
least k, s >= 1, D = floor((N - 1 + s(k - 2))/(s + 1)) + 1.

[P] There is a nonzero Q = A_0(X) + sum_{i<s} A_{i+1}(X) Y_i, deg A_0 <= D, deg A_i <= D - k + 1,
vanishing at (x, u(x), u(gamma x), ..., u(gamma^(s-1) x)) for every x in mu_N (count of unknowns).
If P has degree < k and error set E, and N - |E u gamma^-1 E u ... u gamma^-(s-1) E| > D, then
A_0(X) + sum_i A_{i+1}(X) P(gamma^i X) = 0 identically: an affine system in the coefficients of P.

Claims encoded by the asserts ([T], N = 64, k = 4, p = 193, s = 6, D = 11, 20 seeded trials each;
unique-decoding radius 30, Johnson radius 48).
1. Two arcs of 20, one arc of 46, two step-5 progressions of 20: the planted codeword is the
   unique solution of the affine system in all 20 trials (40 to 46 errors of 64).
2. Random error sets of 40 and of 32: at most 3 good windows, and the planted codeword is not a
   solution in any trial.  Random sets of 9: recovered in all 20.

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
    rnd = random.Random(4)
    p, N, k, s = 193, 64, 4, 6
    cases = [("two arcs of 20", 1, list(range(3, 23)) + list(range(35, 55)), 20),
             ("one arc of 46", 1, list(range(10, 56)), 20),
             ("two step-5 progressions of 20", 5,
              [(3 + 5 * i) % N for i in range(20)] + [(4 + 5 * i) % N for i in range(20)], 20),
             ("random 40", 1, 40, 0), ("random 32", 1, 32, 0), ("random 9", 1, 9, 20)]
    for name, g, T, want in cases:
        res = [trial(p, N, k, s, g, T if isinstance(T, list) else rnd.sample(range(N), T), rnd) for _ in range(20)]
        ok = sum(r[3] for r in res)
        assert res[0][0] == 11 and ok == want, (name, ok)
        if want == 20:
            assert all(r[2] == 0 and r[1] > 11 for r in res), name
        else:
            assert all(r[1] <= 3 for r in res), name
        print(f"{name:<32} good windows {min(r[1] for r in res)}..{max(r[1] for r in res)}  recovered {ok}/20")
    print("PASS")
