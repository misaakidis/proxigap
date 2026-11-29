"""Working note FOLD_KERNEL_HORIZON section 96 (eeee); round note section 275.

The light bath of a polynomial sits at the pole of dX/X, and that pole
serves only one fibre. Above the half-coverage line a light bath is
therefore empty: the fibres are full, the degree divides N, and
n' <= N/d.

[P] For monic P of degree d, blocks of b distinct simple roots in mu_N,
    slack s = d - b off mu_N, and n' such fibres,
    X P' W - N R v(P) = Lambda G.
    If the characteristic exceeds d and does not divide N, and if
    2 n' s <= d - 1 and 2 n' b >= N + d + 1, then G = 0, s = 0,
    d divides N, and n' <= N/d.
[T] The identity is exact on X^4 (G = 0) and on X^6 - X^2 (G of degree 6).
    Over F_17, 51 pairs (polynomial, fibre size) of degree at most 4 on
    mu_8, and 306 such pairs of degree at most 3 on mu_16, satisfy the
    two inequalities; each has s = 0, d dividing N, and n' <= N/d. On
    the band 4097 <= b <= 8193 the same inequalities force n' <= 128,
    and the power of degree 8192 meets 128.

Runtime about a second.
The prize is not proved.
"""

from collections import Counter


def _trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def _deg(a):
    a = _trim(a)
    return -1 if a == [0] else len(a) - 1


def _add(a, b, p):
    n = max(len(a), len(b))
    return _trim([
        ((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p
        for i in range(n)
    ])


def _sub(a, b, p):
    n = max(len(a), len(b))
    return _trim([
        ((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p
        for i in range(n)
    ])


def _scale(c, a, p):
    return _trim([(c * x) % p for x in a])


def _mul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return _trim(r)


def _eval(a, x, p):
    y = 0
    for c in reversed(_trim(a)):
        y = (y * x + c) % p
    return y


def _deriv(a, p):
    return _trim([(i * a[i]) % p for i in range(1, len(a))])


def _div(a, b, p):
    a, b = _trim(a), _trim(b)
    if a == [0]:
        return [0]
    q = [0] * (_deg(a) - _deg(b) + 1)
    r = list(a)
    inv = pow(b[-1], p - 2, p)
    while r != [0] and _deg(r) >= _deg(b):
        coef = (r[-1] * inv) % p
        sh = _deg(r) - _deg(b)
        q[sh] = coef
        r = _sub(r, _mul(b, [0] * sh + [coef], p), p)
    if _trim(r) != [0]:
        raise ValueError("not divisible")
    return _trim(q)


def _locator(roots, p):
    r = [1]
    for x in roots:
        r = _mul(r, [(-x) % p, 1], p)
    return r


def _root_of_order(n, p):
    facs = []
    m = n
    f = 2
    while f * f <= m:
        if m % f == 0:
            facs.append(f)
            while m % f == 0:
                m //= f
        f += 1
    if m > 1:
        facs.append(m)
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n, p) == 1 and all(pow(z, n // q, p) != 1 for q in facs):
            return z
    raise RuntimeError("no root")


def cofactor(P, p, n, heavy):
    """Return G in X P' W - N R v(P) = Lambda G for the fibres `heavy`.

    heavy is a list of (value, list of simple roots in mu_N).
    """
    d = _deg(P)
    r_poly = [1]
    lam = [1]
    values = []
    for t, roots in heavy:
        if len(roots) != len(set(roots)):
            raise AssertionError("repeated block root")
        lam_l = _locator(roots, p)
        r_l = _div(_sub(P, [t % p], p), lam_l, p)
        if _deg(r_l) != d - len(roots):
            raise AssertionError("slack degree")
        r_poly = _mul(r_poly, r_l, p)
        lam = _mul(lam, lam_l, p)
        values.append(t % p)
    xn = _sub([0] * n + [1], [1], p)
    w = _div(xn, lam, p)
    nprime = len(values)
    v = [0]
    for i, t in enumerate(values):
        hp = 1
        basis = [1]
        for j, s in enumerate(values):
            if i == j:
                continue
            hp = (hp * (t - s)) % p
            basis = _mul(basis, [(-s) % p, 1], p)
        coef = (pow(hp, p - 2, p) * pow(hp, p - 2, p)) % p
        v = _add(v, _scale(coef, basis, p), p)
    v_of_p = [0]
    pk = [1]
    for coef in v:
        v_of_p = _add(v_of_p, _scale(coef, pk, p), p)
        pk = _mul(pk, P, p)
    lhs = _sub(
        _mul(_mul([0, 1], _deriv(P, p), p), w, p),
        _scale(n % p, _mul(r_poly, v_of_p, p), p),
        p,
    )
    return _div(lhs, lam, p), r_poly


def fibres(P, z, n, p):
    buckets = {}
    for e in range(n):
        x = pow(z, e, p)
        buckets.setdefault(_eval(P, x, p), []).append(x)
    return buckets


def light_above(nprime, b, d, n):
    s = d - b
    light = 2 * nprime * s <= d - 1
    above = 2 * nprime * b >= n + d + 1
    return light, above


def census(p, n, max_degree):
    """Every monic polynomial whose raw fibre counts are light and above
    the line has empty slack, degree dividing n, and n' <= n/d.
    """
    z = _root_of_order(n, p)
    mu = [pow(z, e, p) for e in range(n)]
    witnesses = 0
    for d in range(1, max_degree + 1):
        total = p ** d
        for code in range(total):
            poly = []
            x = code
            for _ in range(d):
                poly.append(x % p)
                x //= p
            poly.append(1)
            counts = Counter(_eval(poly, a, p) for a in mu)
            sizes = Counter(counts.values())
            for b, nprime in sizes.items():
                if b == 0 or b > d:
                    continue
                light, above = light_above(nprime, b, d, n)
                if not (light and above):
                    continue
                witnesses += 1
                s = d - b
                if s != 0 or n % d != 0 or nprime > n // d:
                    raise AssertionError((p, n, poly, b, nprime))
    return witnesses


def band_bound():
    n = 1 << 20
    # (N + 2b - 1) / (2b) < 129 on the whole band, so a count that is not
    # strictly above the line is at most 128.
    for b in range(4097, 8194):
        if n + 2 * b - 1 >= 129 * (2 * b):
            raise AssertionError(b)
    # The power of degree 8192 has N/d = 128 fibres, and 128 lies strictly
    # above (N + d) / (2d).
    d = 8192
    if n // d != 128:
        raise AssertionError(n // d)
    if 2 * 128 * d <= n + d:
        raise AssertionError("128 is not above the line")
    # One fibre never clears the line: 2b >= N + d + 1 and b <= N, d >= b
    # force b >= N + 1.
    if 2 * n >= n + n + 1:
        pass
    for b in range(1, n + 1):
        # d >= b, so N + d + 1 >= N + b + 1 > 2b.
        if 2 * b >= n + b + 1:
            raise AssertionError(b)


def main():
    p = 97
    n = 16
    z = _root_of_order(n, p)
    power = [0, 0, 0, 0, 1]
    buckets = fibres(power, z, n, p)
    heavy = [(t, xs) for t, xs in buckets.items() if len(xs) == 4]
    if len(heavy) != 4:
        raise AssertionError(len(heavy))
    g, r_poly = cofactor(power, p, n, heavy)
    if g != [0] or r_poly != [1]:
        raise AssertionError((g, r_poly))
    light, above = light_above(4, 4, 4, n)
    if not (light and above):
        raise AssertionError((light, above))

    # X^6 - X^2. Three fibres of size 4, slack 2. Heavy, and above the
    # line; the cofactor does not vanish.
    heavy_poly = _sub([0, 0, 0, 0, 0, 0, 1], [0, 0, 1], p)
    buckets = fibres(heavy_poly, z, n, p)
    heavy = [(t, xs) for t, xs in buckets.items() if len(xs) == 4]
    if len(heavy) != 3:
        raise AssertionError(len(heavy))
    light, above = light_above(3, 4, 6, n)
    if light or not above:
        raise AssertionError((light, above))
    g, _r = cofactor(heavy_poly, p, n, heavy)
    if _deg(g) != 6:
        raise AssertionError(g)

    # Slack of the fibre over 0 is X^2. The other two slack polynomials
    # have no root in the field.
    for t, xs in heavy:
        r_l = _div(_sub(heavy_poly, [t], p), _locator(xs, p), p)
        if t == 0:
            if r_l != [0, 0, 1]:
                raise AssertionError(r_l)
        else:
            for c in range(p):
                if _eval(r_l, c, p) == 0:
                    raise AssertionError((t, c))

    # X^5 - X: one fibre of size 4, slack X, light, below the line.
    partial = _sub([0, 0, 0, 0, 0, 1], [0, 1], p)
    buckets = fibres(partial, z, n, p)
    heavy = [(t, xs) for t, xs in buckets.items() if len(xs) == 4]
    if len(heavy) != 1:
        raise AssertionError(heavy)
    light, above = light_above(1, 4, 5, n)
    if not light or above:
        raise AssertionError((light, above))
    g, r_poly = cofactor(partial, p, n, heavy)
    if r_poly != [0, 1] or g == [0]:
        raise AssertionError((r_poly, g))

    w8 = census(17, 8, 4)
    w16 = census(17, 16, 3)
    if w8 != 51 or w16 != 306:
        raise AssertionError((w8, w16))
    band_bound()
    print("o026zzzt_light_bath: ok")


if __name__ == "__main__":
    main()
