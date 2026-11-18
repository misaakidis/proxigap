#!/usr/bin/env python3
"""Line intersections of the Hankel scroll and of the split locus on mu_N.

Harness for notes/ROUTE_SCROLL_DEGREE_20261118.md. Exact integer arithmetic in
Z[zeta_8] = Z[X]/(X^4+1), together with one census in F_65537 justified by an
l1 bound of 48 on 3x3 locator minors (48 < 65537). Runtime: a few seconds.

Claims encoded by the asserts.
[P] A line not contained in a determinantal scroll of 2xc matrices meets it in
    at most 2 points. The Segre P^1 x P^2 has degree 3 and an explicit secant
    meets it in 2 points. An explicit Hankel scroll of excess 3 meets the line
    Lambda = 1 + s X in the two parameters s = 0 and s = -1.
[P] On mu_8 the four locators X^2 - eta, eta in mu_4, lie on one line. For the
    odd syndromes (0,1,0,4) and (0,3,0,1) the minor on a general locator is
    -11 λ1 λ2, so the scroll is two lines, the fold line is one component, and
    the four ruling coordinates are distinct.
[X] On mu_4 the three pairs through 1 are collinear. Against the first two rows
    the other three determinants are -4, -2-2i and -4i. The fold line is the two
    antipodal pairs and no third.
[X] The locators of {0,1}, {2,6}, {3,4} on mu_8 are collinear, the line contains
    no fourth pair-locator, and the line is not the evaluation line, the fold
    line, or a mirror line.
[X] Graeffe sends those three locators to points of determinant 8 zeta^2, and
    sends three fold locators X^2, X^2-zeta^2, X^2+1 to points of determinant -8.
[T] Sizes of lines meeting the pair-locus in at least 3 points:
    N=4:  {3: 4}
    N=8:  {3: 20, 4: 5, 7: 8} with 16 lines of size 3 outside the three families
    N=16: {3: 544, 7: 8, 8: 9, 15: 16}
    N=32: {3: 6720, 15: 16, 16: 17, 31: 32}
The prize is not proved.
"""

import itertools
from collections import defaultdict

P = 65537
G = 3
DEG8 = 4


def mul8(a, b):
    c = [0] * DEG8
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if not bj:
                continue
            k = i + j
            if k < DEG8:
                c[k] += ai * bj
            else:
                c[k - DEG8] -= ai * bj
    return c


def add8(a, b):
    return [x + y for x, y in zip(a, b)]


def sub8(a, b):
    return [x - y for x, y in zip(a, b)]


def smul8(s, a):
    return [s * x for x in a]


def pow8(exp):
    exp %= 8
    v = [0] * DEG8
    if exp < DEG8:
        v[exp] = 1
    else:
        v[exp - DEG8] = -1
    return v


def pair_coeffs(a, b):
    """Low-to-high coefficients of (X - zeta^a)(X - zeta^b) in Z[zeta_8]."""
    za, zb = pow8(a), pow8(b)
    const = mul8(za, zb)
    lin = smul8(-1, add8(za, zb))
    lead = pow8(0)
    return [const, lin, lead]


def det3(rows):
    """Determinant of a 3x3 matrix with entries in Z[zeta_8]."""
    a = rows

    def mm(u, v):
        return mul8(u, v)

    t1 = sub8(mm(a[1][1], a[2][2]), mm(a[1][2], a[2][1]))
    t2 = sub8(mm(a[1][0], a[2][2]), mm(a[1][2], a[2][0]))
    t3 = sub8(mm(a[1][0], a[2][1]), mm(a[1][1], a[2][0]))
    return add8(sub8(mm(a[0][0], t1), mm(a[0][1], t2)), mm(a[0][2], t3))


def zero(v):
    return all(x == 0 for x in v)


def segre_degree_and_secant():
    """Degree of the Segre threefold is 3; a secant meets it in 2 points."""
    # Plane a = (x, y, z), b = (y, z, x) inside the P^5 of 2x3 matrices.
    # Rank <= 1 iff y^2 = xz, x^2 = yz, z^2 = xy.
    # z = 0 forces x = y = 0. In the chart z = 1 the system is x = y^2,
    # y^4 = y, xy = 1, hence y^3 = 1 and x = y^2.
    omega = [0, 1]  # root of T^2 + T + 1, stored as c0 + c1 omega, omega^2 = -1 - omega
    # arithmetic not needed: check the three points (1,1,1), (omega^2, omega, 1),
    # (omega, omega^2, 1) by the relations omega^2 + omega + 1 = 0 and omega^3 = 1.

    def check(x, y, z):
        # compare products in Z[omega] represented as pairs (c0, c1)
        def eq(u, v):
            return u == v

        return eq(mul_om(y, y), mul_om(x, z)) and eq(mul_om(x, x), mul_om(y, z)) and eq(
            mul_om(z, z), mul_om(x, y)
        )

    one = (1, 0)
    om = (0, 1)
    om2 = (-1, -1)  # omega^2 = -1 - omega
    assert check(one, one, one)
    assert check(om2, om, one)
    assert check(om, om2, one)
    # y(y^3 - 1) = y^4 - y, so the chart z = 1 has exactly the three cube roots.
    # Secant of E_00 and E_11: matrix ((1-lam, 0, 0), (0, lam, 0)).
    # The only nonzero minor is lam(1-lam).
    for lam in (0, 1):
        assert lam * (1 - lam) == 0
    for lam in (-1, 2, 3):
        assert lam * (1 - lam) != 0


def mul_om(u, v):
    """Product in Z[omega], omega^2 + omega + 1 = 0."""
    c0 = u[0] * v[0] - u[1] * v[1]
    c1 = u[0] * v[1] + u[1] * v[0] - u[1] * v[1]
    return (c0, c1)


def hankel_two_points():
    """Excess c = 3, line Lambda = 1 + s X, meets the scroll at s = 0 and s = -1."""
    a = (-2, -2, -2, -2, -2)
    b = (-2, -2, -2, -1, -2)

    def minor(j, k):
        p0, p1 = a[j], a[j + 1]
        q0, q1 = b[k], b[k + 1]
        r0, r1 = a[k], a[k + 1]
        t0, t1 = b[j], b[j + 1]
        return (
            p0 * q0 - r0 * t0,
            p0 * q1 + p1 * q0 - r0 * t1 - r1 * t0,
            p1 * q1 - r1 * t1,
        )

    polys = [minor(0, 1), minor(0, 2), minor(1, 2)]
    assert polys[0] == (0, 0, 0)
    assert polys[1] == (0, -2, -2)
    assert polys[2] == (0, -2, -2)

    def ev(poly, s):
        return poly[0] + poly[1] * s + poly[2] * s * s

    for s in (0, -1):
        assert all(ev(poly, s) == 0 for poly in polys)
    for s in (1, 2, -2):
        assert any(ev(poly, s) != 0 for poly in polys)


def sector_directrix():
    """Four coset locators on span{1, X^2}, one minor identically zero, four z."""
    # Lambda = A + B X^2. Syndromes supported on odd indices of a length-4 window.
    a_s = (0, 1, 0, 4)
    b_s = (0, 3, 0, 1)
    assert a_s[0] == a_s[2] == b_s[0] == b_s[2] == 0
    # Row j = 0 of Lambda star s is A s_0 + B s_2 = 0. The single minor is 0 * (anything).
    ratios = []
    for exp in (0, 2, 4, 6):
        A = smul8(-1, pow8(exp))
        B = pow8(0)
        num = smul8(-1, add8(smul8(a_s[1], A), smul8(a_s[3], B)))
        den = add8(smul8(b_s[1], A), smul8(b_s[3], B))
        assert not zero(den)
        ratios.append((num, den))
    for i, j in itertools.combinations(range(4), 2):
        n1, d1 = ratios[i]
        n2, d2 = ratios[j]
        assert not zero(sub8(mul8(n1, d2), mul8(n2, d1)))
    # The one minor on a general locator λ0 + λ1 X + λ2 X^2 is -11 λ1 λ2.
    a1, a3, b1, b3 = a_s[1], a_s[3], b_s[1], b_s[3]
    assert a1 * b3 - b1 * a3 == -11
    # Minor of rows (λ1 a1, λ1 b1) and (λ0 a1 + λ2 a3, λ0 b1 + λ2 b3).
    for lam in ((1, 0, 3), (2, 5, 7), (4, 1, 0), (0, 1, 1)):
        l0, l1, l2 = lam
        minor = (l1 * a1) * (l0 * b1 + l2 * b3) - (l1 * b1) * (l0 * a1 + l2 * a3)
        assert minor == -11 * l1 * l2


def graeffe(const, lin, lead):
    c0 = mul8(const, const)
    c1 = sub8(smul8(2, mul8(const, lead)), mul8(lin, lin))
    c2 = mul8(lead, lead)
    return [c0, c1, c2]


def asymmetric_line():
    sets = list(itertools.combinations(range(8), 2))
    rows = {T: pair_coeffs(*T) for T in sets}
    ex = ((0, 1), (2, 6), (3, 4))
    assert zero(det3([rows[T] for T in ex]))
    members = []
    base = [rows[ex[0]], rows[ex[1]]]
    for T, row in rows.items():
        if zero(det3(base + [row])):
            members.append(T)
    assert sorted(members) == sorted(ex)
    assert set(ex[0]).intersection(*ex[1:]) == set()
    sums = sorted((a + b) % 8 for a, b in ex)
    assert sums == [0, 1, 7]
    antipodal = [T for T in ex if (T[1] - T[0]) % 8 == 4]
    assert antipodal == [(2, 6)]
    images = [graeffe(*rows[T]) for T in ex]
    image_det = det3(images)
    assert image_det == [0, 0, 8, 0]


def zeta(N):
    return pow(G, (P - 1) // N, P)


def all_locators(N):
    z = zeta(N)
    pts = []
    for a, b in itertools.combinations(range(N), 2):
        ra, rb = pow(z, a, P), pow(z, b, P)
        # low-to-high: (ra*rb, -(ra+rb), 1)
        pts.append(((a, b), ((ra * rb) % P, (-(ra + rb)) % P, 1)))
    return pts


def plucker(u, v):
    coords = []
    for i in range(3):
        for j in range(i + 1, 3):
            coords.append((u[i] * v[j] - u[j] * v[i]) % P)
    for c in coords:
        if c:
            inv = pow(int(c), P - 2, P)
            return tuple((x * inv) % P for x in coords)
    raise AssertionError("duplicate locator")


def census_lines(N):
    pts = all_locators(N)
    groups = defaultdict(set)
    for i, j in itertools.combinations(range(len(pts)), 2):
        key = plucker(pts[i][1], pts[j][1])
        groups[key].add(pts[i][0])
        groups[key].add(pts[j][0])
    lines = []
    for members in groups.values():
        if len(members) >= 3:
            lines.append(frozenset(members))
    return lines


def symmetric_lines(N):
    """Evaluation, fold, and mirror lines, as frozensets of pairs."""
    found = {}
    for alpha in range(N):
        members = frozenset((min(alpha, beta), max(alpha, beta)) for beta in range(N) if beta != alpha)
        found[members] = ("evaluation", N - 1)
    fold = frozenset((i, i + N // 2) for i in range(N // 2))
    if len(fold) >= 3:
        found[fold] = ("fold", N // 2)
    for delta in range(N):
        members = []
        seen = set()
        for i in range(N):
            j = (delta - i) % N
            if i == j or i in seen:
                continue
            seen.add(i)
            seen.add(j)
            members.append((min(i, j), max(i, j)))
        if len(members) >= 3:
            found[frozenset(members)] = ("mirror", len(members))
    return found


def check_census(N, expected_hist, expected_residual):
    lines = census_lines(N)
    hist = {}
    for line in lines:
        hist[len(line)] = hist.get(len(line), 0) + 1
    assert hist == expected_hist, (N, hist)
    families = symmetric_lines(N)
    residual = []
    for line in lines:
        if line not in families:
            residual.append(line)
        else:
            kind, size = families[line]
            assert len(line) == size
    assert all(len(line) == 3 for line in residual)
    assert len(residual) == expected_residual
    # Every constructed family of size >= 3 occurs.
    for members, (kind, size) in families.items():
        assert members in set(lines)


def l1_bound_stated():
    """A 3x3 minor of pair-locators has l1-norm at most 48 in Z[zeta_{2^m}]."""
    # Columns are (product, -sum, 1). A root of unity has l1-norm 1, a sum of
    # two has l1-norm at most 2, and the leading 1 has l1-norm 1. Every entry
    # therefore has l1-norm at most 2. Each of the six Leibniz terms has
    # l1-norm at most 8, so the determinant has l1-norm at most 48.
    assert 6 * (2 ** 3) == 48
    assert 48 < P


def evaluation_line_mu4():
    """Exactly the three pairs through 0 are collinear over Z[i]."""

    def mul(u, v):
        return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    def add(u, v):
        return (u[0] + v[0], u[1] + v[1])

    def sub(u, v):
        return (u[0] - v[0], u[1] - v[1])

    def sm(s, u):
        return (s * u[0], s * u[1])

    one = (1, 0)
    powers = [one, (0, 1), (-1, 0), (0, -1)]

    def pair(a, b):
        za, zb = powers[a], powers[b]
        return [mul(za, zb), sm(-1, add(za, zb)), one]

    def det(rows):
        a = rows

        def mm(u, v):
            return mul(u, v)

        t1 = sub(mm(a[1][1], a[2][2]), mm(a[1][2], a[2][1]))
        t2 = sub(mm(a[1][0], a[2][2]), mm(a[1][2], a[2][0]))
        t3 = sub(mm(a[1][0], a[2][1]), mm(a[1][1], a[2][0]))
        return add(sub(mm(a[0][0], t1), mm(a[0][1], t2)), mm(a[0][2], t3))

    rows = {T: pair(*T) for T in itertools.combinations(range(4), 2)}
    base = [rows[(0, 1)], rows[(0, 2)]]
    members = [T for T, row in rows.items() if det(base + [row]) == (0, 0)]
    assert sorted(members) == [(0, 1), (0, 2), (0, 3)]
    assert det([rows[T] for T in members]) == (0, 0)
    assert det(base + [rows[(1, 2)]]) == (-4, 0)
    assert det(base + [rows[(1, 3)]]) == (-2, -2)
    assert det(base + [rows[(2, 3)]]) == (0, -4)
    # The fold line span{1, X^2} is the two antipodal pairs, and no third.
    fold = [T for T, row in rows.items() if row[1] == (0, 0)]
    assert sorted(fold) == [(0, 2), (1, 3)]


def fold_graeffe_not_a_line():
    """Three locators on the fold line have non-collinear Graeffe images."""

    def image(exp):
        const = smul8(-1, pow8(exp))
        lin = [0, 0, 0, 0]
        lead = pow8(0)
        return graeffe(const, lin, lead)

    assert det3([image(0), image(2), image(4)]) == [-8, 0, 0, 0]


def main():
    segre_degree_and_secant()
    hankel_two_points()
    sector_directrix()
    evaluation_line_mu4()
    asymmetric_line()
    fold_graeffe_not_a_line()
    l1_bound_stated()
    check_census(4, {3: 4}, 0)
    check_census(8, {3: 20, 4: 5, 7: 8}, 16)
    check_census(16, {3: 544, 7: 8, 8: 9, 15: 16}, 544)
    check_census(32, {3: 6720, 15: 16, 16: 17, 31: 32}, 6720)
    print("o026zzn_scroll_degree: all asserts passed")


if __name__ == "__main__":
    main()
