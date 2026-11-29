"""Working note FOLD_KERNEL_HORIZON section 96 (bbbb); round note section 272.

The geometric bridge between the split torus and the nonsplit circle is an identity,
and the factor 2 in that identity is already used up.

[P] In characteristic p > 2,
    (Y + 1)^{p - 1} + (Y - 1)^{p - 1} = 2 (Y^{p + 1} - 1) / (Y^2 - 1).
    The standard index-1 pullback is therefore the circle minus the two points
    {1, -1}, which are the preimages of infinity and 0.
[P] For alpha a nonsquare and N an even divisor of p - 1, gamma = alpha^{N/2}
    satisfies gamma^{(p - 1)/N} = -1. Raising the binomial to that index cancels
    the terms not divisible by a divisor T of gamma (Y + 1)^N - (Y - 1)^N, and
    every remaining term has degree (p - 1) - deg T, with leading coefficient 2.
    The identity is an equality at every degree. It does not force a coset bound.
[P] On the standard Redei function, characteristic not dividing d: if d is even
    then 0 and infinity lie in one fibre, so the count inside mu_{p - 1} equals
    the maximum (p + 1)/d - 1; if d is odd they lie in different fibres and the
    standard count is (p + 1)/d - 2.
[T] Standard counts: (17, 6) -> 2, (17, 3) -> 4, (17, 9) -> 0, (41, 6) -> 6,
    (41, 7) -> 4, (97, 14) -> 6, (97, 7) -> 12, (113, 38) -> 2, (113, 3) -> 36.
    Orders of gamma: 2 at index 1; 4 at (41, 20); 2 at (41, 8) where gamma = -1
    and 2 * index = 10; 6 at (97, 32); 14 at (113, 16).

Runtime under a second.
The prize is not proved.
"""


def mul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return r


def scale(c, a, p):
    return [(c * x) % p for x in a]


def add(a, b, p):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        r[i] = ((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p
    return r


def poly_pow(base, n, p):
    res = [1]
    b = base[:]
    while n:
        if n & 1:
            res = mul(res, b, p)
        b = mul(b, b, p)
        n >>= 1
    return res


def deriv(a, p):
    return [((i + 1) * a[i + 1]) % p for i in range(len(a) - 1)] or [0]


def circle_identity(p):
    """(Y+1)^{p-1} (Y^2-1) + (Y-1)^{p-1} (Y^2-1) == 2 (Y^{p+1}-1)."""
    left_plus = mul(poly_pow([1, 1], p - 1, p), [p - 1, 0, 1], p)
    left_minus = mul(poly_pow([p - 1, 1], p - 1, p), [p - 1, 0, 1], p)
    left = add(left_plus, left_minus, p)
    right = scale(2, add(poly_pow([0, 1], p + 1, p), [p - 1], p), p)
    n = max(len(left), len(right))
    for i in range(n):
        if (left[i] if i < len(left) else 0) != (right[i] if i < len(right) else 0):
            return False
    return True


def derivative_identity(p, n, gamma):
    """(Y+1) Phi' + 2 N (Y-1)^{N-1} == N Phi, Phi = gamma (Y+1)^N - (Y-1)^N."""
    up = poly_pow([1, 1], n, p)
    um = poly_pow([p - 1, 1], n, p)
    phi = add(scale(gamma, up, p), scale(p - 1, um, p), p)
    phip = deriv(phi, p)
    left = add(mul([1, 1], phip, p), scale(2 * n, poly_pow([p - 1, 1], n - 1, p), p), p)
    right = scale(n, phi, p)
    m = max(len(left), len(right))
    for i in range(m):
        if (left[i] if i < len(left) else 0) != (right[i] if i < len(right) else 0):
            return False
    return True


def leading_sum(idx, gamma, p):
    """sum_{j>=1} C(idx, j) gamma^{idx-j} (1-gamma)^j == 1 - gamma^idx == 2."""
    total = 0
    binom = 1
    one_minus = (1 - gamma) % p
    for j in range(1, idx + 1):
        binom = binom * (idx - j + 1) // j
        total = (total + binom * pow(gamma, idx - j, p) * pow(one_minus, j, p)) % p
    return total


def gamma_of(p, n):
    alpha = next(a for a in range(1, p) if pow(a, (p - 1) // 2, p) == p - 1)
    return alpha, pow(alpha, n // 2, p)


def order_of(g, p, cap):
    x = g % p
    k = 1
    while x != 1:
        x = x * g % p
        k += 1
        if k > cap:
            return -1
    return k


def standard_count(p, d):
    alpha = next(a for a in range(1, p) if pow(a, (p - 1) // 2, p) == p - 1)

    def binom(nn, k):
        r = 1
        for i in range(k):
            r = r * (nn - i) // (i + 1)
        return r

    num = [0] * (d + 1)
    den = [0] * d
    for i in range(d // 2 + 1):
        num[d - 2 * i] = binom(d, 2 * i) * pow(alpha, i, p) % p
    for i in range((d - 1) // 2 + 1):
        den[d - 2 * i - 1] = binom(d, 2 * i + 1) * pow(alpha, i, p) % p
    inv = [0] + [pow(i, -1, p) for i in range(1, p)]

    def ev(coeffs, x):
        s = 0
        for c in reversed(coeffs):
            s = (s * x + c) % p
        return s

    buckets = {}
    for x in range(p):
        qv = ev(den, x)
        t = None if qv == 0 else ev(num, x) * inv[qv] % p
        buckets.setdefault(t, []).append(x)
    dn = max(i for i, c in enumerate(num) if c)
    dd = max((i for i, c in enumerate(den) if c), default=-1)
    if dn > dd:
        buckets.setdefault(None, []).append("inf")
    elif dn < dd:
        buckets.setdefault(0, []).append("inf")
    else:
        buckets.setdefault(num[dn] * inv[den[dd]] % p, []).append("inf")
    full = 0
    for xs in buckets.values():
        if len(xs) == d and all(isinstance(x, int) and x != 0 for x in xs):
            full += 1
    return full, den[0] == 0, num[0] == 0


def main():
    for p in (5, 17, 41, 97):
        assert circle_identity(p), p

    rows = (
        (17, 16, 16, 2),
        (41, 40, 40, 2),
        (41, 20, 9, 4),
        (41, 8, 40, 2),
        (97, 96, 96, 2),
        (97, 32, 36, 6),
        (113, 112, 112, 2),
        (113, 16, 7, 14),
    )
    for p, n, g_exp, ord_exp in rows:
        alpha, g = gamma_of(p, n)
        idx = (p - 1) // n
        assert g == g_exp, (p, n, g, alpha)
        assert pow(g, idx, p) == p - 1
        assert (1 - pow(g, idx, p)) % p == 2 % p
        assert leading_sum(idx, g, p) == 2 % p
        assert order_of(g, p, 2 * idx) == ord_exp
        assert derivative_identity(p, n, g)

    # (41, 8) has gamma = -1 even though the index is 5, so 2 * index = 10.
    assert order_of(40, 41, 10) == 2

    expected = {
        (17, 6): (2, True),
        (17, 3): (4, False),
        (17, 9): (0, False),
        (41, 6): (6, True),
        (41, 7): (4, False),
        (97, 14): (6, True),
        (97, 7): (12, False),
        (113, 38): (2, True),
        (113, 3): (36, False),
    }
    for (p, d), (want, even) in expected.items():
        full, zero_pole, p0 = standard_count(p, d)
        assert (p + 1) % d == 0 and p % d != 0
        assert full == want, (p, d, full, want)
        assert zero_pole == even
        assert p0 == (not even)
        if even:
            assert full == (p + 1) // d - 1
        else:
            assert full == (p + 1) // d - 2
    print("o026zzzq ok")


if __name__ == "__main__":
    main()
