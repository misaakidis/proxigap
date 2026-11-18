"""Degree of a rational function under the even/odd fold.

For f = P/Q, deg f = deg P - deg Q, with deg 0 = -infinity. The fold is the
unique splitting f(x) = f_e(x^2) + x f_o(x^2). Polynomials are split by
P = P_e(x^2) + x P_o(x^2), and the sector numerators and the common
denominator are

    A = P_e Q_e - y P_o Q_o,  B = P_o Q_e - P_e Q_o,  D = Q_e^2 - y Q_o^2,

so f_e = A/D and f_o = B/D. The identity under test is

    deg f = max(2 deg f_e, 2 deg f_o + 1).

Claims asserted, exact arithmetic over Q:
  [T] the zero polynomial has degree -infinity, and both sectors do;
  [T] 1 + x has degree 1, both sectors are the constant 1 of degree 0,
      and max(0, 1) = 1. These are the two sequences of the N = 2
      rank-sum counterexample, read as polynomials;
  [T] the same identity on every numerator/denominator pair with
      coefficients in {-1, 0, 1} and degree at most 4 (58806 pairs),
      and every pair with coefficients in {-2, -1, 0, 1, 2} and degree
      at most 2 (15500 pairs). On the 6480 pairs of degree at most 3
      with coefficients in {-1, 0, 1}, the degrees after cancelling the
      sector fractions agree with the unreduced differences;
  [T] 1/(1 - x) has degree -1, both sectors equal 1/(1 - y) of degree -1,
      and max(-2, -1) = -1;
  [X] the Hankel rank of the coefficient sequence is a different integer.
      For 1 + x the top-left 2 by 2 Hankel is [[1, 1], [1, 0]], determinant
      -1, so the rank is 2. For 1/(1 - x) the Hankel is the all-ones
      matrix, of rank 1. The denominator degrees of that function and of
      its two sectors are 1, 1, 1, and max(2, 3) = 3.
  [P] deg(Q_e^2 - y Q_o^2) = deg Q, checked on every denominator in the
      censuses above.
  [P] the reduced denominator of A/D has degree deg Q - deg gcd(A, D),
      and the reduced denominator of B/D has degree deg Q - deg gcd(B, D).
      Checked on the 6480 pairs of degree at most 3 with coefficients in
      {-1, 0, 1}, including the zero numerator.
  [X] For f = 1/(x^4 - 2), D = (y^2 - 2)^2 and A = y^2 - 2, so
      gcd(A, D) = y^2 - 2. This factor has degree 2 and no rational root.
  [P] For a locator Q of a subset T of mu_N, N = 2^n,
      D(y) = (-1)^|T| prod_{alpha in T} (y - alpha^2) over Q(zeta_N).
      Every irreducible factor of gcd(A, D) and of gcd(B, D) is y - alpha^2
      for some alpha in T.
  [T] At N = 8 and T = {1, -1, i}, with numerator 1,
      D = -(y - 1)^2 (y + 1) and both gcds are y - 1.
      The same product formula for D holds for every nonempty subset of mu_8.
  [X] The norm of the key-equation window is not the folded key equation.
      For T = {1} subset mu_2 and s = (1, -1), the window is the constant
      -2 and its norm is 4. The folded windows are empty.
      For the same word at length 4, s = (1, -1, 1, -1), the norm is
      4 + 4y + 4y^2, while both folded windows are the zero sequence.
  [X] No polynomials E, R satisfy
      G = (x - 1) E + (x^2 - 1) R for that length-4 window.
      G(1) = -2, while both factors on the right vanish at x = 1.
  [P] If the cyclic convolution Lambda star s is zero and
      Lambda = prod_{alpha in T}(x - alpha), then prod (y - alpha^2)
      annihilates both folded syndromes.
  [T] The point mass at 1 on mu_2, and every point mass on every
      nonempty subset of mu_8, together with the sum of those masses.
  [P] The unique z with Lambda star (a + z b) = 0 is a challenge of the
      folded locator on both parities.
  [T] N = 4, T = {1}, a = (-4, 1, -9, -14), b = (1, 0, 2, 3), z = 5.
      N = 4, T = {1, -1}, a = (0, -1, 3, -4), b = (1, 0, 0, 1), z = 3.
  [P] For two locators the unordered pair of unique challenges equals the
      unordered pair of the unique folded challenges, a vanished folded
      denominator removing that value.
  [T] N = 4, Lambda = x - 1 and Gamma = x^2 + 1, a = (1, 0, -1, 0),
      b = (0, 1, 2, 1): the challenges are 1 and 0.
  [X] N = 4, Lambda = x - 1, a = (1, 1, 0, 0), b = (1, 1, 1, 0).
      Even and odd pairings are -1 and 1 on both syndromes, and neither
      cyclic column is zero.
Runtime: about fifteen seconds.
"""

from fractions import Fraction
from itertools import product


def trim(poly):
    poly = list(poly)
    while poly and poly[-1] == 0:
        poly.pop()
    return tuple(poly)


def as_fractions(poly):
    return trim(Fraction(c) for c in poly)


def degree(poly):
    poly = trim(poly)
    if not poly:
        return None
    return len(poly) - 1


def add(left, right):
    length = max(len(left), len(right))
    return trim(
        (left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)
        for i in range(length)
    )


def mul(left, right):
    if not left or not right:
        return ()
    out = [0] * (len(left) + len(right) - 1)
    for i, ai in enumerate(left):
        for j, bj in enumerate(right):
            out[i + j] += ai * bj
    return trim(out)


def scale_y(poly):
    if not poly:
        return ()
    return (0,) + tuple(poly)


def split(poly):
    even = trim(poly[i] for i in range(0, len(poly), 2))
    odd = trim(poly[i] for i in range(1, len(poly), 2))
    return even, odd


def negate_argument(poly):
    return trim(((-1) ** i) * c for i, c in enumerate(poly))


def compose(even, odd):
    """even(x^2) + x odd(x^2), as a polynomial in x."""
    out = {}
    for i, coeff in enumerate(even):
        out[2 * i] = out.get(2 * i, 0) + coeff
    for i, coeff in enumerate(odd):
        out[2 * i + 1] = out.get(2 * i + 1, 0) + coeff
    if not out:
        return ()
    last = max(out)
    return trim(out.get(i, 0) for i in range(last + 1))


def divmod_poly(numer, denom):
    numer = list(as_fractions(numer))
    denom = list(as_fractions(denom))
    if not denom:
        raise ZeroDivisionError
    if len(numer) < len(denom):
        return (), trim(numer)
    quot = [Fraction(0)] * (len(numer) - len(denom) + 1)
    while numer and len(numer) >= len(denom):
        factor = numer[-1] / denom[-1]
        shift = len(numer) - len(denom)
        quot[shift] = factor
        for i, coeff in enumerate(denom):
            numer[i + shift] -= factor * coeff
        numer = list(trim(numer))
    return trim(quot), trim(numer)


def monic(poly):
    poly = trim(poly)
    if not poly:
        return ()
    lead = poly[-1]
    return trim(c / lead for c in poly)


def gcd_poly(left, right):
    left, right = as_fractions(left), as_fractions(right)
    while right:
        left, right = right, divmod_poly(left, right)[1]
    return monic(left)


def cancel(numer, denom):
    common = gcd_poly(numer, denom)
    quot_n, rem_n = divmod_poly(numer, common)
    quot_d, rem_d = divmod_poly(denom, common)
    if rem_n or rem_d:
        raise AssertionError("gcd did not divide")
    return quot_n, quot_d


def ratio_degree(numer, denom):
    numer, denom = cancel(numer, denom)
    if not numer:
        return None
    return degree(numer) - degree(denom)


def sector_polynomials(numer, denom):
    pe, po = split(numer)
    qe, qo = split(denom)
    a_poly = add(mul(pe, qe), scale_y(tuple(-c for c in mul(po, qo))))
    b_poly = add(mul(po, qe), tuple(-c for c in mul(pe, qo)))
    d_poly = add(mul(qe, qe), scale_y(tuple(-c for c in mul(qo, qo))))
    return a_poly, b_poly, d_poly


def folded_degree(even_deg, odd_deg):
    candidates = []
    if even_deg is not None:
        candidates.append(2 * even_deg)
    if odd_deg is not None:
        candidates.append(2 * odd_deg + 1)
    if not candidates:
        return None
    return max(candidates)


def difference(numer_deg, denom_deg):
    if numer_deg is None:
        return None
    return numer_deg - denom_deg


def degrees_of(numer, denom):
    """Degrees from the unreduced sector polynomials.

    Cancelling a common factor subtracts the same integer from both
    degrees, so deg(A/D) = deg A - deg D before or after reduction.
    """
    a_poly, b_poly, d_poly = sector_polynomials(numer, denom)
    if compose(a_poly, b_poly) != mul(numer, negate_argument(denom)):
        raise AssertionError("sector split disagrees with P(x) Q(-x)")
    if compose(d_poly, ()) != mul(denom, negate_argument(denom)):
        raise AssertionError("denominator split disagrees with Q(x) Q(-x)")
    if degree(d_poly) != degree(denom):
        raise AssertionError("deg D != deg Q")
    denom_deg = degree(d_poly)
    whole = difference(degree(numer), degree(denom))
    even = difference(degree(a_poly), denom_deg)
    odd = difference(degree(b_poly), denom_deg)
    return whole, even, odd


def assert_identity(numer, denom):
    whole, even, odd = degrees_of(numer, denom)
    if whole != folded_degree(even, odd):
        raise AssertionError((numer, denom, whole, even, odd))
    return whole, even, odd


def denominator_degree(numer, denom):
    _, reduced_den = cancel(numer, denom)
    deg = degree(reduced_den)
    return 0 if deg is None else deg


def assert_sector_denominators(numer, denom):
    """Reduced sector denominators drop by gcd with D, and by nothing else."""
    a_poly, b_poly, d_poly = sector_polynomials(numer, denom)
    whole = degree(as_fractions(denom))
    for numer_poly in (a_poly, b_poly):
        dropped = degree(gcd_poly(numer_poly, d_poly))
        if denominator_degree(numer_poly, d_poly) != whole - dropped:
            raise AssertionError((numer, denom, numer_poly, d_poly))


def assert_reduction_preserves(numer, denom):
    whole, even, odd = assert_identity(numer, denom)
    a_poly, b_poly, d_poly = sector_polynomials(numer, denom)
    reduced = (
        ratio_degree(numer, denom),
        ratio_degree(a_poly, d_poly),
        ratio_degree(b_poly, d_poly),
    )
    if reduced != (whole, even, odd):
        raise AssertionError((numer, denom, reduced, (whole, even, odd)))
    assert_sector_denominators(numer, denom)
    return whole, even, odd


def polynomials(coeff_range, max_degree):
    coeffs = range(-coeff_range, coeff_range + 1)
    return list(product(coeffs, repeat=max_degree + 1))


def census(coeff_range, max_degree, reduce=False):
    polys = polynomials(coeff_range, max_degree)
    checked = 0
    check = assert_reduction_preserves if reduce else assert_identity
    for numer in polys:
        for denom in polys:
            if all(c == 0 for c in denom):
                continue
            check(numer, denom)
            checked += 1
    return checked


def rank(rows):
    matrix = [[Fraction(entry) for entry in row] for row in rows]
    nrows = len(matrix)
    ncols = len(matrix[0])
    rk = 0
    col = 0
    while rk < nrows and col < ncols:
        pivot = next((i for i in range(rk, nrows) if matrix[i][col] != 0), None)
        if pivot is None:
            col += 1
            continue
        matrix[rk], matrix[pivot] = matrix[pivot], matrix[rk]
        pivot_value = matrix[rk][col]
        for j in range(col, ncols):
            matrix[rk][j] /= pivot_value
        for i in range(nrows):
            if i != rk and matrix[i][col] != 0:
                factor = matrix[i][col]
                for j in range(col, ncols):
                    matrix[i][j] -= factor * matrix[rk][j]
        rk += 1
        col += 1
    return rk


def hankel(seq, size):
    return [[seq[i + j] for j in range(size)] for i in range(size)]


def check_named():
    zero = assert_reduction_preserves((0,), (1,))
    assert zero == (None, None, None)

    linear = assert_reduction_preserves((1, 1), (1,))
    assert linear == (1, 0, 0)
    assert folded_degree(0, 0) == 1

    even_poly = assert_reduction_preserves((1, 0, 1), (1,))
    assert even_poly == (2, 1, None)

    geometric = assert_reduction_preserves((1,), (1, -1))
    assert geometric == (-1, -1, -1)
    assert folded_degree(-1, -1) == -1

    pole = assert_reduction_preserves((1, 1), (0, 0, 1))
    assert pole == (-1, -1, -1)

    mobius = assert_reduction_preserves((1, 1), (1, -1))
    assert mobius == (0, 0, -1)
    # a common factor: (1 + x)/(1 + x) reduces to 1, and the odd sector vanishes
    assert assert_reduction_preserves((1, 1), (1, 1)) == (0, 0, None)

    top = [[1, 1], [1, 0]]
    assert top[0][0] * top[1][1] - top[0][1] * top[1][0] == -1
    coeffs = (1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    assert rank(hankel(coeffs, 6)) == 2

    ones = (1,) * 11
    assert rank(hankel(ones, 6)) == 1

    a_poly, b_poly, d_poly = sector_polynomials((1,), (1, -1))
    _, den_g = cancel((1,), (1, -1))
    _, den_e = cancel(a_poly, d_poly)
    _, den_o = cancel(b_poly, d_poly)
    assert (degree(den_g), degree(den_e), degree(den_o)) == (1, 1, 1)
    assert folded_degree(1, 1) == 3


def check_common_factor():
    """Reduced sector denominators need not drop only by gcd(A, B, D)."""
    numer = (1, 2)  # 1 + 2x
    denom = (0, 1, 1)  # x + x^2
    assert degree(gcd_poly(numer, denom)) == 0
    assert degree(denom) == 2
    a_poly, b_poly, d_poly = sector_polynomials(numer, denom)
    assert a_poly == (0, -1)
    assert b_poly == (-1, 2)
    assert d_poly == (0, -1, 1)
    assert degree(d_poly) == 2
    common = gcd_poly(gcd_poly(a_poly, b_poly), d_poly)
    assert common == (Fraction(1),)
    _, den_e = cancel(a_poly, d_poly)
    _, den_o = cancel(b_poly, d_poly)
    assert den_e == (Fraction(-1), Fraction(1))
    assert den_o == (Fraction(0), Fraction(-1), Fraction(1))
    assert degree(den_e) == 1
    assert degree(den_o) == 2
    assert_sector_denominators(numer, denom)


def eval_poly(poly, point):
    total = 0
    power = 1
    for coeff in poly:
        total += coeff * power
        power *= point
    return total


def check_nonlinear_factor():
    """gcd(A, D) can be an irreducible quadratic."""
    numer = (1,)
    denom = (-2, 0, 0, 0, 1)  # x^4 - 2
    assert degree(gcd_poly(numer, denom)) == 0
    assert degree(denom) == 4
    a_poly, b_poly, d_poly = sector_polynomials(numer, denom)
    assert a_poly == (-2, 0, 1)
    assert b_poly == ()
    assert d_poly == (4, 0, -4, 0, 1)
    common = gcd_poly(a_poly, d_poly)
    assert common == (Fraction(-2), Fraction(0), Fraction(1))
    assert degree(common) == 2
    for root in (-2, -1, 1, 2):
        assert eval_poly(common, root) != 0
    assert denominator_degree(a_poly, d_poly) == 2
    assert denominator_degree(b_poly, d_poly) == 0
    assert_sector_denominators(numer, denom)


def cyc(a0=0, a1=0, a2=0, a3=0):
    """Element of Q(zeta_8) on the basis 1, zeta, zeta^2, zeta^3, zeta^4 = -1."""
    return (Fraction(a0), Fraction(a1), Fraction(a2), Fraction(a3))


def cyc_add(left, right):
    return tuple(left[i] + right[i] for i in range(4))


def cyc_sub(left, right):
    return tuple(left[i] - right[i] for i in range(4))


def cyc_neg(value):
    return tuple(-part for part in value)


def cyc_mul(left, right):
    raw = [Fraction(0)] * 7
    for i, ai in enumerate(left):
        for j, bj in enumerate(right):
            raw[i + j] += ai * bj
    out = raw[:4]
    out[0] -= raw[4]
    out[1] -= raw[5]
    out[2] -= raw[6]
    return tuple(out)


def cyc_inv(value):
    columns = [cyc_mul(value, basis) for basis in (
        cyc(1), cyc(0, 1), cyc(0, 0, 1), cyc(0, 0, 0, 1),
    )]
    matrix = [[columns[col][row] for col in range(4)] for row in range(4)]
    target = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    for col in range(4):
        pivot = next(row for row in range(col, 4) if matrix[row][col] != 0)
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        target[col], target[pivot] = target[pivot], target[col]
        scale = matrix[col][col]
        for j in range(col, 4):
            matrix[col][j] /= scale
        target[col] /= scale
        for row in range(4):
            if row != col and matrix[row][col] != 0:
                factor = matrix[row][col]
                for j in range(col, 4):
                    matrix[row][j] -= factor * matrix[col][j]
                target[row] -= factor * target[col]
    return tuple(target)


def cyc_trim(poly):
    poly = list(poly)
    while poly and poly[-1] == cyc():
        poly.pop()
    return tuple(poly)


def cyc_scale(poly, scalar):
    return cyc_trim(cyc_mul(coeff, scalar) for coeff in poly)


def cyc_add_poly(left, right):
    length = max(len(left), len(right))
    zero = cyc()
    return cyc_trim(
        cyc_add(left[i] if i < len(left) else zero, right[i] if i < len(right) else zero)
        for i in range(length)
    )


def cyc_mul_poly(left, right):
    if not left or not right:
        return ()
    out = [cyc() for _ in range(len(left) + len(right) - 1)]
    for i, ai in enumerate(left):
        for j, bj in enumerate(right):
            out[i + j] = cyc_add(out[i + j], cyc_mul(ai, bj))
    return cyc_trim(out)


def cyc_shift(poly):
    if not poly:
        return ()
    return (cyc(),) + tuple(poly)


def cyc_divmod(numer, denom):
    numer = list(cyc_trim(numer))
    denom = list(cyc_trim(denom))
    if not denom:
        raise ZeroDivisionError
    if len(numer) < len(denom):
        return (), tuple(numer)
    quot = [cyc() for _ in range(len(numer) - len(denom) + 1)]
    lead = cyc_inv(denom[-1])
    while numer and len(numer) >= len(denom):
        factor = cyc_mul(numer[-1], lead)
        shift = len(numer) - len(denom)
        quot[shift] = factor
        for i, coeff in enumerate(denom):
            numer[i + shift] = cyc_sub(numer[i + shift], cyc_mul(factor, coeff))
        numer = list(cyc_trim(numer))
    return cyc_trim(quot), tuple(numer)


def cyc_monic(poly):
    poly = cyc_trim(poly)
    if not poly:
        return ()
    return cyc_scale(poly, cyc_inv(poly[-1]))


def cyc_gcd(left, right):
    left, right = cyc_trim(left), cyc_trim(right)
    while right:
        left, right = right, cyc_divmod(left, right)[1]
    return cyc_monic(left)


def zeta_power(exponent):
    value = cyc(1)
    step = cyc(0, 1)
    for _ in range(exponent % 8):
        value = cyc_mul(value, step)
    return value


def locator(exponents):
    poly = (cyc(1),)
    for exponent in exponents:
        root = zeta_power(exponent)
        factor = (cyc_neg(root), cyc(1))
        poly = cyc_mul_poly(poly, factor)
    return poly


def split_cyc(poly):
    even = cyc_trim(poly[i] for i in range(0, len(poly), 2))
    odd = cyc_trim(poly[i] for i in range(1, len(poly), 2))
    return even, odd


def denominator_of(poly):
    even, odd = split_cyc(poly)
    return cyc_add_poly(cyc_mul_poly(even, even), cyc_shift(cyc_scale(cyc_mul_poly(odd, odd), cyc(-1))))


def product_formula(exponents):
    poly = (cyc((-1) ** len(exponents)),)
    for exponent in exponents:
        square = cyc_mul(zeta_power(exponent), zeta_power(exponent))
        poly = cyc_mul_poly(poly, (cyc_neg(square), cyc(1)))
    return poly


def check_locators():
    """Cancelled factors of a mu_8 locator are folded error locations."""
    one = zeta_power(0)
    minus = zeta_power(4)
    imag = zeta_power(2)
    assert one == cyc(1)
    assert minus == cyc(-1)
    assert imag == cyc(0, 0, 1)
    exponents = (0, 4, 2)
    denom = locator(exponents)
    formed = denominator_of(denom)
    assert formed == product_formula(exponents)
    even, odd = split_cyc(denom)
    # numerator 1: A = Q_e, B = -Q_o
    assert cyc_gcd(even, formed) == (cyc(-1), cyc(1))
    assert cyc_gcd(cyc_scale(odd, cyc(-1)), formed) == (cyc(-1), cyc(1))
    nonempty = 0
    for mask in range(1, 256):
        chosen = tuple(i for i in range(8) if mask & (1 << i))
        assert denominator_of(locator(chosen)) == product_formula(chosen)
        nonempty += 1
    assert nonempty == 255


def key_window(lam, syndrome):
    width = len(syndrome) - (len(lam) - 1)
    window = []
    for j in range(width):
        total = 0
        for i, coeff in enumerate(lam):
            total += coeff * syndrome[j + i]
        window.append(total)
    return window


def norm_as_y(coeffs):
    even = list(coeffs[0::2])
    odd = list(coeffs[1::2])

    def mul(left, right):
        if not left or not right:
            return []
        out = [0] * (len(left) + len(right) - 1)
        for i, ai in enumerate(left):
            for j, bj in enumerate(right):
                out[i + j] += ai * bj
        return out

    def sub(left, right):
        length = max(len(left), len(right))
        out = [
            (left[i] if i < len(left) else 0) - (right[i] if i < len(right) else 0)
            for i in range(length)
        ]
        while out and out[-1] == 0:
            out.pop()
        return out

    shifted = [0] + mul(odd, odd) if odd else []
    return sub(mul(even, even), shifted)


def check_key_norm():
    """Norm of one key-equation window against the folded windows."""
    lam = [-1, 1]  # x - 1, locator of {1}
    folded = [-1, 1]  # y - 1
    short = [1, -1]
    window = key_window(lam, short)
    assert window == [-2]
    assert norm_as_y(window) == [4]
    assert key_window(folded, short[0::2]) == []
    assert key_window(folded, short[1::2]) == []
    long = [1, -1, 1, -1]
    assert key_window(lam, long) == [-2, 2, -2]
    assert norm_as_y(key_window(lam, long)) == [4, 4, 4]
    assert key_window(folded, long[0::2]) == [0]
    assert key_window(folded, long[1::2]) == [0]
    # G = -2 + 2x - 2x^2. Every polynomial combination
    # (x - 1) E + (x^2 - 1) R vanishes at x = 1.
    assert eval_poly([-2, 2, -2], 1) == -2
    assert eval_poly([-1, 1], 1) == 0
    assert eval_poly([-1, 0, 1], 1) == 0


def cyclic_star(lam, seq):
    """(Lambda star s)_j = sum_i lambda_i s_{(j+i) mod n}."""
    length = len(seq)
    zero = cyc()
    out = []
    for j in range(length):
        acc = zero
        for i, coeff in enumerate(lam):
            acc = cyc_add(acc, cyc_mul(coeff, seq[(j + i) % length]))
        out.append(acc)
    return out


def seq_zero(seq):
    return all(value == cyc() for value in seq)


def point_mass(exponent, length):
    root = zeta_power(exponent)
    seq = []
    power = cyc(1)
    for _ in range(length):
        seq.append(power)
        power = cyc_mul(power, root)
    return seq


def monic_folded(exponents):
    poly = (cyc(1),)
    for exponent in exponents:
        square = cyc_mul(zeta_power(exponent), zeta_power(exponent))
        poly = cyc_mul_poly(poly, (cyc_neg(square), cyc(1)))
    return poly


def check_zero_descends():
    """A cyclic key-equation zero on one support folds to both parities."""
    lam = locator((0,))
    mass = point_mass(0, 2)
    assert seq_zero(cyclic_star(lam, mass))
    folded = monic_folded((0,))
    assert seq_zero(cyclic_star(folded, mass[0::2]))
    assert seq_zero(cyclic_star(folded, mass[1::2]))
    checked = 0
    for mask in range(1, 256):
        exponents = tuple(i for i in range(8) if mask & (1 << i))
        whole = locator(exponents)
        folded = monic_folded(exponents)
        total = [cyc() for _ in range(8)]
        for exponent in exponents:
            mass = point_mass(exponent, 8)
            for j in range(8):
                total[j] = cyc_add(total[j], mass[j])
            assert seq_zero(cyclic_star(whole, mass))
            assert seq_zero(cyclic_star(folded, mass[0::2]))
            assert seq_zero(cyclic_star(folded, mass[1::2]))
            checked += 1
        assert seq_zero(cyclic_star(whole, total))
        assert seq_zero(cyclic_star(folded, total[0::2]))
        assert seq_zero(cyclic_star(folded, total[1::2]))
    assert checked == 1024


def conv_z(lam, a, b):
    """The unique scalar z with lam star (a + z b) = 0, or None."""
    length = len(a)
    image_a = []
    image_b = []
    for j in range(length):
        acc_a = 0
        acc_b = 0
        for i, coeff in enumerate(lam):
            acc_a += coeff * a[(j + i) % length]
            acc_b += coeff * b[(j + i) % length]
        image_a.append(acc_a)
        image_b.append(acc_b)
    found = None
    for left, right in zip(image_a, image_b):
        if right != 0:
            cand = Fraction(-left, right)
            if found is None:
                found = cand
            elif found != cand:
                return None
        elif left != 0:
            return None
    return found


def check_challenge_agrees():
    """The unique upstairs challenge is the folded challenge on each parity."""
    lam = [-1, 1]
    folded = [-1, 1]
    a = (-4, 1, -9, -14)
    b = (1, 0, 2, 3)
    assert conv_z(lam, a, b) == 5
    assert conv_z(folded, a[0::2], b[0::2]) == 5
    assert conv_z(folded, a[1::2], b[1::2]) == 5
    lam = [-1, 0, 1]
    folded = [1, -2, 1]
    a = (0, -1, 3, -4)
    b = (1, 0, 0, 1)
    assert conv_z(lam, a, b) == 3
    assert conv_z(folded, a[0::2], b[0::2]) == 3
    assert conv_z(folded, a[1::2], b[1::2]) == 3


def check_two_locators():
    """Two unique challenges form the same unordered pair one level down."""
    a = (1, 0, -1, 0)
    b = (0, 1, 2, 1)
    assert conv_z([-1, 1], a, b) == 1
    assert conv_z([1, 0, 1], a, b) == 0
    assert conv_z([-1, 1], a[0::2], b[0::2]) == 1
    assert conv_z([-1, 1], a[1::2], b[1::2]) is None
    assert conv_z([1, 2, 1], a[0::2], b[0::2]) == 0
    assert conv_z([1, 2, 1], a[1::2], b[1::2]) == 0
    a = (1, Fraction(-7, 3), 1, Fraction(-7, 3))
    b = (0, Fraction(2, 3), 0, Fraction(2, 3))
    assert conv_z([-1, 1], a, b) == 5
    assert conv_z([1, 1], a, b) == 2
    assert conv_z([-1, 1], a[0::2], b[0::2]) is None
    assert conv_z([-1, 1], a[1::2], b[1::2]) is None


def sector_pair(lam, seq):
    """Even-index and odd-index parts of the locator pairing."""
    even = 0
    odd = 0
    for i, coeff in enumerate(lam):
        if i % 2 == 0:
            even += coeff * seq[i]
        else:
            odd += coeff * seq[i]
    return even, odd


def column(lam, seq):
    length = len(seq)
    return [
        sum(coeff * seq[(j + i) % length] for i, coeff in enumerate(lam))
        for j in range(length)
    ]


def check_sector_cancel():
    """Sector sums can cancel while both syndromic columns stay nonzero."""
    for lam in ([-1, 1], [1, 1]):
        for left in range(-2, 3):
            for right in range(-2, 3):
                seq = (left, right)
                even, odd = sector_pair(lam, seq)
                vanished = all(entry == 0 for entry in column(lam, seq))
                assert (even + odd == 0) == vanished
    lam = [-1, 1, 0, 0]
    a = (1, 1, 0, 0)
    b = (1, 1, 1, 0)
    assert sector_pair(lam, a) == (-1, 1)
    assert sector_pair(lam, b) == (-1, 1)
    assert column(lam, a) == [0, -1, 0, 1]
    assert column(lam, b) == [0, 0, -1, 1]


def main():
    check_named()
    check_key_norm()
    check_zero_descends()
    check_challenge_agrees()
    check_two_locators()
    check_sector_cancel()
    check_common_factor()
    check_nonlinear_factor()
    check_locators()
    small = census(1, 4)
    wider = census(2, 2)
    reduced = census(1, 3, reduce=True)
    assert small == 3**5 * (3**5 - 1)
    assert wider == 5**3 * (5**3 - 1)
    assert reduced == 3**4 * (3**4 - 1)
    print("PASS")
    print(f"pairs {small} {wider} {reduced}")


if __name__ == "__main__":
    main()
