"""Working note FOLD_KERNEL_HORIZON section 96 (cccc); round note section 273.

Frequency and mass are the same integer on two mass-shell equations.

[P] Let theta = X d/dX. In characteristic 0, or in characteristic greater than
    deg(phi) + |m|, the rational solutions of theta^2 phi = m^2 phi are exactly
    phi = A X^m + B X^{-m}. Pure powers have Euler mass equal to the degree.
    Reflections A X^m + B X^{-m}, B nonzero, have Euler mass |m| equal to half
    the degree. On 4097 <= d <= 8193 the only degree dividing 2^20 is 8192, so
    a full fibre of either map has n' <= 128.
[P] Let Gamma be a squarefree quadratic and Lambda a quadratic form of nonzero
    discriminant. For a rational map phi of degree d, in characteristic 0 or
    characteristic greater than d, the rapidity equation
        d phi / Lambda(phi) = d * dX / Gamma
    holds if and only if phi is a Mobius function of ((X - r1)/(X - r2))^d.
    The multiplier on the right is the degree. The centered shell
    Gamma = X^2 - alpha, Lambda = U^2 - alpha V^2, is the norm identity
    P^2 - alpha Q^2 = (X^2 - alpha)^d for the standard Redei function, and it
    is equivalent to (X^2 - alpha) phi' = d (phi^2 - alpha).
[T] The norm identity and the Wronskian d (X^2 - alpha)^{d-1} hold in Z[alpha][X]
    for every degree from 1 through 16. Degree 2 lies on both shells: Euler
    eigenvalue 1, rapidity multiplier 2. Over F_17 the degree-3 map with five
    fibres in mu_16 has shell X^2 + 3X + 9, Wronskian 4 Gamma^2, and norm
    3 P^2 + 11 P Q + 4 Q^2 = Gamma^3; rescaling the target form by 7 makes the
    multiplier equal to 3. Over F_97 the ratio of two disjoint 6-block locators
    has a separable Wronskian of degree 10, so it is not a power of a quadratic,
    and theta^2 of that map is not a scalar multiple of the map. Over F_5 the
    Laurent monomial X^{-4} satisfies theta^2 phi = phi, and so does
    X + X^{-4} = (1 + X^5)/X^4, whose exponents 1 and -4 do not sum to 0. The
    second map is neither a power nor a reflection. The characteristic
    hypothesis is sharp there: the degree equals the characteristic.
    The only divisor of 2^20 in 4097..8193 is 8192, and 129 full fibres sit
    strictly above the uniqueness line at every degree in that band.

Runtime under a second.
The prize is not proved.
"""

from math import comb


def trim(a, p=None):
    a = list(a)
    if p is not None:
        a = [x % p for x in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def mul(a, b, p=None):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r, p)


def scale(c, a, p=None):
    return trim([c * x for x in a], p)


def sub(a, b, p=None):
    n = max(len(a), len(b))
    out = [
        (a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)
    ]
    return trim(out, p)


def deriv(a, p=None):
    return trim([i * a[i] for i in range(1, len(a))], p)


def monic_from_roots(roots, p):
    r = [1]
    for z0 in roots:
        r = mul(r, [(-z0) % p, 1], p)
    return r


def kg_difference(num, den, m2, p=None):
    """Numerator of theta^2(num/den) - m2 num/den, over the common denominator den^4."""
    wr = sub(mul(deriv(num, p), den, p), mul(num, deriv(den, p), p), p)
    n1 = mul([0, 1], wr, p)
    den2 = mul(den, den, p)
    left = mul(deriv(n1, p), den2, p)
    right = scale(2, mul(mul(n1, den, p), deriv(den, p), p), p)
    ell = mul([0, 1], sub(left, right, p), p)
    den3 = mul(den2, den, p)
    return sub(ell, scale(m2, mul(num, den3, p), p), p)


def btrim(f):
    return {k: v for k, v in f.items() if v}


def bmul(f, g):
    h = {}
    for (i, j), a in f.items():
        for (k, ell), b in g.items():
            h[(i + k, j + ell)] = h.get((i + k, j + ell), 0) + a * b
    return btrim(h)


def bscale(c, f):
    return btrim({k: c * v for k, v in f.items()})


def badd(f, g):
    h = dict(f)
    for k, v in g.items():
        h[k] = h.get(k, 0) + v
    return btrim(h)


def bsub(f, g):
    return badd(f, bscale(-1, g))


def bx(i, j=0, c=1):
    return {(i, j): c}


def redei_parts(d):
    """Standard Redei numerator and denominator in Z[alpha][X], bidegree (x, alpha)."""
    num = {}
    den = {}
    for i in range(d // 2 + 1):
        num = badd(num, bx(d - 2 * i, i, comb(d, 2 * i)))
    for i in range((d - 1) // 2 + 1):
        den = badd(den, bx(d - 2 * i - 1, i, comb(d, 2 * i + 1)))
    return btrim(num), btrim(den)


def bpow(f, n):
    out = bx(0, 0, 1)
    base = f
    e = n
    while e:
        if e & 1:
            out = bmul(out, base)
        base = bmul(base, base)
        e >>= 1
    return out


def bderiv_x(f):
    h = {}
    for (i, j), a in f.items():
        if i:
            h[(i - 1, j)] = h.get((i - 1, j), 0) + i * a
    return btrim(h)


def test_centered_shell():
    for d in range(1, 17):
        num, den = redei_parts(d)
        norm = bsub(bmul(num, num), bmul(bx(0, 1), bmul(den, den)))
        shell = bpow(bsub(bx(2, 0), bx(0, 1)), d)
        assert norm == shell, d
        wr = bsub(bmul(bderiv_x(num), den), bmul(num, bderiv_x(den)))
        expect = bscale(d, bpow(bsub(bx(2, 0), bx(0, 1)), d - 1))
        assert wr == expect, d
        # (X^2 - alpha) Wr = d (P^2 - alpha Q^2)
        left = bmul(bsub(bx(2, 0), bx(0, 1)), wr)
        right = bscale(d, norm)
        assert left == right, d


def test_reflections_and_powers():
    for m, coeff in ((1, 1), (2, -3), (3, 5), (8, 7)):
        # (coeff + X^{2m}) / X^m
        num = [coeff] + [0] * (2 * m - 1) + [1]
        den = [0] * m + [1]
        assert kg_difference(num, den, m * m) == [0]
        assert kg_difference(num, den, m * m + 1) != [0]
    for d in (1, 4, 7):
        num = [0] * d + [1]
        assert kg_difference(num, [1], d * d) == [0]
    # an extra Fourier mode leaves the shell
    broken = kg_difference([5, 0, 0, 0, 1, 0, 1], [0, 0, 0, 1], 9)
    assert broken != [0]


def test_degree_two_meets_both_shells():
    # R_2(x, 3) = (x^2 + 3)/(2x) = (1/2) X + (3/2) X^{-1}
    num = [3, 0, 1]
    den = [0, 2]
    assert kg_difference(num, den, 1) == [0]
    assert kg_difference(num, den, 4) != [0]


def test_exotic_in_characteristic_five():
    # X^{-4} in F_5. theta(X^{-4}) = -4 X^{-4} = X^{-4}, since -4 ≡ 1.
    p = 5
    num = [1]
    den = [0, 0, 0, 0, 1]
    assert kg_difference(num, den, 1, p) == [0]
    assert den != [0, 1]
    # exponents 1 and -4, sum -3, not a reflection; degree equals the characteristic
    mixed_num = [1, 0, 0, 0, 0, 1]
    mixed_den = [0, 0, 0, 0, 1]
    assert kg_difference(mixed_num, mixed_den, 1, p) == [0]
    assert max(len(mixed_num), len(mixed_den)) - 1 == p


def gcd_poly(a, b, p):
    a, b = trim(a, p), trim(b, p)

    def modulo(u, v):
        u = trim(u[:], p)
        v = trim(v, p)
        invb = pow(v[-1], p - 2, p)
        while len(u) >= len(v) and not (len(u) == 1 and u[0] == 0):
            coef = u[-1] * invb % p
            shift = len(u) - len(v)
            for i, c in enumerate(v):
                u[shift + i] = (u[shift + i] - coef * c) % p
            u = trim(u, p)
        return u

    while not (len(b) == 1 and b[0] == 0):
        a, b = b, modulo(a, b)
    return a


def test_five_fibre_shell():
    p = 17
    num = [7, 0, 9, 1]
    den = [7, 12, 13, 1]
    gamma = [9, 3, 1]
    gamma2 = mul(gamma, gamma, p)
    gamma3 = mul(gamma2, gamma, p)
    wr = sub(mul(deriv(num, p), den, p), mul(num, deriv(den, p), p), p)
    assert wr == scale(4, gamma2, p)
    pp = mul(num, num, p)
    qq = mul(den, den, p)
    pq = mul(num, den, p)
    width = max(len(pp), len(pq), len(qq))
    form = trim(
        [
            (
                3 * (pp[i] if i < len(pp) else 0)
                + 11 * (pq[i] if i < len(pq) else 0)
                + 4 * (qq[i] if i < len(qq) else 0)
            )
            % p
            for i in range(width)
        ],
        p,
    )
    assert form == gamma3
    # rescale Lambda by 4 * inv(3) = 7; Wr / new form = 3 / Gamma
    scaled = scale(7, form, p)
    # Wr * Gamma - 3 * scaled == 0
    assert sub(mul(wr, gamma, p), scale(3, scaled, p), p) == [0]


def eval_poly(a, x, p):
    s = 0
    for c in reversed(a):
        s = (s * x + c) % p
    return s


def test_two_blocks_off_shell():
    p = 97
    z = pow(5, (p - 1) // 16, p)
    assert pow(z, 16, p) == 1 and pow(z, 8, p) == p - 1
    pts = [pow(z, i, p) for i in range(16)]
    num = monic_from_roots(pts[0:6], p)
    den = monic_from_roots(pts[6:12], p)
    wr = sub(mul(deriv(num, p), den, p), mul(num, deriv(den, p), p), p)
    assert len(wr) - 1 == 10
    g = gcd_poly(wr, deriv(wr, p), p)
    assert len(g) - 1 == 0
    ell = kg_difference(num, den, 0, p)
    den3 = mul(mul(den, den, p), den, p)
    mass = mul(num, den3, p)
    if ell == [0]:
        matched = True
    elif len(mass) == len(ell) and mass[-1] != 0:
        lam = ell[-1] * pow(mass[-1], p - 2, p) % p
        matched = scale(lam, mass, p) == ell
    else:
        matched = False
    assert not matched
    # exactly two full fibres in mu_16, below the uniqueness line
    mu = set(pts)
    buckets = {}
    for x in range(p):
        qx = eval_poly(den, x, p)
        if qx == 0:
            buckets.setdefault("inf", []).append(x)
        else:
            t = eval_poly(num, x, p) * pow(qx, p - 2, p) % p
            buckets.setdefault(t, []).append(x)
    buckets.setdefault(1, []).append("inf")
    full = [
        fib
        for fib in buckets.values()
        if len(fib) == 6 and all(pt in mu for pt in fib)
    ]
    assert len(full) == 2
    assert 16 % 6 != 0
    assert 2 * 6 * 2 <= 16 + 2 * 6 - 1


def test_band():
    n = 1 << 20
    divs = [d for d in range(4097, 8194) if n % d == 0]
    assert divs == [8192]
    assert n // 8192 == 128
    assert n // 8192 - 1 == 127
    for d in range(4097, 8194):
        assert 2 * 129 * d > n + 2 * d - 1


def main():
    test_centered_shell()
    test_reflections_and_powers()
    test_degree_two_meets_both_shells()
    test_exotic_in_characteristic_five()
    test_five_fibre_shell()
    test_two_blocks_off_shell()
    test_band()
    print("o026zzzr ok")


if __name__ == "__main__":
    main()
