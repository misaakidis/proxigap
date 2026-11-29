"""Squared residues of the heavy values, and the moments of the pushforward.

The polynomial acts by multiplication on the group algebra of mu_N. The
pushforward of counting measure is the spectral measure of that operator.
Its heavy atoms are the values taken at least b times. The residue of 1/h
at such an atom is 1/h'(t_l), and the sum of the squares of those residues
is the leading coefficient of the Bezout cofactor.

[P] Above the half-coverage line, if that energy is nonzero, the cofactor
    has degree exactly 2 n' s - d and leading coefficient -N times the
    energy.
[P] If s (n' - 1) < b, the energy cannot vanish above the line: vanishing
    would drop the degree by at least d and force the cofactor to be zero.
    At (131, 4097, 16) the degree is therefore 79.
[P] Let Q = P - P(0), of degree d < N, in characteristic greater than N.
    The first m = floor((N - 1) / d) moments of Q on mu_N vanish, so the
    spectral polynomial is t^N plus a remainder of degree at most N - m - 1.
    If n' distinct values are each attained at least b times, then
    (b - 1) n' <= N - m - 1.
[T] Over F_17 the degree, the leading coefficient, the moment gap, and the
    divisibility by h^{b-1} but not by h^b are attained. Over F_7 three
    nodes have energy zero, so the equality needs the energy hypothesis.
    On the whole band rectangle the moment inequality holds, and the
    difference is 1 at three corners.

Runtime under a second.
The prize is not proved.
"""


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
    s = 0
    for c in reversed(a):
        s = (s * x + c) % p
    return s


def _deriv(a, p):
    if len(a) <= 1:
        return [0]
    return _trim([((i + 1) * a[i + 1]) % p for i in range(len(a) - 1)]) or [0]


def _divmod(a, b, p):
    a, b = _trim(a), _trim(b)
    if b == [0]:
        raise ZeroDivisionError
    inv = pow(b[-1], p - 2, p)
    q = [0]
    while a != [0] and _deg(a) >= _deg(b):
        shift = _deg(a) - _deg(b)
        coef = (a[-1] * inv) % p
        term = [0] * shift + [coef]
        q = _add(q, term, p)
        a = _sub(a, _mul(b, term, p), p)
    return q, a


def _div(a, b, p):
    q, r = _divmod(a, b, p)
    if r != [0]:
        raise AssertionError(r)
    return q


def _locator(roots, p):
    out = [1]
    for rt in roots:
        out = _mul(out, [(-rt) % p, 1], p)
    return out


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


def _energy_and_cofactor(P, p, n, block):
    """Energy, leading coefficient of G, and the polynomials h, chi, r."""
    z = _root_of_order(n, p)
    mu = [pow(z, e, p) for e in range(n)]
    buckets = {}
    for x in mu:
        buckets.setdefault(_eval(P, x, p), []).append(x)
    heavy = [(t, xs) for t, xs in buckets.items() if len(xs) == block]
    values = [t % p for t, _ in heavy]
    energy = 0
    v = [0]
    r_poly = [1]
    lam = [1]
    for i, t in enumerate(values):
        hp = 1
        basis = [1]
        for j, s in enumerate(values):
            if i == j:
                continue
            hp = (hp * (t - s)) % p
            basis = _mul(basis, [(-s) % p, 1], p)
        inv = pow(hp, p - 2, p)
        energy = (energy + inv * inv) % p
        v = _add(v, _scale(inv * inv % p, basis, p), p)
        lam_l = _locator(heavy[i][1], p)
        r_l = _div(_sub(P, [t], p), lam_l, p)
        r_poly = _mul(r_poly, r_l, p)
        lam = _mul(lam, lam_l, p)
    v_of_p = [0]
    pk = [1]
    for coef in v:
        v_of_p = _add(v_of_p, _scale(coef, pk, p), p)
        pk = _mul(pk, P, p)
    circle = _sub([0] * n + [1], [1], p)
    w = _div(circle, lam, p)
    lhs = _sub(
        _mul(_mul([0, 1], _deriv(P, p), p), w, p),
        _scale(n % p, _mul(r_poly, v_of_p, p), p),
        p,
    )
    g = _div(lhs, lam, p)
    h = _locator(values, p)
    chi = [1]
    shifted = []
    origin = _eval(P, 0, p)
    for x in mu:
        qv = (_eval(P, x, p) - origin) % p
        shifted.append(qv)
        chi = _mul(chi, [(-qv) % p, 1], p)
    return {
        "nprime": len(heavy),
        "energy": energy,
        "lead_v": v[-1] if v else 0,
        "deg_v": _deg(v),
        "lead_g": g[-1] if g else 0,
        "deg_g": _deg(g),
        "h": h,
        "chi": chi,
        "shifted": shifted,
    }


def witnesses():
    p, n = 17, 16
    # X^4 + X^3 + 9X. Six fibres of size 2. Energy nonzero, degree exact.
    square = _energy_and_cofactor([0, 9, 0, 1, 1], p, n, 2)
    if square["nprime"] != 6 or square["energy"] == 0:
        raise AssertionError(square["energy"])
    if square["deg_v"] != 5 or square["lead_v"] != square["energy"]:
        raise AssertionError((square["deg_v"], square["lead_v"], square["energy"]))
    if square["deg_g"] != 2 * 6 * 2 - 4:
        raise AssertionError(square["deg_g"])
    if square["lead_g"] != (-n * square["energy"]) % p:
        raise AssertionError((square["lead_g"], square["energy"]))

    # X^5 + X^3 + 3X. Four fibres of size 3.
    mult = _energy_and_cofactor([0, 3, 0, 1, 0, 1], p, n, 3)
    if mult["nprime"] != 4 or mult["deg_g"] != 2 * 4 * 2 - 5:
        raise AssertionError((mult["nprime"], mult["deg_g"]))
    if mult["lead_g"] != (-n * mult["energy"]) % p or mult["energy"] == 0:
        raise AssertionError((mult["lead_g"], mult["energy"]))

    # Moments of Q = P - P(0), and the divided power h^{b-1}.
    info = square
    moments = []
    for k in range(1, 5):
        moments.append(sum(pow(v, k, p) for v in info["shifted"]) % p)
    if moments != [0, 0, 0, 16]:
        raise AssertionError(moments)
    chi = info["chi"]
    if len(chi) != n + 1 or chi[-1] != 1:
        raise AssertionError(len(chi))
    # Coefficients of t^{15}, t^{14}, t^{13} vanish; t^{12} does not.
    if chi[-2] != 0 or chi[-3] != 0 or chi[-4] != 0 or chi[-5] == 0:
        raise AssertionError(chi[-5:])
    r = chi[:]
    r[-1] = 0
    r = _trim(r)
    if _deg(r) != n - 3 - 1:
        raise AssertionError(_deg(r))
    rp = _deriv(r, p)
    tr = _trim([0] + rp)
    diff = _sub(tr, _scale(n % p, r, p), p)
    q, rem = _divmod(diff, info["h"], p)
    if rem != [0]:
        raise AssertionError("h does not divide")
    _, rem2 = _divmod(diff, _mul(info["h"], info["h"], p), p)
    if rem2 == [0]:
        raise AssertionError("h^2 divides")
    if _deg(diff) != _deg(r):
        raise AssertionError(_deg(diff))
    # (b - 1) n' = 6 and N - m - 1 = 12.
    if 1 * 6 > 12:
        raise AssertionError("witness bound")

    # A constant term does not create moments for the shifted polynomial.
    shifted_poly = _energy_and_cofactor([1, 9, 0, 1, 1], p, n, 2)
    moments = [
        sum(pow(v, k, p) for v in shifted_poly["shifted"]) % p
        for k in (1, 2, 3)
    ]
    if moments != [0, 0, 0]:
        raise AssertionError(moments)
    raw = [
        sum(pow(_eval([1, 9, 0, 1, 1], pow(_root_of_order(n, p), e, p), p), k, p)
            for e in range(n)) % p
        for k in (1, 2, 3)
    ]
    if raw != [n % p, n % p, n % p]:
        raise AssertionError(raw)


def energy_can_vanish():
    # Roots 0, 1, 5 over F_7. 5^2 - 5 + 1 = 21 ≡ 0, so the energy vanishes
    # and the interpolant of 1/h' has degree at most n' - 2.
    p = 7
    nodes = [0, 1, 5]
    energy = 0
    v = [0]
    for i, t in enumerate(nodes):
        hp = 1
        basis = [1]
        for j, s in enumerate(nodes):
            if i == j:
                continue
            hp = (hp * (t - s)) % p
            basis = _mul(basis, [(-s) % p, 1], p)
        inv = pow(hp, p - 2, p)
        energy = (energy + inv * inv) % p
        v = _add(v, _scale(inv * inv % p, basis, p), p)
    if energy != 0:
        raise AssertionError(energy)
    if _deg(v) > len(nodes) - 2:
        raise AssertionError(v)


def open_point_and_band():
    nprime, b = 131, 4097
    s = 16
    d = b + s
    if s * (nprime - 1) >= b:
        raise AssertionError("not in the forced-energy range")
    if 2 * nprime * s - d != 79:
        raise AssertionError(2 * nprime * s - d)
    if 2 * nprime * s - 2 * d >= 0:
        raise AssertionError(2 * nprime * s - 2 * d)
    # Vanishing of the energy would put both summands strictly below deg Lambda.
    deg_lambda = nprime * b
    deg_xpw = N_PRIZE + d - deg_lambda
    deg_rv_drop = nprime * s + d * (nprime - 2)
    if deg_xpw >= deg_lambda or deg_rv_drop >= deg_lambda:
        raise AssertionError((deg_xpw, deg_rv_drop, deg_lambda))

    corners = {(155, 6765), (165, 6355), (205, 5115)}
    seen = set()
    least = None
    count = 0
    for n in range(131, 256):
        q = 2 * n - 1
        for block in range(4097, 8194):
            if n * block > N_PRIZE:
                continue
            slack = (block + q - 1) // q
            if slack >= block:
                continue
            degree = block + slack
            if 2 * n * block - degree - N_PRIZE < 16645:
                raise AssertionError((n, block, slack))
            moment = (N_PRIZE - 1) // degree
            gap = (N_PRIZE - moment - 1) - (block - 1) * n
            if gap < 1:
                raise AssertionError((n, block, slack, gap))
            if (n, block) in corners:
                if gap != 1:
                    raise AssertionError((n, block, gap))
                seen.add((n, block))
            if least is None or gap < least:
                least = gap
            count += 1
    if seen != corners:
        raise AssertionError(seen)
    if least != 1:
        raise AssertionError(least)
    if count < 1000:
        raise AssertionError(count)


def main():
    witnesses()
    energy_can_vanish()
    open_point_and_band()
    print("o026zzzw_spectral_energy: ok")


if __name__ == "__main__":
    main()
