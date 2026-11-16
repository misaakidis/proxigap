#!/usr/bin/env python3
"""O026 §245: one line is forced by a disagreement count, and one locator serves both words.

[P] For a disagreement set U of a fixed codeword pair, each point cancels for at
most one challenge. If |U|>=t+2 then no challenge is within distance t of that
line. If |U|=t+1 and the cancellation ratios are distinct, exactly those t+1
challenges are. If |U|<=t, every challenge is.
[T] The extremal counts hold over F_17 for t=2,3.
[T] Inside the unique radius, the monic Berlekamp-Welch locator of a fixed
support is independent of beta and the products locator*u0 and locator*u1
both agree with polynomials of degree < d+t on mu_N. Checked at (8,2,2) and
(16,4,5).
Place: split prime, monomial basis on mu_N. No archimedean or ramified
estimates. Runtime under 1 second. The prize is not proved.
"""

def root(p, n):
    return next(w for w in range(2, p) if pow(w, n, p) == 1 and len({pow(w, i, p) for i in range(n)}) == n)

def ev(cs, x, p):
    y = 0
    for a in reversed(cs):
        y = (y * x + a) % p
    return y

def close_count(ratios, t, p):
    """ratios: cancellation challenge of each disagreement, or None if it never cancels."""
    n = 0
    for b in range(p):
        weight = 0
        for r in ratios:
            if r is None or r != b:
                weight += 1
        if weight <= t:
            n += 1
    return n

# |U|=t+2, distinct ratios: no challenge within distance t
assert close_count([0, 1, 2, 3], 2, 17) == 0
# |U|=t+1, distinct ratios: exactly t+1 challenges
assert close_count([0, 1, 2], 2, 17) == 3
assert close_count(list(range(4)), 3, 17) == 4
# all ratios equal: only one challenge
assert close_count([5, 5, 5], 2, 17) == 1
# a point that never cancels blocks every challenge once |U| exceeds t
assert close_count([None, 0, 1, 2], 2, 17) == 0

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

def monic_locator(xs, u0, u1, d, t, p):
    for b in range(p):
        rows = []
        for x, a, b0 in zip(xs, u0, u1):
            rr = (a + b * b0) % p
            row, xp = [], 1
            for _ in range(t + 1):
                row.append(xp * rr % p)
                xp = xp * x % p
            xp = 1
            for _ in range(d + t):
                row.append((-xp) % p)
                xp = xp * x % p
            rows.append(row)
        B = rref_basis(rows, p)
        if len(B) != 1:
            continue
        lam = B[0][: t + 1]
        last = max((i for i, c in enumerate(lam) if c % p), default=None)
        if last is None:
            continue
        inv = pow(lam[last], p - 2, p)
        return [(c * inv) % p for c in lam]
    raise AssertionError("no 1-dimensional fiber")

def fits(xs, vals, deg, p):
    A = [[pow(xs[i], j, p) for j in range(deg)] for i in range(deg)]
    M = [A[i] + [vals[i]] for i in range(deg)]
    for c in range(deg):
        piv = next((i for i in range(c, deg) if M[i][c] % p), None)
        if piv is None:
            return False
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], p - 2, p)
        M[c] = [x * inv % p for x in M[c]]
        for i in range(deg):
            if i != c and M[i][c]:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[c][j]) % p for j in range(deg + 1)]
    coef = [M[i][deg] for i in range(deg)]

    def pe(x):
        y = 0
        for a in reversed(coef):
            y = (y * x + a) % p
        return y

    return all(pe(xs[j]) == vals[j] for j in range(len(xs)))

def both_words(N, d, t, p):
    assert d + 2 * t + 1 <= N
    xs = [pow(root(p, N), j, p) for j in range(N)]
    u0 = [(x + 2) % p for x in xs]
    u1 = [(3 * x + 1) % p for x in xs]
    for j in range(t):
        u0[j] = (u0[j] + j + 1) % p
        u1[j] = (u1[j] + 2 * j + 3) % p
    L = monic_locator(xs, u0, u1, d, t, p)
    roots = [x for x in xs if ev(L, x, p) == 0]
    assert len(roots) <= t
    for u in (u0, u1):
        prod = [ev(L, x, p) * ui % p for x, ui in zip(xs, u)]
        assert fits(xs, prod, d + t, p)

both_words(8, 2, 2, 17)
both_words(16, 4, 5, 17)
print("o026zc ok")
