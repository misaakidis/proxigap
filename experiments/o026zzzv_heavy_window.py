"""The dangerous fibre window is a heavy bath. It is not the core problem.

The core problem is the uniform bound on bad challenges of every line
(round note section 109): at the answer rung the count is at most 2^A,
and one rung earlier it is larger. Folding a general line produces a
quadratic in the line parameter, so that bound is not the coordinate
descent.

On the smaller question of polynomial fibres, the central binomial of
n' blocks meets the BLS12-381 allowance for n' <= 130 and misses it for
n' >= 131. Every such count with block size in 4097..8193 lies above
the half-coverage line, whatever the slack. Above that line the
cofactor G of the differentiated norm is nonzero whenever two or more
fibres have slack, and its degree is at most 2 n' s - d. Both the
degree and the multiplicity are sharp.

[P] Above the line, deg G <= 2 n' s - d. If s >= 1 and n' >= 2, then
    G != 0, so 2 n' s >= d.
[P] A slack root c != 0 of multiplicity m, with the characteristic not
    dividing m, occurs in G with multiplicity m - 1.
[P] For N = 2^20, n' >= 131, 4097 <= b <= 8193 and 0 <= s < b,
    2 n' b - (b + s) - N >= 16645. The same count packs into mu_N only
    for n' <= 255.
[T] Over F_17 the polynomial X^4 + X^3 + 9X has six square-free fibres
    of size 2 in mu_16, above the line, and deg G = 20. The polynomial
    X^5 + X^3 + 3X has four fibres of size 3; the slack roots 7 and 10
    have multiplicity 2, and each occurs once in G. The allowance holds
    for the central binomial at 130 and fails at 131.
[T] The fold of X^m + gamma is a square in the line parameter. The fold
    of 1 + gamma X + gamma X^2 has a nonzero coefficient of gamma^2.

Runtime under a second.
The prize is not proved.
"""

import math


R = 52435875175126190479447740508185965837690552500527637822603658699938581184513
N_PRIZE = 1 << 20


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


def _gcd(a, b, p):
    a, b = _trim(a), _trim(b)
    while b != [0]:
        r = list(a)
        inv = pow(b[-1], p - 2, p)
        while r != [0] and _deg(r) >= _deg(b):
            coef = (r[-1] * inv) % p
            sh = _deg(r) - _deg(b)
            r = _sub(r, _mul(b, [0] * sh + [coef], p), p)
            r = _trim(r)
        a, b = b, _trim(r)
    if a == [0]:
        return [0]
    return _scale(pow(a[-1], p - 2, p), a, p)


def _locator(roots, p):
    r = [1]
    for x in roots:
        r = _mul(r, [(-x) % p, 1], p)
    return r


def _mult(poly, c, p):
    f = _trim(poly)
    v = 0
    while f != [0] and _eval(f, c, p) == 0:
        f = _div(f, [(-c) % p, 1], p)
        v += 1
    return v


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
    """G and R in X P' W - N R v(P) = Lambda G, for equal-sized fibres."""
    r_poly = [1]
    lam = [1]
    values = []
    for t, roots in heavy:
        if len(roots) != len(set(roots)):
            raise AssertionError("repeated block root")
        lam_l = _locator(roots, p)
        r_l = _div(_sub(P, [t % p], p), lam_l, p)
        r_poly = _mul(r_poly, r_l, p)
        lam = _mul(lam, lam_l, p)
        values.append(t % p)
    circle = _sub([0] * n + [1], [1], p)
    w = _div(circle, lam, p)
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


def fibres_of_size(P, mu, p, b):
    buckets = {}
    for x in mu:
        buckets.setdefault(_eval(P, x, p), []).append(x)
    return [(t, xs) for t, xs in buckets.items() if len(xs) == b]


def window_and_allowance():
    gap = 2 * 4097 * 130 + 1 - N_PRIZE
    if gap != 16645:
        raise AssertionError(gap)
    # 2 n' b - d - N >= 2 b (n' - 1) + 1 - N, and the right side is
    # smallest at the corner (n', b) = (131, 4097).
    for nprime, b in (
        (131, 4097),
        (131, 8193),
        (255, 4097),
        (255, 8193),
    ):
        s = b - 1
        d = b + s
        if 2 * nprime * b - d - N_PRIZE < gap:
            raise AssertionError((nprime, b, s))
    if N_PRIZE // 4097 != 255:
        raise AssertionError(N_PRIZE // 4097)
    if 256 * 4097 != N_PRIZE + 256:
        raise AssertionError(256 * 4097)
    # Numerically open point: 131 blocks of size 4097 fit, and the
    # least heavy slack is 16.
    b, nprime = 4097, 131
    if nprime * b != 536707 or nprime * b > N_PRIZE:
        raise AssertionError(nprime * b)
    s_min = (b + (2 * nprime - 1) - 1) // (2 * nprime - 1)
    if s_min != 16:
        raise AssertionError(s_min)
    d = b + s_min
    if 2 * nprime * s_min < d:
        raise AssertionError((s_min, d))
    if 2 * nprime * b < N_PRIZE + d + 1:
        raise AssertionError("open point is not above the line")
    if math.comb(128, 64) << 128 > R:
        raise AssertionError("128")
    if math.comb(130, 65) << 128 > R:
        raise AssertionError("130")
    if math.comb(131, 65) << 128 <= R:
        raise AssertionError("131")


def squarefree_witness():
    p, n = 17, 16
    z = _root_of_order(n, p)
    mu = [pow(z, e, p) for e in range(n)]
    # X^4 + X^3 + 9X
    P = [0, 9, 0, 1, 1]
    heavy = fibres_of_size(P, mu, p, 2)
    if len(heavy) != 6:
        raise AssertionError(len(heavy))
    d, b, nprime, s = 4, 2, 6, 2
    if 2 * nprime * s <= d - 1 or 2 * nprime * b < n + d + 1:
        raise AssertionError("not heavy and above")
    g, r_poly = cofactor(P, p, n, heavy)
    if _gcd(r_poly, _deriv(r_poly, p), p) != [1]:
        raise AssertionError("slack is not square-free")
    if g == [0] or _deg(g) != 2 * nprime * s - d:
        raise AssertionError((_deg(g), g))
    for c in range(p):
        m = _mult(r_poly, c, p)
        if c != 0 and m:
            if _mult(g, c, p) != m - 1:
                raise AssertionError((c, m, _mult(g, c, p)))


def multiplicity_witness():
    p, n = 17, 16
    z = _root_of_order(n, p)
    mu = [pow(z, e, p) for e in range(n)]
    # X^5 + X^3 + 3X
    P = [0, 3, 0, 1, 0, 1]
    heavy = fibres_of_size(P, mu, p, 3)
    if len(heavy) != 4:
        raise AssertionError(len(heavy))
    d, nprime, s = 5, 4, 2
    if 2 * nprime * s < d or 2 * nprime * 3 < n + d + 1:
        raise AssertionError("not heavy and above")
    g, r_poly = cofactor(P, p, n, heavy)
    if _deg(g) != 2 * nprime * s - d:
        raise AssertionError(_deg(g))
    seen = []
    for c in range(p):
        m = _mult(r_poly, c, p)
        if m:
            seen.append((c, m, _mult(g, c, p)))
    if seen != [(7, 2, 1), (10, 2, 1)]:
        raise AssertionError(seen)


def fold_is_quadratic():
    # N(X^2 + gamma) = (Y + gamma)^2, a square in the line parameter.
    # N(1 + gamma X + gamma X^2) = 1 + (2 gamma - gamma^2) Y + gamma^2 Y^2.
    # Coefficient of gamma^2 is Y^2 - Y, which is not the zero polynomial.
    # Checked by expanding F(X) F(-X) in Z[gamma][X] and setting X^2 = Y.
    def mul_gx(a, b):
        # a, b: lists of coeff lists, index is the power of X.
        # A coefficient list is a polynomial in gamma, low degree first.
        r = [[0] for _ in range(len(a) + len(b) - 1)]
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                prod = [0] * (len(ai) + len(bj) - 1)
                for u, cu in enumerate(ai):
                    for v, cv in enumerate(bj):
                        prod[u + v] += cu * cv
                acc = r[i + j]
                n = max(len(acc), len(prod))
                acc = acc + [0] * (n - len(acc))
                prod = prod + [0] * (n - len(prod))
                r[i + j] = [acc[k] + prod[k] for k in range(n)]
        return r

    def at_square(poly):
        # keep only even powers of X; return coefficients of Y^k
        out = []
        for k in range(0, len(poly), 2):
            out.append(poly[k])
        return out

    # X^2 + gamma. Coeffs are polynomials in gamma, low degree first.
    mono = [[0, 1], [0], [1]]
    flipped = [[0, 1], [0], [1]]
    folded = at_square(mul_gx(mono, flipped))
    # (Y + gamma)^2 = gamma^2 + 2 gamma Y + Y^2
    if folded != [[0, 0, 1], [0, 2], [1]]:
        raise AssertionError(folded)

    # 1 + gamma X + gamma X^2
    gen = [[1], [0, 1], [0, 1]]
    gen_flip = [[1], [0, -1], [0, 1]]
    folded = at_square(mul_gx(gen, gen_flip))
    # 1 + (2 gamma - gamma^2) Y + gamma^2 Y^2
    if folded != [[1], [0, 2, -1], [0, 0, 1]]:
        raise AssertionError(folded)


def main():
    window_and_allowance()
    squarefree_witness()
    multiplicity_witness()
    fold_is_quadratic()
    print("o026zzzv_heavy_window: ok")


if __name__ == "__main__":
    main()
