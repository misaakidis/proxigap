"""Working note FOLD_KERNEL_HORIZON section 96 (yyy); round note section 269.

In characteristic 0, a rational function of degree d has at most 43 full fibres
in mu_N, unless the degree equals the order of its group of rotations and
reflections preserving mu_N. In that case the fibres are the orbits of the
group and there are at most N/d of them. The group order is a power of 2, so
on an octave 2^{beta-1} < d <= 2^beta the orbit case occurs only at d = 2^beta.

The integer 43 is the Beukers-Smyth count. With m = |G| and outer degree k >= 2,
each full fibre contributes at least k(k-1)m^2 ordered pairs off the symmetry
graphs, and
    22 (k m - 1)^2 < 44 k (k - 1) m^2
for every integer k >= 2 and m >= 1. The same comparison with the total-degree
envelope 44(d-1)^2 gives at most 87. Both sit under 2^nu once nu >= 7.

At the prize, N = 2^20 and 4097 <= d <= 8193, so n' <= 128. One family of 128
blocks meets the BLS12-381 allowance r/2^128, and 131 fibres do not.

Runtime under a second. The prize is not proved.
"""

R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
N_PRIZE = 1 << 20
D_PRIZE = N_PRIZE // 2
A_PRIZE = 8193
E_PRIZE = D_PRIZE - A_PRIZE


def binom(n, k):
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def excess(k, m):
    """2 k (k-1) m^2 - (k m - 1)^2, rewritten."""
    return k * m * ((k - 2) * m + 2) - 1


def test_ratio_below_44():
    # (k m - 1)^2 < 2 k (k-1) m^2  iff  excess(k, m) > 0.
    # Expansion of the difference is k^2 m^2 - 2 k m^2 + 2 k m - 1,
    # which is the expansion of excess.
    for k in (2, 3, 4, 17):
        for m in (1, 2, 5, 64):
            diff = 2 * k * (k - 1) * m * m - (k * m - 1) ** 2
            assert diff == excess(k, m)
            assert diff > 0
    # k = 2: excess = 4 m - 1 >= 3.  k >= 3: both factors are >= 3.
    assert excess(2, 1) == 3
    assert excess(3, 1) == 8
    for k in range(2, 30):
        for m in range(1, 40):
            den = k * (k - 1) * m * m
            assert 22 * (k * m - 1) ** 2 // den <= 43
            assert 44 * (k * m - 1) ** 2 // den <= 87
    # The ratio for two equal orbits approaches 44 from below.
    assert 22 * (2 * 10**6 - 1) ** 2 // (2 * 10**12) == 43


def test_octave_and_band():
    # Only one power of two lies in (2^12, 2^13], and 8193 is odd.
    for d in range(4097, 8193):
        if d & (d - 1) == 0:
            assert d == 8192
    assert 8193 & 1 == 1
    assert N_PRIZE // 8192 == 128
    assert E_PRIZE == 516095
    for d in range(4097, 8194):
        packing = N_PRIZE // d
        if d & (d - 1) == 0:
            cap = packing
        else:
            cap = min(43, packing)
        assert cap <= 128
    # nu >= 6 is the first octave on which 43 does not exceed the power count.
    assert 43 <= (1 << 6)
    assert 43 <= 128 <= 130


def family_max(n, jmax):
    if jmax < 0:
        return 0
    return binom(n, min(jmax, n // 2))


def test_allowance():
    # One full-fibre family on the band, n' = 128.
    worst = 0
    for b in range(4097, 8194):
        count = family_max(128, E_PRIZE // b)
        assert count << 128 <= R
        if count > worst:
            worst = count
    assert worst == binom(128, 64)
    assert E_PRIZE // 4097 >= 64
    # The allowance still holds at 130 fibres and fails at 131.
    assert family_max(130, E_PRIZE // 4097) << 128 <= R
    assert family_max(131, E_PRIZE // 4097) << 128 > R
    # At the right end the weight condition stops at j = 62.
    assert E_PRIZE // 8192 == 62
    assert family_max(128, 62) << 128 <= R


def factor_p_minus_one(p):
    n = p - 1
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def nth_root(p, N):
    assert (p - 1) % N == 0
    factors = factor_p_minus_one(p)
    g = 2
    while any(pow(g, (p - 1) // q, p) == 1 for q in factors):
        g += 1
    return pow(g, (p - 1) // N, p)


def power_fibres(p, N, d):
    z = nth_root(p, N)
    buckets = {}
    products = {}
    for i in range(N):
        x = pow(z, i, p)
        t = pow(x, d, p)
        buckets.setdefault(t, []).append(x)
    full = []
    for t, pts in buckets.items():
        if len(pts) == d:
            prod = 1
            for x in pts:
                prod = prod * x % p
            full.append(t)
            products[t] = prod
    return full, products


def test_orbit_counts():
    # Equality cases of the orbit bound. The count is the group count.
    cases = [
        (97, 16, 1),
        (97, 16, 2),
        (97, 16, 4),
        (97, 32, 1),
        (97, 32, 4),
        (193, 64, 4),
        (193, 64, 8),
    ]
    for p, N, d in cases:
        full, products = power_fibres(p, N, d)
        if N % d == 0:
            assert len(full) == N // d
            assert len(set(products.values())) == N // d
            # X^d - t has product of roots (-1)^{d+1} t.
            sign = (p - 1) if (d + 1) % 2 else 1
            for t, prod in products.items():
                assert prod == sign * t % p
        else:
            assert full == []
    # A degree that does not divide N has no full fibre of that size.
    full, _ = power_fibres(97, 16, 6)
    assert full == []
    # Reflection: n' = N/(2M) - 1 full fibres, each of size 2M.
    for p, N, M in ((97, 16, 1), (97, 32, 2), (97, 32, 4), (193, 64, 4)):
        assert N % (2 * M) == 0
        z = nth_root(p, N)
        buckets = {}
        for i in range(N):
            x = pow(z, i, p)
            t = (pow(x, M, p) + pow(x, (N - M) % N, p)) % p
            buckets.setdefault(t, []).append(x)
        nprime = sum(1 for pts in buckets.values() if len(pts) == 2 * M)
        assert nprime == N // (2 * M) - 1


if __name__ == "__main__":
    test_ratio_below_44()
    test_octave_and_band()
    test_allowance()
    test_orbit_counts()
    print("o026zzzn ok")
