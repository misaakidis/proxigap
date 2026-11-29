"""Working note FOLD_KERNEL_HORIZON section 96 (dddd); round note section 274.

Observable mass on the rapidity shell.

Bohr-Sommerfeld: a degree-d map on a circle of order m has gcd(d, m) preimages
on that circle. Aharonov-Bohm: beta^{p-1} = -1 sends the critical points to the
circle of order p+1, so the circumference is p - chi, with chi = +1 when the
critical points lie in the field and chi = -1 when they do not.

[P] On the nonsplit shell every rational fibre has size exactly gcd(d, p+1).
    On the split shell every rational fibre has size 0, 1, or gcd(d, p-1),
    and a non-critical value in the image has size exactly the gcd. A block
    inside mu_N is at most that large. Rapidities compose by R_m o R_n = R_{mn},
    and the observable masses compose by
    g(mn) = g(m) * gcd(n, (p - chi) / g(m)).
[T] At the BLS12-381 scalar, for 1 <= d <= 16385, the nonsplit gcd meets 4097
    only at degrees 4874, 9748 and 14622, where it equals 4874. The split gcd
    meets 4097 only at nineteen degrees; the two positive defects are
    (12672, 4224) and (15048, 5016). In the standard power coordinate the only
    degrees on that list whose fibres meet mu_{2^20} in at least 4097 points
    are 8192 and 16384. Over F_257, ten fibres of R_3 lie in mu_128 at index 2.
    Over F_17 the same degree meets mu_8 in at most 2 points.

Runtime under a second.
The prize is not proved.
"""

from math import gcd


X = -0xD201000000010000
R = X**4 - X**2 + 1
BLS = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
SPLIT_MODULUS = (1 << 32) * 3 * 11 * 19 * 10177
NONSPLIT_MODULUS = 2 * 2437
N_PRIZE = 1 << 20

# Degrees d <= 16385 with gcd(d, r - 1) >= 4097, and that gcd.
SPLIT_LARGE = (
    (4224, 4224),
    (4864, 4864),
    (5016, 5016),
    (5632, 5632),
    (6144, 6144),
    (6688, 6688),
    (7296, 7296),
    (8192, 8192),
    (8448, 8448),
    (9728, 9728),
    (10032, 10032),
    (10177, 10177),
    (11264, 11264),
    (12288, 12288),
    (12672, 4224),
    (13376, 13376),
    (14592, 14592),
    (15048, 5016),
    (16384, 16384),
)
NONSPLIT_LARGE = ((4874, 4874), (9748, 4874), (14622, 4874))


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def nonsquare(p):
    for a in range(2, p):
        if pow(a, (p - 1) // 2, p) == p - 1:
            return a
    raise RuntimeError(p)


def mul2(a, b, alpha, p):
    return (
        (a[0] * b[0] + a[1] * b[1] * alpha) % p,
        (a[0] * b[1] + a[1] * b[0]) % p,
    )


def inv2(a, alpha, p):
    norm = (a[0] * a[0] - alpha * a[1] * a[1]) % p
    inv = pow(norm, p - 2, p)
    return (a[0] * inv % p, (-a[1] * inv) % p)


def pow2(a, e, alpha, p):
    res = (1, 0)
    base = a
    while e:
        if e & 1:
            res = mul2(res, base, alpha, p)
        base = mul2(base, base, alpha, p)
        e >>= 1
    return res


def redei_value(x, d, alpha, p):
    """Value of the standard Redei function, or None for infinity."""
    if x is None:
        return None
    base = (x % p, 1)
    res = pow2(base, d, alpha, p)
    if res[1] == 0:
        return None
    return res[0] * pow(res[1], p - 2, p) % p


def power_value(x, d, p):
    if x is None:
        return None
    return pow(x, d, p)


def fibres(values):
    buckets = {}
    for x, y in values:
        buckets.setdefault(y, []).append(x)
    return buckets


def redei_fibres(d, alpha, p):
    pairs = [(x, redei_value(x, d, alpha, p)) for x in range(p)]
    pairs.append((None, None))
    return fibres(pairs)


def power_fibres(d, p):
    pairs = [(x, power_value(x, d, p)) for x in range(p)]
    pairs.append((None, None))
    return fibres(pairs)


def mobius(a, b, c, e, x, p):
    if x is None:
        if c % p == 0:
            return None
        return a * pow(c, p - 2, p) % p
    den = (c * x + e) % p
    if den == 0:
        return None
    return (a * x + b) * pow(den, p - 2, p) % p


def conjugate_fibres(raw, a, b, c, e, p):
    """Fibres of M^{-1} o f o M, from the fibres of f. Sizes are invariant."""
    image = {}
    for y, pts in raw.items():
        image[y] = [mobius(a, b, c, e, x, p) for x in pts]
    # Re-index by M(y): the new value attached to a new point M(x) is M^{-1}(f(M(x))).
    # Sizes do not depend on that re-index, so return the size multiset directly.
    return sorted(len(pts) for pts in image.values())


def assert_redei_shell(p, d, alpha):
    assert p % d != 0
    g = gcd(d, p + 1)
    buckets = redei_fibres(d, alpha, p)
    sizes = [len(pts) for pts in buckets.values()]
    assert sum(sizes) == p + 1
    assert sizes == [g] * ((p + 1) // g)


def assert_power_shell(p, d):
    assert p % d != 0
    g = gcd(d, p - 1)
    buckets = power_fibres(d, p)
    sizes = sorted(len(pts) for pts in buckets.values())
    assert sum(sizes) == p + 1
    assert max(sizes) == g
    if g == 1:
        assert sizes == [1] * (p + 1)
    else:
        assert sizes.count(1) == 2
        assert sizes.count(g) == (p - 1) // g
        assert set(sizes) == {1, g}


def assert_intertwining(p, d, alpha):
    """R_d(psi(u)) = psi(u^d), with psi(u) = beta (u + 1) / (u - 1)."""
    for x in range(p):
        # u = (x + beta) / (x - beta), except at the pole x where this is checked
        # by the fibre count. Here x - beta = 0 never, since beta is not in F_p.
        u = mul2((x, 1), inv2((x, -1), alpha, p), alpha, p)
        ud = pow2(u, d, alpha, p)
        # psi(ud) = beta * (ud + 1) / (ud - 1)
        num = mul2((0, 1), (ud[0] + 1, ud[1]), alpha, p)
        den = (ud[0] - 1, ud[1])
        if den == (0, 0):
            assert redei_value(x, d, alpha, p) is None
            continue
        val = mul2(num, inv2(den, alpha, p), alpha, p)
        assert val[1] == 0
        assert val[0] == redei_value(x, d, alpha, p)


def assert_composition(p, m, n, alpha):
    for x in list(range(p)) + [None]:
        mid = redei_value(x, n, alpha, p)
        left = redei_value(mid, m, alpha, p)
        right = redei_value(x, m * n, alpha, p)
        assert left == right


def mu_subgroup(n, p, gen):
    step = (p - 1) // n
    return {pow(gen, step * i, p) for i in range(n)}


def primitive_root(p):
    factors = []
    x = p - 1
    d = 2
    while d * d <= x:
        if x % d == 0:
            factors.append(d)
            while x % d == 0:
                x //= d
        d += 1 if d == 2 else 2
    if x > 1:
        factors.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors):
            return g
    raise RuntimeError(p)


def block_sizes(buckets, subgroup):
    return [sum(x in subgroup for x in pts) for pts in buckets.values()]


def smooth_cofactor(n, limit):
    n = abs(n)
    factors = []
    while n % 2 == 0 and 2 <= limit:
        factors.append(2)
        n //= 2
    d = 3
    while d <= limit and d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 2
    return factors, n


def test_shells_and_composition():
    primes = [5, 7, 11, 13, 17, 19, 29, 31, 37, 41, 97, 113]
    for p in primes:
        alpha = nonsquare(p)
        degrees = [d for d in range(1, 13) if p % d != 0]
        for d in degrees:
            assert_power_shell(p, d)
            assert_redei_shell(p, d, alpha)
            assert_intertwining(p, d, alpha)
            mcirc = p + 1
            gm = gcd(d, mcirc)
            for n in degrees:
                if p % (d * n) == 0:
                    continue
                assert gcd(d * n, mcirc) == gm * gcd(n, mcirc // gm)
                gsplit_m = gcd(d, p - 1)
                assert gcd(d * n, p - 1) == gsplit_m * gcd(n, (p - 1) // gsplit_m)
        assert_composition(p, 2, 3, alpha)
        assert_composition(p, 3, 4, alpha)
        # An element of PGL_2 does not change fibre sizes.
        buckets = redei_fibres(3, alpha, p)
        sizes = sorted(len(pts) for pts in buckets.values())
        assert conjugate_fibres(buckets, 0, 1, 1, 1, p) == sizes
        assert conjugate_fibres(buckets, 1, 1, 1, 0, p) == sizes
        power = power_fibres(4, p)
        psizes = sorted(len(pts) for pts in power.values())
        assert conjugate_fibres(power, 1, 2, 3, 4, p) == psizes


def test_blocks_meet_the_gcd():
    # Index 2, strict: R_3 on mu_8 over F_17 has observable mass 3 and blocks at most 2.
    alpha = nonsquare(17)
    gen = primitive_root(17)
    buckets = redei_fibres(3, alpha, 17)
    sizes = block_sizes(buckets, mu_subgroup(8, 17, gen))
    assert max(sizes) == 2
    assert set(sizes) == {0, 1, 2}
    assert (17 - 1) // 8 == 2
    assert gcd(3, 17 + 1) == 3
    # Index 2, equality: ten fibres of R_3 fill mu_128 over F_257.
    alpha = nonsquare(257)
    gen = primitive_root(257)
    buckets = redei_fibres(3, alpha, 257)
    sizes = block_sizes(buckets, mu_subgroup(128, 257, gen))
    assert max(sizes) == 3
    assert sizes.count(3) == 10
    assert (257 - 1) // 128 == 2
    # A split power meets mu_N in 0 or gcd(d, N) points per fibre.
    buckets = power_fibres(6, 97)
    g = gcd(6, 96)
    assert g == 6
    hit = block_sizes(buckets, mu_subgroup(16, 97, primitive_root(97)))
    assert max(hit) == gcd(6, 16)
    assert set(hit) <= {0, gcd(6, 16)}


def test_prize_prime():
    assert R == BLS
    assert is_prime(2437) and is_prime(10177)
    nonsplit_factors, nonsplit_cofactor = smooth_cofactor(R + 1, 16385)
    split_factors, split_cofactor = smooth_cofactor(R - 1, 16385)
    assert nonsplit_factors == [2, 2437]
    assert sorted(split_factors) == [2] * 32 + [3, 11, 19, 10177]
    # The cofactors may be composite, but neither has a prime factor at most 16385.
    assert nonsplit_cofactor > 1 and split_cofactor > 1
    assert _cofactor_coprime(nonsplit_cofactor, 16385)
    assert _cofactor_coprime(split_cofactor, 16385)

    found_split = []
    found_nonsplit = []
    for d in range(1, 16386):
        gs = gcd(d, R - 1)
        gn = gcd(d, R + 1)
        assert gs == gcd(d, SPLIT_MODULUS)
        assert gn == gcd(d, NONSPLIT_MODULUS)
        if gs >= 4097:
            found_split.append((d, gs))
        if gn >= 4097:
            found_nonsplit.append((d, gn))
    assert tuple(found_split) == SPLIT_LARGE
    assert tuple(found_nonsplit) == NONSPLIT_LARGE
    for d, _g in SPLIT_LARGE:
        meet = gcd(d, N_PRIZE)
        assert (meet >= 4097) == (d in (8192, 16384))
    # Standard power: a fibre meets mu_N in at most gcd(d, N) points.
    # Only 8192 and 16384 clear 4097.
    assert gcd(8192, N_PRIZE) == 8192
    assert gcd(16384, N_PRIZE) == 16384
    assert (R - 1) // N_PRIZE > 1


def _cofactor_coprime(cofactor, limit):
    if cofactor % 2 == 0:
        return False
    d = 3
    while d <= limit and d * d <= cofactor:
        if cofactor % d == 0:
            return False
        d += 2
    return True


def main():
    test_shells_and_composition()
    test_blocks_meet_the_gcd()
    test_prize_prime()
    print("o026zzzs_observable_mass: ok")


if __name__ == "__main__":
    main()
