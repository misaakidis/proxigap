"""Working note FOLD_KERNEL_HORIZON section 96 (xxx); round note section 268.

On the reflection map X^M + X^{-M}, the Bézout cofactor of the full fibres in
mu_N is M(X^{2M} - 3). It does not depend on N. The identity is integral:
with U = X^{2M}, r = N/(2M), H = (X^N - 1)/(U - 1) and
J = 3 U^{r-2} + 2 (U^{r-3} + ... + U) + 3,
one has B Q^{2n'-3} - H * M(U - 3) = M J, and M J = N V for the Bézout
cofactor V. Runtime under a second.

Claims checked here:
[P] The integral division holds for every tested pair with 2M | N and N >= 6M,
    including the boundary N = 6M.
[T] Over a prime field the cofactor returned by the Bézout division equals
    M(X^{2M} - 3), for several (M, N, p) with N | (p - 1) and p not dividing 2N.
The prize is not proved.
"""

def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)


def sub(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])


def scale(a, s):
    return trim([x * s for x in a])


def div_exact(a, b):
    """Exact division in Z[X]. The divisor is monic."""
    a = trim(a[:])
    b = trim(b)
    assert b[-1] == 1
    q = [0]
    while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
        coef = a[-1]
        shift = len(a) - len(b)
        if len(q) < shift + 1:
            q = q + [0] * (shift + 1 - len(q))
        q[shift] += coef
        q = trim(q)
        a = sub(a, mul(b, [0] * shift + [coef]))
    assert a == [0]
    return q


def integral_identity(M, N):
    assert 2 * M <= N and N % (2 * M) == 0 and N >= 6 * M
    r = N // (2 * M)
    den = sub([0] * (2 * M) + [1], [1])  # X^{2M} - 1
    H = div_exact(sub([0] * N + [1], [1]), den)
    # B Q^m = M X^{N-4M} (X^{2M}-1)^2
    BQm = scale(mul([0] * (N - 4 * M) + [1], mul(den, den)), M)
    K = sub([0] * (2 * M) + [M], [3 * M])  # M X^{2M} - 3M
    J = [0] * (N - 4 * M + 1)
    J[0] = 3
    J[N - 4 * M] = 3
    exp = 2 * M
    while exp <= N - 6 * M:
        J[exp] = 2
        exp += 2 * M
    assert sub(BQm, mul(H, K)) == scale(J, M)
    assert len(K) - 1 == 2 * M


def field_cofactor(p, N, M):
    assert (p - 1) % N == 0 and p % (2 * N) != 0
    z = None
    for g in range(2, p):
        cand = pow(g, (p - 1) // N, p)
        if pow(cand, N, p) == 1 and pow(cand, N // 2, p) != 1:
            z = cand
            break
    assert z is not None

    def inv(a):
        return pow(a % p, p - 2, p)

    def ftrim(a):
        a = [x % p for x in a]
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return a or [0]

    def fmul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
        return ftrim(r)

    def fscale(a, s):
        return ftrim([(x * (s % p)) % p for x in a])

    def fadd(a, b):
        n = max(len(a), len(b))
        return ftrim(
            [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
        )

    def fsub(a, b):
        return fadd(a, fscale(b, -1))

    def ev(a, x):
        s = 0
        for c in reversed(a):
            s = (s * x + c) % p
        return s

    def deriv(a):
        return ftrim([(i * a[i]) % p for i in range(1, len(a))])

    def fdiv(a, b):
        a = ftrim(a[:])
        b = ftrim(b)
        q = [0]
        invb = inv(b[-1])
        while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
            coef = a[-1] * invb % p
            shift = len(a) - len(b)
            term = [0] * shift + [coef]
            q = fadd(q, term)
            a = fsub(a, fmul(b, term))
        return q, a

    P = [0] * (2 * M + 1)
    P[0] = 1
    P[2 * M] = 1
    Q = [0] * (M + 1)
    Q[M] = 1
    d = 2 * M
    mu = [pow(z, i, p) for i in range(N)]
    buckets = {}
    for x in mu:
        t = (pow(x, M, p) + inv(pow(x, M, p))) % p
        buckets.setdefault(t, []).append(x)
    full = []
    for t, fib in buckets.items():
        poly = ftrim(fsub(P, fscale(Q, t)))
        if len(fib) == d and len(poly) - 1 == d:
            full.append((t, fib))
    n = len(full)
    assert n == N // (2 * M) - 1
    Z = [x for _, fib in full for x in fib]
    assert len(Z) == n * d
    uncovered = [x for x in mu if x not in set(Z)]
    roots_2m = {pow(z, i * (N // (2 * M)), p) for i in range(2 * M)}
    assert set(uncovered) == roots_2m
    assert all(pow(x, 2 * M, p) == 1 for x in uncovered)
    W = [1]
    for x in uncovered:
        W = fmul(W, [(-x) % p, 1])
    H = [1]
    for t, _fib in full:
        H = fmul(H, fsub(P, fscale(Q, t)))
    Lam = [1]
    for x in Z:
        Lam = fmul(Lam, [(-x) % p, 1])
    quot, rem = fdiv(H, Lam)
    assert rem == [0] and len(quot) == 1
    gamma = quot[0]
    Wr = fsub(fmul(deriv(P), Q), fmul(P, deriv(Q)))
    B = fmul(fmul([0, 1], W), Wr)

    def hprime(tl):
        r0 = 1
        for t, _fib in full:
            if t != tl:
                r0 = r0 * (tl - t) % p
        return r0

    pts = [(t, inv(hprime(t))) for t, _fib in full]
    v = [0]
    for i, (xi, yi) in enumerate(pts):
        term = [1]
        den = 1
        for j, (xj, _yj) in enumerate(pts):
            if i == j:
                continue
            term = fmul(term, [(-xj) % p, 1])
            den = den * (xi - xj) % p
        v = fadd(v, fscale(term, yi * inv(den) % p))
    acc = [0]
    Pk = [1]
    for k, vk in enumerate(v):
        term = fscale(Pk, vk)
        for _ in range(n - 1 - k):
            term = fmul(term, Q)
        acc = fadd(acc, term)
        Pk = fmul(Pk, P)
    Qm = [1]
    for _ in range(2 * n - 3):
        Qm = fmul(Qm, Q)
    num = fsub(fmul(B, Qm), fscale(acc, gamma * N % p))
    K, rem = fdiv(num, H)
    assert rem == [0]
    # M X^{2M} - 3M
    expect = ftrim([(-3 * M) % p] + [0] * (2 * M - 1) + [M % p])
    assert K == expect


def test_integral():
    pairs = [
        (1, 6), (1, 8), (1, 16), (1, 32),
        (2, 12), (2, 16), (2, 32),
        (3, 18), (3, 24), (3, 48),
        (4, 24), (4, 32), (4, 48),
        (5, 30), (5, 40), (5, 60),
    ]
    for M, N in pairs:
        integral_identity(M, N)


def test_field():
    # (p, N, M) with N | (p - 1), 2M | N, N >= 6M, p not dividing 2N
    cases = [
        (7, 6, 1),
        (17, 8, 1),
        (97, 16, 1),
        (97, 32, 1),
        (37, 12, 2),
        (97, 16, 2),
        (193, 32, 2),
        (37, 18, 3),
        (73, 24, 3),
        (73, 24, 4),
        (97, 32, 4),
    ]
    for p, N, M in cases:
        field_cofactor(p, N, M)


if __name__ == "__main__":
    test_integral()
    test_field()
    print("o026zzzm ok")
