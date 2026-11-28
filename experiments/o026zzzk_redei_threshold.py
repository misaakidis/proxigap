"""Working note FOLD_KERNEL_HORIZON section 96 (vvv); round note section 266.

The rational derivative-Bezout conjecture of (uuu) used the polynomial threshold
(N + d)/(2d). That threshold does not govern rational maps. The Bézout coefficient
B = X W (P'Q - PQ') is the unique polynomial of degree less than deg H only for
n' > (N + 2d - 1)/(2d). Above that line the maps that violate d | N, at index
(p - 1)/N = 1, are Rédei functions: target-Möbius conjugates of the power map on
the torus of order p + 1. Runtime under a few seconds.

Claims checked here:
[T] F_97, N = 16, d = 6. The ratio of the locators of {z^0..z^5} and {z^6..z^11},
    z a primitive 16th root, has degree 6 and exactly 2 full fibres in mu_16.
    2 > (16 + 6)/12 and 6 does not divide 16, so the threshold (N + d)/(2d) is
    false for rational maps. The same count does not exceed (16 + 12 - 1)/12 = 2.25.
[T] F_17, N = 16. The explicit degree-3 map below is 3-to-1 on all of P^1(F_17)
    (value-set size (17 + 1)/3 = 6), 5 of the 6 fibres lie in mu_16, and
    5 > (16 + 6 - 1)/6 = 3.5, while 3 divides 18 and 3 does not divide 16.
[T] The standard Rédei function R_7(x, 5) over F_97 has 12 fibres of size 7 inside
    mu_96 and none inside mu_16, mu_32 or mu_48. 12 > (96 + 14 - 1)/14 and 7 does
    not divide 96.
[M] Among 5000 source Möbius images of mu_32 (seed 0), the number of standard
    degree-7 Rédei fibres contained in the image is at most 1, and 1 occurs.
[P] On the dihedral map X + 1/X and on one degree-4 map with three full fibres,
    H divides B Q^{2n'-3} - gamma N V, and when deg Wr = 2d - 2 the cofactor has
    degree N - d - 1.
[T] For every degree d with 4097 <= d <= 8193, the uniqueness threshold lies below
    129. The only such d dividing 2^20 is 8192, and 2^20/8192 = 128.
The prize is not proved.
"""

def inv(p, a):
    return pow(a, p - 2, p)

def trim(a, p):
    a = [x % p for x in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]

def mul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return trim(r, p)

def scale(a, s, p):
    return trim([(x * (s % p)) % p for x in a], p)

def add(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)], p)

def sub(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)], p)

def evalp(a, x, p):
    s = 0
    for c in reversed(a):
        s = (s * x + c) % p
    return s

def deriv(a, p):
    return trim([(i * a[i]) % p for i in range(1, len(a))], p)

def monic(roots, p):
    r = [1]
    for z0 in roots:
        r = mul(r, [(-z0) % p, 1], p)
    return r

def polydiv(a, b, p):
    a = trim(a[:], p)
    b = trim(b, p)
    q = [0]
    invb = inv(p, b[-1])
    guard = 0
    while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
        coef = a[-1] * invb % p
        shift = len(a) - len(b)
        term = [0] * shift + [coef]
        q = add(q, term, p)
        a = sub(a, mul(b, term, p), p)
        guard += 1
        if guard > 400:
            raise RuntimeError("division")
    return q, a

def full_fibres(P, Q, mu, p, d):
    """Finite values whose fibre in mu has d points and whose numerator has degree d,
    plus the pole fibre when it consists of d points of mu."""
    buckets = {}
    poles = []
    for x in mu:
        qx = evalp(Q, x, p)
        if qx == 0:
            poles.append(x)
            continue
        t = evalp(P, x, p) * inv(p, qx) % p
        buckets.setdefault(t, []).append(x)
    full = []
    for t, fib in buckets.items():
        if len(fib) != d:
            continue
        poly = trim(sub(P, scale(Q, t, p), p), p)
        if len(poly) - 1 == d:
            full.append((t, fib))
    inf = len(poles) == d
    return full, poles, inf

def bezout_cofactor(P, Q, mu, p, N):
    """Return (n_finite, deg B, deg H, deg K, K) for the finite full fibres."""
    d = max(len(P), len(Q)) - 1
    full, poles, _inf = full_fibres(P, Q, mu, p, d)
    assert poles == [] or all(evalp(Q, x, p) == 0 for x in poles)
    # Finite fibres only: the identity of (uuu) assumes the poles are off mu.
    Z = [x for _, fib in full for x in fib]
    assert len(Z) == len(set(Z))
    W = monic([x for x in mu if x not in set(Z)], p)
    H = [1]
    for t, _fib in full:
        H = mul(H, sub(P, scale(Q, t, p), p), p)
    Lam = monic(sorted(Z), p)
    quot, rem = polydiv(H, Lam, p)
    assert rem == [0] and len(quot) == 1
    gamma = quot[0]
    Wr = sub(mul(deriv(P, p), Q, p), mul(P, deriv(Q, p), p), p)
    B = mul(mul([0, 1], W, p), Wr, p)
    n = len(full)

    def hprime(tl):
        r = 1
        for t, _fib in full:
            if t != tl:
                r = r * (tl - t) % p
        return r

    # constancy
    for t, fib in full:
        pred = gamma * N * inv(p, hprime(t)) % p
        for x in fib:
            val = evalp(B, x, p) * pow(evalp(Q, x, p), n - 2, p) % p
            assert val == pred

    def interp(pts):
        poly = [0]
        for i, (xi, yi) in enumerate(pts):
            term = [1]
            den = 1
            for j, (xj, _yj) in enumerate(pts):
                if i == j:
                    continue
                term = mul(term, [(-xj) % p, 1], p)
                den = den * (xi - xj) % p
            poly = add(poly, scale(term, yi * inv(p, den) % p, p), p)
        return poly

    v = interp([(t, inv(p, hprime(t))) for t, _fib in full])

    def hom(vpoly):
        acc = [0]
        Pk = [1]
        n1 = n - 1
        for k, vk in enumerate(vpoly):
            term = scale(Pk, vk, p)
            for _ in range(n1 - k):
                term = mul(term, Q, p)
            acc = add(acc, term, p)
            Pk = mul(Pk, P, p)
        return acc

    V = hom(v)
    Qm = [1]
    for _ in range(2 * n - 3):
        Qm = mul(Qm, Q, p)
    num = sub(mul(B, Qm, p), scale(V, gamma * N % p, p), p)
    K, rem = polydiv(num, H, p)
    assert rem == [0]
    return n, len(B) - 1, len(H) - 1, len(K) - 1, K, len(Wr) - 1


def test_degree6_counterexample():
    p, N, d = 97, 16, 6
    z = 8
    assert pow(z, N, p) == 1 and pow(z, N // 2, p) == p - 1
    mu = [pow(z, i, p) for i in range(N)]
    B1, B2 = mu[:6], mu[6:12]
    P, Q = monic(B1, p), monic(B2, p)
    assert len(P) - 1 == d and len(Q) - 1 == d
    full, poles, inf = full_fibres(P, Q, mu, p, d)
    nprime = len(full) + (1 if inf else 0)
    assert nprime == 2
    # n' > (N + d)/(2d) and n' <= (N + 2d - 1)/(2d)
    assert 2 * d * nprime > N + d
    assert 2 * d * nprime <= N + 2 * d - 1
    assert N % d != 0


def test_f17_redei_shape():
    p, N, d = 17, 16, 3
    P = [7, 0, 9, 1]
    Q = [7, 12, 13, 1]
    mu = list(range(1, p))
    # value set on the whole projective line
    buckets = {}
    for x in range(p):
        qx = evalp(Q, x, p)
        if qx == 0:
            buckets.setdefault("inf", []).append(x)
        else:
            t = evalp(P, x, p) * inv(p, qx) % p
            buckets.setdefault(t, []).append(x)
    # infinity maps to the ratio of leading coefficients, both 1, so to the value 1
    assert P[-1] == Q[-1]
    buckets.setdefault(1, []).append("inf")
    assert len(buckets) == (p + 1) // d
    assert all(len(fib) == d for fib in buckets.values())
    # fibres contained in mu_N: drop the fibre that meets {0, inf}
    nprime = sum(1 for fib in buckets.values() if all(pt in mu for pt in fib))
    assert nprime == 5
    assert 2 * d * nprime > N + 2 * d - 1
    assert (p + 1) % d == 0 and N % d != 0


def binom(n, k):
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r

def redei(n, alpha, p):
    num = [0] * (n + 1)
    den = [0] * n
    for i in range(n // 2 + 1):
        num[n - 2 * i] = binom(n, 2 * i) * pow(alpha, i, p) % p
    for i in range((n - 1) // 2 + 1):
        den[n - 2 * i - 1] = binom(n, 2 * i + 1) * pow(alpha, i, p) % p
    return trim(num, p), trim(den, p)

def redei_full_in_subgroup(n, alpha, p, N):
    P, Q = redei(n, alpha, p)
    g = 5
    z = pow(g, (p - 1) // N, p)
    assert pow(z, N, p) == 1 and (N == 1 or pow(z, N // 2, p) != 1 or N == 2)
    mu = {pow(z, i, p) for i in range(N)}
    buckets = {}
    for x in range(p):
        qx = evalp(Q, x, p)
        if qx == 0:
            continue
        t = evalp(P, x, p) * inv(p, qx) % p
        buckets.setdefault(t, []).append(x)
    return sum(1 for fib in buckets.values() if len(fib) == n and set(fib) <= mu)

def test_standard_redei():
    p, n, alpha = 97, 7, 5
    assert pow(alpha, (p - 1) // 2, p) == p - 1  # nonsquare
    assert (p + 1) % n == 0 and (p - 1) % n != 0
    inside = {N: redei_full_in_subgroup(n, alpha, p, N) for N in (16, 32, 48, 96)}
    assert inside[16] == 0 and inside[32] == 0 and inside[48] == 0
    assert inside[96] == 12
    N = 96
    assert 2 * n * inside[N] > N + 2 * n - 1


def apply_mob(a, b, c, d, x, p):
    den = (c * x + d) % p
    if den == 0:
        return None
    return (a * x + b) % p * inv(p, den) % p

def test_mobius_sample():
    p, n, alpha, N = 97, 7, 5, 32
    P, Q = redei(n, alpha, p)
    buckets = {}
    for x in range(p):
        qx = evalp(Q, x, p)
        if qx == 0:
            continue
        t = evalp(P, x, p) * inv(p, qx) % p
        buckets.setdefault(t, []).append(x)
    fibs = [fib for fib in buckets.values() if len(fib) == n]
    g = 5
    z = pow(g, (p - 1) // N, p)
    mu = [pow(z, i, p) for i in range(N)]
    import random
    rng = random.Random(0)
    best = 0
    hits = 0
    for _ in range(5000):
        while True:
            a, b, c, d = [rng.randrange(p) for _ in range(4)]
            if (a * d - b * c) % p != 0:
                break
        image = {apply_mob(a, b, c, d, x, p) for x in mu}
        image.discard(None)
        count = sum(1 for fib in fibs if all(pt in image for pt in fib))
        if count:
            hits += 1
        if count > best:
            best = count
    assert best == 1 and hits > 0


def test_cofactor_degree():
    p, N = 97, 16
    z = 8
    mu = [pow(z, i, p) for i in range(N)]
    # dihedral: X + 1/X, seven simple fibres, cofactor X^2 - 3
    P, Q = [1, 0, 1], [0, 1]
    n, degB, degH, degK, K, degWr = bezout_cofactor(P, Q, mu, p, N)
    assert (n, degWr, degK) == (7, 2, 2)
    monicK = scale(K, inv(p, K[-1]), p)
    assert monicK == [(p - 3) % p, 0, 1]
    # degree 4, three finite full fibres, poles off mu: deg K = N - d - 1
    P0 = [75, 46, 0, 69, 1]
    Q0 = [1, 46, 83, 63, 1]
    P, Q = Q0, sub(P0, scale(Q0, 2, p), p)
    n, degB, degH, degK, K, degWr = bezout_cofactor(P, Q, mu, p, N)
    d = 4
    assert n == 3 and degWr == 2 * d - 2
    assert degB == N - n * d + 2 * d - 1
    assert degB < degH
    assert degK == N - d - 1


def test_prize_threshold():
    N = 1 << 20
    for d in range(4097, 8194):
        thresh_num = N + 2 * d - 1
        thresh_den = 2 * d
        assert thresh_num < 129 * thresh_den
        if N % d == 0:
            assert d == 8192 and N // d == 128
        else:
            assert thresh_num // thresh_den <= 128


if __name__ == "__main__":
    test_degree6_counterexample()
    test_f17_redei_shape()
    test_standard_redei()
    test_mobius_sample()
    test_cofactor_degree()
    test_prize_threshold()
    print("o026zzzk ok")
