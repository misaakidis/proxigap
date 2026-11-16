#!/usr/bin/env python3
"""O026 §244: Berlekamp-Welch minors of a line have degree at most t+1.

[P] On mu_N the BW matrix of u0+beta*u1 is M0+beta*M1, and M1 has nonzero
entries only in the t+1 locator columns. Every minor has degree <= t+1.
[P] If d+2t+1 <= N, distance <= t is a BW solution, so at least t+2 such
challenges make every maximal minor the zero polynomial.
[T] A random minor on (N,d,t)=(8,2,2) and (16,4,5) has (t+2)th finite
difference 0.
[T] Fixed-support errors inside the radius: every 1-dimensional fiber has
the same monic locator. Distinct cancellation ratios produce exactly t+1
close challenges, on the planted line.
[T] Four challenges with four distinct one-point errors, degree <2 on mu_8,
have solution space dimension 4: only global codeword lines.
Place: split prime, monomial/FFT basis on mu_N. No archimedean or ramified
estimates. The passage from the identical minor to a beta-free locator is
not claimed. Runtime about 2 seconds. The prize is not proved.
"""
import itertools

def root(p, n):
    return next(w for w in range(2, p) if pow(w, n, p) == 1 and len({pow(w, i, p) for i in range(n)}) == n)

def ev(cs, x, p):
    y = 0
    for a in reversed(cs):
        y = (y * x + a) % p
    return y

def det(A, p):
    M = [r[:] for r in A]
    n = len(M)
    sign = 1
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            sign = -sign
        for i in range(c + 1, n):
            if M[i][c]:
                f = M[i][c] * pow(M[c][c], p - 2, p) % p
                M[i] = [(M[i][j] - f * M[c][j]) % p for j in range(n)]
    out = sign
    for c in range(n):
        out = out * M[c][c] % p
    return out % p

def bw_square(xs, u0, u1, rows_idx, d, t, p, beta):
    m = d + 2 * t + 1
    A = []
    for i in rows_idx:
        x, rr = xs[i], (u0[i] + beta * u1[i]) % p
        row, xp = [], 1
        for _ in range(t + 1):
            row.append(xp * rr % p)
            xp = xp * x % p
        xp = 1
        for _ in range(d + t):
            row.append((-xp) % p)
            xp = xp * x % p
        A.append(row)
    assert len(A) == m and len(A[0]) == m
    return det(A, p)

def diff_vanishes(samples, order, p):
    dif = samples[:]
    for _ in range(order):
        dif = [(dif[i + 1] - dif[i]) % p for i in range(len(dif) - 1)]
    return all(v == 0 for v in dif)

def check_minor_degree(N, d, t, p):
    xs = [pow(root(p, N), j, p) for j in range(N)]
    u0 = [(3 * x + 1) % p for x in xs]
    u1 = [(x * x + 4) % p for x in xs]
    idx = list(range(d + 2 * t + 1))
    samples = [bw_square(xs, u0, u1, idx, d, t, p, b) for b in range(t + 4)]
    assert diff_vanishes(samples, t + 2, p)

def rref_basis(A, p):
    M = [r[:] for r in A]
    m, n = len(M), len(M[0])
    piv, r = [], 0
    for c in range(n):
        i0 = next((i for i in range(r, m) if M[i][c] % p), None)
        if i0 is None:
            continue
        M[r], M[i0] = M[i0], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(m):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(n)]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f0 in free:
        v = [0] * n
        v[f0] = 1
        for c, i in zip(piv, range(len(piv))):
            v[c] = (-sum(M[i][c2] * v[c2] for c2 in free)) % p
        basis.append(v)
    return basis

def monic_locator(xs, u0, u1, d, t, p, beta):
    rows = []
    for x, a, b in zip(xs, u0, u1):
        rr = (a + beta * b) % p
        row, xp = [], 1
        for _ in range(t + 1):
            row.append(xp * rr % p)
            xp = xp * x % p
        xp = 1
        for _ in range(d + t):
            row.append((-xp) % p)
            xp = xp * x % p
        rows.append(row)
    basis = rref_basis(rows, p)
    if len(basis) != 1:
        return None
    lam = basis[0][: t + 1]
    last = max((i for i, c in enumerate(lam) if c % p), default=None)
    if last is None:
        return None
    inv = pow(lam[last], p - 2, p)
    return tuple((c * inv) % p for c in lam)

def fixed_support_one_locator():
    p, N, d, t = 17, 16, 4, 5
    assert d + 2 * t + 1 <= N
    xs = [pow(root(p, N), j, p) for j in range(N)]
    u0 = [(x + 2) % p for x in xs]
    u1 = [(x * x + 1) % p for x in xs]
    for j in range(t):
        u0[j] = (u0[j] + j + 1) % p
        u1[j] = (u1[j] + 2 * j + 3) % p
    locs = [monic_locator(xs, u0, u1, d, t, p, b) for b in range(p)]
    simple = [L for L in locs if L is not None]
    assert len(simple) >= t + 2
    assert len(set(simple)) == 1

def cancelling_stops_at_t_plus_one():
    p, N, d, t = 17, 8, 2, 2
    xs = [pow(root(p, N), j, p) for j in range(N)]
    C0 = lambda x: (1 + 2 * x) % p
    C1 = lambda x: (3 + 4 * x) % p
    u0 = [C0(x) for x in xs]
    u1 = [C1(x) for x in xs]
    for j, ratio in enumerate(range(t + 1)):
        u1[j] = (u1[j] + 1) % p
        u0[j] = (u0[j] - ratio) % p

    def dist_to_code(vals):
        best = N
        for a, b in itertools.product(range(p), repeat=2):
            dist = sum(vals[j] != (a + b * xs[j]) % p for j in range(N))
            if dist < best:
                best = dist
        return best

    close = []
    for beta in range(p):
        vals = [(u0[j] + beta * u1[j]) % p for j in range(N)]
        if dist_to_code(vals) <= t:
            close.append(beta)
            planted = sum(vals[j] != (C0(xs[j]) + beta * C1(xs[j])) % p for j in range(N))
            assert planted <= t
    assert close == list(range(t + 1))

def moving_errors_are_global_lines():
    p, N = 17, 8
    xs = [pow(root(p, N), j, p) for j in range(N)]
    betas, errs = (0, 1, 2, 3), (0, 1, 2, 3)
    nvar = 16 + 2 * len(betas)
    rows = []
    for k, (beta, e) in enumerate(zip(betas, errs)):
        for j, x in enumerate(xs):
            if j == e:
                continue
            row = [0] * nvar
            row[j] = 1
            row[8 + j] = beta % p
            row[16 + 2 * k] = (-1) % p
            row[17 + 2 * k] = (-x) % p
            rows.append(row)
    basis = rref_basis_full(rows, nvar, p)
    assert len(basis) == 4

def rref_basis_full(A, n, p):
    M = [r[:] for r in A]
    m = len(M)
    piv, r = [], 0
    for c in range(n):
        i0 = next((i for i in range(r, m) if M[i][c] % p), None)
        if i0 is None:
            continue
        M[r], M[i0] = M[i0], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(m):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(n)]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f0 in free:
        v = [0] * n
        v[f0] = 1
        for c, i in zip(piv, range(len(piv))):
            v[c] = (-sum(M[i][c2] * v[c2] for c2 in free)) % p
        basis.append(v)
    return basis

check_minor_degree(8, 2, 2, 17)
check_minor_degree(16, 4, 5, 17)
fixed_support_one_locator()
cancelling_stops_at_t_plus_one()
moving_errors_are_global_lines()
# unique-radius matrix is square or tall exactly here
for N, d in ((8, 2), (16, 2), (16, 4), (32, 8)):
    t = (N - d - 1) // 2
    assert d + 2 * t + 1 <= N
    assert (N - d) // 3 < t or d == 2 and N == 8
print("o026zb ok")
