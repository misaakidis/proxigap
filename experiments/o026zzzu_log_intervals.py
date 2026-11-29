"""
Logarithmic intervals on a cyclic group are geometric progressions of exponents.

A proper progression does not close: the common ratio q satisfies q^b != 1.
A full period is a coset of a cyclic subgroup of order b, with locator X^b - c.

Claims, all exact:

1. Remainder. Let Pi(Z) = prod_{i < b} (1 - alpha q^i Z). If Psi agrees with Pi
   in degrees 0, ..., b-1 and the coefficients of Z^b differ by gamma, then
   Psi(q Z) (1 - alpha Z) - Psi(Z) (1 - alpha q^b Z) = gamma (1 - q^b) Z^b.

2. Ratio. Over F_97 the ratio F(j+1)/F(j) of the shifted products equals
   (s^{j+1} - q)(beta s^{j+1} - alpha) / ((s^{j+1} - q s^b)(beta s^j - alpha)).
   The cleared polynomial in w = s^j has leading coefficient beta * s * (s^b - 1),
   which vanishes if and only if s^b = 1.

3. Proper arcs do not repeat. For b >= 3, two distinct proper geometric
   progressions do not have monic locators differing by a constant. The only
   repeated logarithmic interval is the full period, whose monic locator is
   X^b - c. On mu_16 and mu_32, for every b from 3 through 8 (and through 12
   on mu_32), an exhaustive check finds no proper pair. Whenever b divides N,
   the full periods share the zero middle coefficients and differ in the
   constant term; there are N/b of them.

4. The equal step is essential. Over F_17, the exponent sets {0, 8, 9, 13} and
   {1, 2, 3, 12} in mu_16 have locators differing by the constant 10. Neither
   set is a geometric progression. The polynomial
   X^4 + 8 X^3 + 14 X^2 + 9 X + 2 has exactly those two fibres of size 4.

5. Band. For N = 2^20 and 4097 <= b <= 8193, the only b dividing N is 8192,
   and N/8192 = 128. For every other b in the band, mu_N contains no full
   period of length b, so a degree-b polynomial has at most one
   geometric-progression fibre in mu_N.

6. Height gap. Let r be the BLS12-381 scalar. By the Leibniz series pi/4 < 1,
   and the series for e gives e < 3, so 2 pi e^{2 pi} < 52488 < r. The
   Riemann-von Mangoldt mean gap 2 pi / log(r / (2 pi)) is therefore shorter
   than one step of the dual of mu_N.

Runtime: under a second.
"""

from collections import defaultdict

R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
N_PRIZE = 1 << 20


def element_of_order(p, n):
    assert (p - 1) % n == 0
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n, p) != 1:
            continue
        if all(pow(z, n // q, p) != 1 for q in range(2, n) if n % q == 0):
            return z
    raise RuntimeError(p, n)


def mul_linear(cs, r, p):
    """Multiply sum cs[k] Z^k by (1 - r Z)."""
    new = [0] * (len(cs) + 1)
    for k, c in enumerate(cs):
        new[k] = (new[k] + c) % p
        new[k + 1] = (new[k + 1] - r * c) % p
    return new


def monic_locator(points, z, p):
    """Monic product (X - z^e) over exponents, low degree first."""
    cs = [1]
    for e in points:
        r = pow(z, e, p)
        new = [0] * (len(cs) + 1)
        for k, c in enumerate(cs):
            new[k] = (new[k] - r * c) % p
            new[k + 1] = (new[k + 1] + c) % p
        cs = new
    return cs


def eval_poly(cs, x, p):
    y = 0
    xp = 1
    for c in cs:
        y = (y + c * xp) % p
        xp = (xp * x) % p
    return y


def test_remainder():
    p = 97
    n = 32
    z = element_of_order(p, n)
    b = 5
    q = z
    alpha = 1
    assert pow(q, b, p) != 1
    roots = [alpha * pow(q, i, p) % p for i in range(b)]
    cs = [1]
    for r in roots:
        cs = mul_linear(cs, r, p)
    gamma = 4
    psi = cs[:]
    psi[b] = (psi[b] - gamma) % p
    qb = pow(q, b, p)
    for t in range(1, 20):
        left = (
            eval_poly(psi, q * t % p, p) * (1 - alpha * t) - eval_poly(psi, t, p) * (1 - alpha * qb * t)
        ) % p
        right = gamma * (1 - qb) * pow(t, b, p) % p
        assert left == right
    # A proper arc has a nonzero linear coefficient.
    assert cs[1] % p != 0
    # A full period: the ratio has order 4, and the identity is 0 = 0
    # for every scale. The two locators differ in the Z^4 coefficient.
    b = 4
    q = pow(z, n // b, p)
    assert pow(q, b, p) == 1 and q != 1
    roots = [pow(q, i, p) for i in range(b)]
    cs = [1]
    for r in roots:
        cs = mul_linear(cs, r, p)
    assert cs[1:b] == [0] * (b - 1)
    scale = 2
    other = [scale * r % p for r in roots]
    ds = [1]
    for r in other:
        ds = mul_linear(ds, r, p)
    assert ds[1:b] == [0] * (b - 1)
    gamma = (cs[b] - ds[b]) % p
    assert gamma != 0
    for t in range(1, 15):
        left = (
            eval_poly(ds, q * t % p, p) * (1 - scale * t)
            - eval_poly(ds, t, p) * (1 - scale * pow(q, b, p) * t)
        ) % p
        assert left == 0


def expand_cleared_leading(s, beta, b):
    """Leading coefficient of s^{b-1} (s w - q)(beta s w - alpha) - (s w - q s^b)(beta w - alpha).

    The parameters q and alpha do not appear in the w^2 term.
    """
    # w^2 from the first product: s^{b-1} * s * (beta * s) = beta * s^{b+1}
    # w^2 from the second product: s * beta
    return beta * s ** (b + 1) - beta * s


def progression_F(q, s, alpha, beta, b, j, p):
    """prod_m (1 - q s^{m-j}) * (beta s^j - alpha), in the field."""
    prod = 1
    inv_sj = pow(pow(s, j, p), p - 2, p)
    for m in range(b):
        prod = prod * (1 - q * pow(s, m, p) * inv_sj) % p
    return prod * (beta * pow(s, j, p) - alpha) % p


def test_ratio_shape():
    """The consecutive-root ratio equals the rational expression in the proof."""
    p = 97
    z = element_of_order(p, 32)
    b = 5
    q = z
    s = pow(z, 3, p)
    alpha = 4
    beta = 6
    for j in range(b - 1):
        got_j = progression_F(q, s, alpha, beta, b, j, p)
        got_next = progression_F(q, s, alpha, beta, b, j + 1, p)
        assert got_j != 0 and got_next != 0
        ratio = got_next * pow(got_j, p - 2, p) % p
        sj = pow(s, j, p)
        sj1 = pow(s, j + 1, p)
        numer = (sj1 - q) * (beta * sj1 - alpha) % p
        denom = (sj1 - q * pow(s, b, p)) * (beta * sj - alpha) % p
        assert denom != 0
        assert ratio == numer * pow(denom, p - 2, p) % p


def test_leading_coefficient():
    for s, beta, b in ((3, 5, 4), (2, 7, 6), (5, 1, 5), (4, 9, 3)):
        # Expand both quadratic factors with a symbolic w = array of coeffs.
        # First: s^{b-1} * (s w - q) * (beta s w - alpha), q=1, alpha=1 without loss for the leading term.
        q, alpha = 1, 1
        # (s w - q) = [-q, s]
        # (beta s w - alpha) = [-alpha, beta * s]
        left_lin = [-q, s]
        left_quad_factor = [-alpha, beta * s]
        left = [0, 0, 0]
        for i, a in enumerate(left_lin):
            for j, c in enumerate(left_quad_factor):
                left[i + j] += a * c
        left = [s ** (b - 1) * c for c in left]
        right_lin = [-(q * s**b), s]
        right_factor = [-alpha, beta]
        right = [0, 0, 0]
        for i, a in enumerate(right_lin):
            for j, c in enumerate(right_factor):
                right[i + j] += a * c
        assert left[2] - right[2] == expand_cleared_leading(s, beta, b)
        assert expand_cleared_leading(s, beta, b) == beta * s * (s**b - 1)
    assert expand_cleared_leading(1, 5, 4) == 0
    assert expand_cleared_leading(-1, 5, 2) == 0
    assert expand_cleared_leading(3, 5, 4) != 0


def is_geometric(points, n):
    pts = list(points)
    b = len(pts)
    sset = set(pts)
    for start in pts:
        for step in range(1, n):
            prog = [(start + step * i) % n for i in range(b)]
            if len(set(prog)) == b and set(prog) == sset:
                return True
    return False


def is_full_period(points, n):
    b = len(points)
    if n % b != 0:
        return False
    step = n // b
    sset = set(points)
    for start in sset:
        if all((start + step * i) % n in sset for i in range(b)):
            return True
    return False


def census(n, b_hi, p, z):
    proper_bad = 0
    full_constants = defaultdict(set)
    for b in range(3, b_hi + 1):
        buckets = {}
        for step in range(1, n):
            order = n // math_gcd(step, n)
            if order < b:
                continue
            full = order == b
            for start in range(n):
                pts = tuple(sorted((start + step * i) % n for i in range(b)))
                if len(set(pts)) < b:
                    continue
                cs = monic_locator(pts, z, p)
                mid = tuple(cs[1:b])
                const = cs[0]
                if mid in buckets:
                    prev_pts, prev_const, prev_full = buckets[mid]
                    if prev_pts != pts and prev_const != const:
                        if not (prev_full and full):
                            proper_bad += 1
                else:
                    buckets[mid] = (pts, const, full)
                if full and mid == tuple([0] * (b - 1)):
                    full_constants[b].add(const)
        if n % b == 0:
            assert len(full_constants[b]) == n // b
        else:
            assert b not in full_constants or len(full_constants[b]) == 0
    return proper_bad


def math_gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def test_census():
    p16 = 17
    z16 = element_of_order(p16, 16)
    assert census(16, 8, p16, z16) == 0
    p32 = 97
    z32 = element_of_order(p32, 32)
    assert census(32, 12, p32, z32) == 0


def test_witness():
    p = 17
    z = element_of_order(p, 16)
    assert z == 3
    a = {0, 8, 9, 13}
    b = {1, 2, 3, 12}
    assert not is_geometric(a, 16)
    assert not is_geometric(b, 16)
    assert not is_full_period(a, 16)
    ca = monic_locator(sorted(a), z, p)
    cb = monic_locator(sorted(b), z, p)
    assert ca[1:] == cb[1:]
    assert (ca[0] - cb[0]) % p == 10
    assert ca == [2, 9, 14, 8, 1]
    fibres = defaultdict(list)
    for e in range(16):
        x = pow(z, e, p)
        fibres[eval_poly(ca, x, p)].append(e)
    big = sorted(tuple(sorted(v)) for v in fibres.values() if len(v) == 4)
    assert big == [(0, 8, 9, 13), (1, 2, 3, 12)]
    assert sum(1 for v in fibres.values() if len(v) == 4) == 2


def test_band_and_gap():
    divisors = [b for b in range(4097, 8194) if N_PRIZE % b == 0]
    assert divisors == [8192]
    assert N_PRIZE // 8192 == 128
    # Leibniz: the alternating series for pi/4 starts at 1 and the terms decrease,
    # so pi/4 < 1 and pi < 4, hence 2 pi < 8.
    # e = sum 1/n! < 1 + 1 + sum_{k >= 1} 1/2^k = 3.
    # Thus e^8 < 3^8 = 6561 and 2 pi e^{2 pi} < 8 * 6561 = 52488 < r.
    assert 3**8 == 6561
    assert 8 * 6561 == 52488
    assert R > 52488
    assert R.bit_length() == 255


def main():
    test_remainder()
    test_ratio_shape()
    test_leading_coefficient()
    test_census()
    test_witness()
    test_band_and_gap()
    print("o026zzzu_log_intervals: ok")


if __name__ == "__main__":
    main()
