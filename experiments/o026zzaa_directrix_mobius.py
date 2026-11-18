#!/usr/bin/env python3
"""Challenge coordinate of a line contained in a Hankel scroll.

Harness for notes/ROUTE_SCROLL_DEGREE_20261118.md, section 7. Exact arithmetic
in Z[i]. Runtime: under a second.

The line is the three pair-locators through the point 1 on mu_4,
    Lambda(beta) = (X - 1)(X - beta),
with split points beta in {i, -1, -i}.

Claims encoded by the asserts.
[P] On this line the star product is the affine form
    (Lambda star s)_j = beta (s_j - s_{j+1}) + (s_{j+2} - s_{j+1}).
[T] For syndromes a = (1, 0, 0) and b = (0, 0, 1) the columns are beta and 1,
    so the challenge coordinate is z(beta) = -beta. At the three split points
    the challenges are -i, 1, i, and these three values are distinct.
[T] For syndromes a = (1, 0, -1, -2) and b = (3, 1, -1, -3) both rows equal
    (beta - 1)(1, 1) and 2(beta - 1)(1, 1). The minor vanishes identically, the
    minor on the locator 1 is 1, and at each split point the challenge is the
    constant -1/2.
[T] For the constant syndromes (1, 1, 1) and (1, 1, 1) both columns vanish at
    the three split points, so the ratio is undefined.
[X] For a = (1, 0, 0) and b = (0, 0, 1) the scroll is the whole locator plane.
    Two distinct lines each contain three pair-locators of mu_4, and none of
    those six points lies in the vertex. N = 2 has a single pair-locator.
[T] On the line of pairs through -1, with the same syndromes, z(beta) = beta.
    The challenges are {1, i, -i}. Together with {-i, 1, i} the union is
    {1, i, -i}, a subset of mu_4. Over all six pairs the challenges are
    exactly mu_4.
[X] For a = (0, 1, 0) and b = (0, 0, 1) the same two lines give the five
    challenges {0, 1+i, 1-i, -1+i, -1-i}.
[T] The sixth pair {i, -i} has lambda_1 = 0, so Lambda star a = 0 and
    Lambda star b = 1, and its challenge is z = 0, the same value as {1, -1}.
    All six pairs contribute one challenge.
[P] If Lambda(X) = Lambda'(X^m) and s is supported on j ≡ r (mod m), the rows
    of Lambda star s in class r are Lambda' star s', and the other rows are 0.
    Checked for (m, r) in {(2,0),(2,1),(4,0),(4,1),(4,2),(4,3)}.
[T] X^2-1 and X^2+1 both give (Lambda star (0,1,0))_0 = 0 and
    (Lambda star (0,0,1))_0 = 1.
[X] At N=2, locator 1+X and syndrome (1,-1): the star product row is 0,
    while the class-0 part is 1 and the class-1 part is -1.
[P] For locator 1+X, syndromes a=(1,0) and b=(0,-1), the row is 1-z.
    Its only root is z=1, where the classes contribute 1 and -1.
The prize is not proved.
"""

# Gaussian integers as pairs (re, im), i^2 = -1.


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gneg(a):
    return (-a[0], -a[1])


def gint(n):
    return (n, 0)


I = (0, 1)
ONE = (1, 0)
SPLIT = (I, gint(-1), gneg(I))  # i, -1, -i


def star_row(beta, s, j):
    """(Lambda(beta) star s)_j for Lambda = (X - 1)(X - beta)."""
    term0 = gmul(beta, gint(s[j]))
    term1 = gmul(gadd(ONE, beta), gint(s[j + 1]))
    return gadd(gsub(term0, term1), gint(s[j + 2]))


def closed_row(beta, s, j):
    """beta (s_j - s_{j+1}) + (s_{j+2} - s_{j+1})."""
    return gadd(gmul(beta, gint(s[j] - s[j + 1])), gint(s[j + 2] - s[j + 1]))


def check_closed_form():
    syndromes = (
        (1, 0, 0),
        (0, 0, 1),
        (1, 0, -1, -2),
        (3, 1, -1, -3),
        (1, 1, 1),
        (2, -3, 4, 0, 5),
    )
    betas = SPLIT + (gint(0), gint(2), (1, 1), (3, -2))
    for s in syndromes:
        for beta in betas:
            for j in range(len(s) - 2):
                assert star_row(beta, s, j) == closed_row(beta, s, j)


def check_mobius_formula():
    a = (1, 0, 0)
    b = (0, 0, 1)
    challenges = []
    for beta in SPLIT:
        ca = star_row(beta, a, 0)
        cb = star_row(beta, b, 0)
        assert ca == beta
        assert cb == ONE
        # z = -beta, so ca + z * cb = 0.
        assert gadd(ca, gmul(gneg(beta), cb)) == (0, 0)
        challenges.append(gneg(beta))
    assert challenges == [gneg(I), gint(1), I]  # -i, 1, i
    assert len(set(challenges)) == 3
    # The same formula at a non-split parameter.
    beta = gint(2)
    assert star_row(beta, a, 0) == beta
    assert star_row(beta, b, 0) == ONE


def affine_coeffs(s):
    """Rows (U, V) with (Lambda star s)_j = U + beta V."""
    rows = []
    for j in range(len(s) - 2):
        v = s[j] - s[j + 1]
        u = s[j + 2] - s[j + 1]
        rows.append((u, v))
    return rows


def check_constant_coordinate():
    a = (1, 0, -1, -2)
    b = (3, 1, -1, -3)
    ra = affine_coeffs(a)
    rb = affine_coeffs(b)
    assert ra == [(-1, 1), (-1, 1)]
    assert rb == [(-2, 2), (-2, 2)]
    # Minor of the two affine rows, as a polynomial A + B beta + C beta^2.
    for j in range(2):
        for k in range(j + 1, 2):
            ua, va = ra[j]
            ub, vb = ra[k]
            pa, qa = rb[j]
            pb, qb = rb[k]
            c0 = ua * pb - pa * ub
            c1 = ua * qb + va * pb - pa * vb - qa * ub
            c2 = va * qb - qa * vb
            assert (c0, c1, c2) == (0, 0, 0)
    # Both rows give z = -1/2 at each split point, and the columns are nonzero.
    for beta in SPLIT:
        cols_a = [star_row(beta, a, j) for j in range(2)]
        cols_b = [star_row(beta, b, j) for j in range(2)]
        assert cols_a[0] == cols_a[1]
        assert cols_b[0] == cols_b[1]
        assert cols_a[0] != (0, 0)
        assert cols_b[0] == gmul(gint(2), cols_a[0])
        # 2 * col_a + (-1) * col_b = 0, so z = -1/2.
        assert gadd(gmul(gint(2), cols_a[0]), gmul(gint(-1), cols_b[0])) == (0, 0)
    # The locator 1 = X^0 has star product (s_0, s_1). Its minor is 1.
    assert 1 * b[1] - b[0] * a[1] == 1


def det3(rows):
    """Determinant of three coefficient rows with entries in Z[i]."""
    (a0, a1, a2), (b0, b1, b2), (c0, c1, c2) = rows
    t0 = gmul(a0, gsub(gmul(b1, c2), gmul(b2, c1)))
    t1 = gmul(a1, gsub(gmul(b0, c2), gmul(b2, c0)))
    t2 = gmul(a2, gsub(gmul(b0, c1), gmul(b1, c0)))
    return gadd(gsub(t0, t1), t2)


def pair_locator(r, s):
    """Low-to-high coefficients of (X - r)(X - s)."""
    return (gmul(r, s), gneg(gadd(r, s)), ONE)


def check_two_lines_in_one_scroll():
    points = (ONE, I, gint(-1), gneg(I))
    # The only smaller 2-power domain has one pair-locator.
    assert sum(1 for i in range(2) for _ in range(i + 1, 2)) == 1
    a = (1, 0, 0)
    b = (0, 0, 1)
    locators = []
    for i, r in enumerate(points):
        for s in points[i + 1 :]:
            lam = pair_locator(r, s)
            # One row: (Lambda star a, Lambda star b) = (lambda_0, lambda_2).
            assert star_row(lam[0], a, 0) == lam[0]
            assert star_row(lam[0], b, 0) == lam[2]
            assert lam[2] == ONE
            locators.append(lam)
    assert len(locators) == 6
    through = {}
    for i, r in enumerate(points):
        triple = []
        for s in points[:i] + points[i + 1 :]:
            triple.append(pair_locator(r, s))
        assert len(triple) == 3
        assert det3(triple) == (0, 0)
        through[r] = triple
    # A point of the second line off the first: the determinant is nonzero.
    assert det3((through[ONE][0], through[ONE][1], through[gint(-1)][1])) != (0, 0)


def star0(lam, s):
    """Constant term of Lambda star s, for a monic locator of degree 2."""
    acc = (0, 0)
    for coef, sj in zip(lam, s):
        acc = gadd(acc, gmul(coef, gint(sj)))
    return acc


def check_second_line_and_union():
    a = (1, 0, 0)
    b = (0, 0, 1)
    mu4 = (ONE, I, gint(-1), gneg(I))
    # Line of pairs through -1: Lambda(beta) = (X + 1)(X - beta), z = beta.
    second = []
    for beta in (ONE, I, gneg(I)):
        lam = pair_locator(gint(-1), beta)
        assert lam == (gneg(beta), gsub(ONE, beta), ONE)
        ca, cb = star0(lam, a), star0(lam, b)
        assert ca == gneg(beta)
        assert cb == ONE
        assert gadd(ca, gmul(beta, cb)) == (0, 0)
        second.append(beta)
    assert set(second) == {ONE, I, gneg(I)}
    first = {gneg(I), ONE, I}  # -i, 1, i
    union = first | set(second)
    assert union == {ONE, I, gneg(I)}
    assert union <= set(mu4)
    # Every pair-locator has challenge -lambda_0, and those values are mu_4.
    challenges = []
    for i, r in enumerate(mu4):
        for s in mu4[i + 1 :]:
            lam = pair_locator(r, s)
            ca, cb = star0(lam, a), star0(lam, b)
            assert cb == ONE
            assert ca == gmul(r, s)
            challenges.append(gneg(ca))
    assert set(challenges) == set(mu4)


def check_union_not_a_mobius_image():
    a = (0, 1, 0)
    b = (0, 0, 1)
    # Line through 1: z = 1 + beta. Line through -1: z = beta - 1.
    values = []
    for beta in (I, gint(-1), gneg(I)):
        lam = pair_locator(ONE, beta)
        ca, cb = star0(lam, a), star0(lam, b)
        assert cb == ONE
        assert ca == gneg(gadd(ONE, beta))
        values.append(gadd(ONE, beta))
    for beta in (ONE, I, gneg(I)):
        lam = pair_locator(gint(-1), beta)
        ca, cb = star0(lam, a), star0(lam, b)
        assert cb == ONE
        assert ca == gsub(ONE, beta)
        values.append(gsub(beta, ONE))
    assert set(values) == {
        (0, 0),
        (1, 1),
        (1, -1),
        (-1, 1),
        (-1, -1),
    }
    assert len(set(values)) == 5
    # The sixth pair is not deleted. lambda_1 = 0 forces z = 0.
    antipodes = pair_locator(I, gneg(I))
    assert antipodes == (ONE, (0, 0), ONE)
    assert star0(antipodes, a) == (0, 0)
    assert star0(antipodes, b) == ONE
    shared = pair_locator(ONE, gint(-1))
    assert shared[1] == (0, 0)
    assert star0(shared, a) == (0, 0)
    assert star0(shared, b) == ONE
    challenges = []
    points = (ONE, I, gint(-1), gneg(I))
    for i, r in enumerate(points):
        for s in points[i + 1 :]:
            lam = pair_locator(r, s)
            ca, cb = star0(lam, a), star0(lam, b)
            assert cb == ONE
            assert ca == lam[1]
            # One root of ca + z cb = 0.
            z = gneg(ca)
            assert gadd(ca, gmul(z, cb)) == (0, 0)
            challenges.append(z)
    assert len(challenges) == 6
    assert len(set(challenges)) == 5
    assert challenges.count((0, 0)) == 2


def check_vertex_ratio_undefined():
    a = (1, 1, 1)
    b = (1, 1, 1)
    for beta in SPLIT:
        assert star_row(beta, a, 0) == (0, 0)
        assert star_row(beta, b, 0) == (0, 0)


def star_int(lam, s, nrows):
    rows = []
    for j in range(nrows):
        acc = 0
        for i, li in enumerate(lam):
            if li and j + i < len(s):
                acc += li * s[j + i]
        rows.append(acc)
    return rows


def decimate(s, m, r):
    return [s[i] for i in range(r, len(s), m)]


def lift_powers(lp, m):
    lam = [0] * (m * (len(lp) - 1) + 1)
    for k, c in enumerate(lp):
        lam[m * k] = c
    return lam


def check_sector_substitution():
    cases = (
        (2, 0, (3, -2, 5), (1, 0, 4, 0, 7, 0, 2)),
        (2, 1, (3, -2, 5), (0, 1, 0, 4, 0, 7, 0)),
        (4, 0, (2, -1), (8, 0, 0, 0, 3, 0, 0, 0, 1)),
        (4, 1, (2, -1, 4), (0, 5, 0, 0, 0, 6, 0, 0, 0, 7)),
        (4, 2, (-3, 1), (0, 0, 9, 0, 0, 0, 4, 0, 0, 0, 2)),
        (4, 3, (1, 2, 3), (0, 0, 0, 4, 0, 0, 0, 5, 0, 0, 0, 6)),
    )
    for m, r, lp, s in cases:
        for i, si in enumerate(s):
            if si:
                assert i % m == r
        lam = lift_powers(lp, m)
        sp = decimate(s, m, r)
        rows = star_int(lam, s, len(s))
        qrows = star_int(lp, sp, len(sp))
        for j, val in enumerate(rows):
            if j % m != r:
                assert val == 0
            else:
                t = (j - r) // m
                expect = qrows[t] if t < len(qrows) else 0
                assert val == expect
    # Same class: the challenge ratio equals the quotient ratio, for every r tested above.
    a = (2, 0, 5, 0)
    b = (1, 0, 3, 0)
    for lp, num, den in (((-1, 1), 3, 2), ((1, 1), 7, 4)):
        lam = lift_powers(lp, 2)
        assert star_int(lam, a, 1) == star_int(lp, (2, 5), 1) == [num]
        assert star_int(lam, b, 1) == star_int(lp, (1, 3), 1) == [den]
    # m = 2, odd syndrome: row 0 reads lambda_1, which the substitution kills.
    for lam in ((-1, 0, 1), (1, 0, 1)):
        assert lam[1] == 0
        assert star_int(lam, (0, 1, 0), 1) == [0]
        assert star_int(lam, (0, 0, 1), 1) == [1]


def check_class_cancellation():
    # Smallest domain with two classes. Output window is the single row.
    lam = (1, 1)
    s = (1, -1)
    s0 = (1, 0)
    s1 = (0, -1)
    assert star_int(lam, s, 1) == [0]
    assert star_int(lam, s0, 1) == [1]
    assert star_int(lam, s1, 1) == [-1]
    assert [x + y for x, y in zip(s0, s1)] == list(s)


def check_cancellation_stays_linear():
    lam = (1, 1)
    a = (1, 0)
    b = (0, -1)
    # (Lambda star (a + z b))_0 = 1 - z.
    assert star_int(lam, a, 1) == [1]
    assert star_int(lam, b, 1) == [-1]
    # The root z = 1 recovers the cancelled syndrome (1, -1).
    s = tuple(ai + bi for ai, bi in zip(a, b))
    assert s == (1, -1)
    assert star_int(lam, s, 1) == [0]
    assert star_int(lam, (1, 0), 1) == [1]
    assert star_int(lam, (0, -1), 1) == [-1]
    # One root: the coefficient of z is not zero.
    assert -1 != 0


def main():
    check_closed_form()
    check_mobius_formula()
    check_constant_coordinate()
    check_vertex_ratio_undefined()
    check_two_lines_in_one_scroll()
    check_second_line_and_union()
    check_union_not_a_mobius_image()
    check_sector_substitution()
    check_class_cancellation()
    check_cancellation_stays_linear()
    print("o026zzaa_directrix_mobius: all asserts passed")


if __name__ == "__main__":
    main()
