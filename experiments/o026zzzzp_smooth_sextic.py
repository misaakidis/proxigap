"""The smooth domain grades the sixteen transversal sextics, and two of them are Cramer relations.

The fold x |-> x^2 splits a length-6 syndrome into even moments (s0, s2, s4) and odd
moments (s1, s3, s5). Each triple is the image of four fibre coefficients, so each
preimage is an affine line a = p + t v, b = q + u w. The syndrome lies on a transversal
span exactly when a_k^2 = b_k^2 for every fibre. Those four quadratics are linear in the
Veronese coordinates (t^2, u^2, t, u, 1). The 4x5 coefficient matrix has Cramer minors
m0, ..., m4, and the two Veronese relations m0 m4 - m2^2 and m1 m4 + m3^2 are the
weight-6 and weight-0 sextics of experiments/o026zzzzo_spread_sextic.py.

The same rotation that sends x to zeta x grades every form by the weight sum j * e_j
modulo 8. The five sextics occupy weights 5, 6, 7, 0, 1, one each. Inversion x |-> x^{-1}
is the coordinate reversal s_j |-> s_{5-j} and pairs those weights. The three cubics at
codimension 7 occupy weights 3, 5, 7.

[P] Rotation preserves the arrangement, so the ideal is weight-graded. A line off one
    sextic meets the union in at most six points, by section 295.
[T] The Hankel formulae for the two cubics, the two Cramer identities, the five weights,
    the reversal signs, the squared even cubic, the minor check over F_73, and the
    codimension-7 cubics on a grid of side 4 over F_73 and F_257.

Runtime under a second.
The prize is not proved.
"""

import importlib.util
import itertools
from pathlib import Path


def _forms():
    path = Path(__file__).with_name("o026zzzzo_spread_sextic.py")
    spec = importlib.util.spec_from_file_location("spread_sextic", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.FORMS


FORMS = _forms()

# Degree-4 Cramer minors, scaled by 4. Entries are (real, imag, exponent).
M0 = [
    (1, 0, (3, 0, 0, 1, 0, 0)),
    (-2, 0, (2, 1, 1, 0, 0, 0)),
    (0, 1, (2, 1, 0, 0, 1, 0)),
    (-1, 0, (2, 0, 0, 1, 1, 0)),
    (0, -1, (2, 0, 0, 0, 1, 1)),
    (1, 0, (1, 3, 0, 0, 0, 0)),
    (0, -2, (1, 1, 2, 0, 0, 0)),
    (1, 0, (1, 1, 0, 0, 0, 2)),
    (2, 0, (1, 0, 2, 1, 0, 0)),
    (0, 2, (1, 0, 2, 0, 0, 1)),
    (-2, 0, (1, 0, 0, 2, 0, 1)),
    (1, 0, (1, 0, 0, 1, 2, 0)),
    (0, 1, (0, 3, 1, 0, 0, 0)),
    (-1, 0, (0, 3, 0, 0, 1, 0)),
    (0, -1, (0, 2, 1, 0, 0, 1)),
    (0, -2, (0, 2, 0, 1, 1, 0)),
    (0, 2, (0, 1, 1, 2, 0, 0)),
    (2, 0, (0, 1, 1, 0, 2, 0)),
    (0, 1, (0, 1, 1, 0, 0, 2)),
    (0, 1, (0, 1, 0, 0, 3, 0)),
    (-1, 0, (0, 1, 0, 0, 1, 2)),
    (-2, 0, (0, 0, 2, 1, 1, 0)),
    (0, -2, (0, 0, 1, 2, 0, 1)),
    (0, -1, (0, 0, 1, 0, 0, 3)),
    (2, 0, (0, 0, 0, 2, 1, 1)),
    (-1, 0, (0, 0, 0, 1, 3, 0)),
    (0, 2, (0, 0, 0, 1, 1, 2)),
    (0, -1, (0, 0, 0, 0, 3, 1)),
]

M1 = [
    (0, 1, (3, 0, 0, 1, 0, 0)),
    (0, -2, (2, 1, 1, 0, 0, 0)),
    (-1, 0, (2, 1, 0, 0, 1, 0)),
    (0, -1, (2, 0, 0, 1, 1, 0)),
    (1, 0, (2, 0, 0, 0, 1, 1)),
    (0, 1, (1, 3, 0, 0, 0, 0)),
    (2, 0, (1, 1, 2, 0, 0, 0)),
    (0, 1, (1, 1, 0, 0, 0, 2)),
    (0, 2, (1, 0, 2, 1, 0, 0)),
    (-2, 0, (1, 0, 2, 0, 0, 1)),
    (0, -2, (1, 0, 0, 2, 0, 1)),
    (0, 1, (1, 0, 0, 1, 2, 0)),
    (-1, 0, (0, 3, 1, 0, 0, 0)),
    (0, -1, (0, 3, 0, 0, 1, 0)),
    (1, 0, (0, 2, 1, 0, 0, 1)),
    (2, 0, (0, 2, 0, 1, 1, 0)),
    (-2, 0, (0, 1, 1, 2, 0, 0)),
    (0, 2, (0, 1, 1, 0, 2, 0)),
    (-1, 0, (0, 1, 1, 0, 0, 2)),
    (-1, 0, (0, 1, 0, 0, 3, 0)),
    (0, -1, (0, 1, 0, 0, 1, 2)),
    (0, -2, (0, 0, 2, 1, 1, 0)),
    (2, 0, (0, 0, 1, 2, 0, 1)),
    (1, 0, (0, 0, 1, 0, 0, 3)),
    (0, 2, (0, 0, 0, 2, 1, 1)),
    (0, -1, (0, 0, 0, 1, 3, 0)),
    (-2, 0, (0, 0, 0, 1, 1, 2)),
    (1, 0, (0, 0, 0, 0, 3, 1)),
]

# Codimension 7, one cubic in each weight 3, 5, 7. Exponents in seven variables.
CUBICS = {
    3: [
        (1, (2, 0, 0, 1, 0, 0, 0)),
        (-2, (1, 1, 1, 0, 0, 0, 0)),
        (1, (0, 3, 0, 0, 0, 0, 0)),
        (-2, (0, 1, 0, 0, 1, 0, 1)),
        (1, (0, 1, 0, 0, 0, 2, 0)),
        (2, (0, 0, 1, 1, 0, 0, 1)),
        (-2, (0, 0, 0, 2, 0, 1, 0)),
        (1, (0, 0, 0, 1, 2, 0, 0)),
    ],
    5: [
        (1, (2, 0, 0, 0, 0, 1, 0)),
        (-2, (1, 1, 0, 0, 1, 0, 0)),
        (2, (0, 2, 0, 1, 0, 0, 0)),
        (-1, (0, 1, 2, 0, 0, 0, 0)),
        (-1, (0, 1, 0, 0, 0, 0, 2)),
        (2, (0, 0, 1, 0, 0, 1, 1)),
        (-2, (0, 0, 0, 1, 0, 2, 0)),
        (1, (0, 0, 0, 0, 2, 1, 0)),
    ],
    7: [
        (-2, (1, 0, 1, 0, 0, 1, 0)),
        (2, (1, 0, 0, 1, 1, 0, 0)),
        (1, (0, 2, 0, 0, 0, 1, 0)),
        (-2, (0, 1, 0, 2, 0, 0, 0)),
        (1, (0, 0, 2, 1, 0, 0, 0)),
        (1, (0, 0, 0, 1, 0, 0, 2)),
        (-2, (0, 0, 0, 0, 1, 1, 1)),
        (1, (0, 0, 0, 0, 0, 3, 0)),
    ],
}


def delta(i, j):
    """Hankel bracket s_i s_{j+1} - s_{i+1} s_j, as an integer polynomial."""
    left = {tuple(1 if t == i else 0 for t in range(6)): 1}
    # multiply by s_{j+1}
    left = _shift(left, j + 1)
    right = _shift({tuple(1 if t == i + 1 else 0 for t in range(6)): 1}, j)
    return _sub(left, right)


def _shift(poly, index):
    out = {}
    for exp, coef in poly.items():
        e = list(exp)
        e[index] += 1
        out[tuple(e)] = coef
    return out


def _sub(left, right):
    out = dict(left)
    for exp, coef in right.items():
        out[exp] = out.get(exp, 0) - coef
        if out[exp] == 0:
            del out[exp]
    return out


def _add(left, right, scale=1):
    out = dict(left)
    for exp, coef in right.items():
        out[exp] = out.get(exp, 0) + scale * coef
        if out[exp] == 0:
            del out[exp]
    return out


def hankel_cubic(kind):
    """The cleared cubics M2 (kind 2) and M3 (kind 3), as Gaussian polynomials."""
    brackets = {(i, j): delta(i, j) for i in range(5) for j in range(i + 1, 5)}
    h = brackets[(1, 3)]
    if kind == 2:
        real = {}
        real = _add(real, _shift(brackets[(0, 2)], 0))
        real = _add(real, _shift(brackets[(0, 1)], 1), -1)
        real = _add(real, _shift(h, 2), -2)
        real = _add(real, _shift(brackets[(3, 4)], 3), -2)
        real = _add(real, _shift(brackets[(2, 4)], 4))
        real = _add(real, _shift(brackets[(1, 4)], 5))
        # imaginary part 2 (s0 - s4) H
        imag = _add(_shift(h, 0), _shift(h, 4), -1)
        imag = {exp: 2 * coef for exp, coef in imag.items()}
    else:
        real = {}
        real = _add(real, _shift(brackets[(0, 3)], 0), -1)
        real = _add(real, _shift(brackets[(1, 2)], 0), -2)
        real = _add(real, _shift(brackets[(0, 2)], 1))
        real = _add(real, _shift(brackets[(2, 4)], 1), -2)
        real = _add(real, _shift(brackets[(1, 4)], 2), 2)
        real = _add(real, _shift(brackets[(2, 3)], 2), 2)
        real = _add(real, _shift(brackets[(3, 4)], 4))
        real = _add(real, _shift(brackets[(2, 4)], 5), -1)
        imag = _add(_shift(h, 1), _shift(h, 5), -1)
        imag = {exp: -2 * coef for exp, coef in imag.items()}
    out = {}
    for exp, coef in real.items():
        out[exp] = (coef, 0)
    for exp, coef in imag.items():
        re, im = out.get(exp, (0, 0))
        out[exp] = (re, im + coef)
    return out


def from_table(table):
    return {exp: (re, im) for re, im, exp in table}


def mul(left, right):
    out = {}
    for e1, (a, b) in left.items():
        for e2, (c, d) in right.items():
            exp = tuple(x + y for x, y in zip(e1, e2))
            re, im = out.get(exp, (0, 0))
            out[exp] = (re + a * c - b * d, im + a * d + b * c)
    return {exp: coef for exp, coef in out.items() if coef != (0, 0)}


def scale_i(poly, times):
    """Multiply by (4i)^times, times = 1 here: (re, im) -> (-4 im, 4 re)."""
    return {exp: (-4 * im, 4 * re) for exp, (re, im) in poly.items()}


def as_real(poly):
    for _re, im in poly.values():
        if im != 0:
            raise AssertionError("expected a rational value")
    return {exp: re for exp, (re, _im) in poly.items() if re != 0}


def form_dict(form):
    return {exp: coef for coef, exp in form}


def weight(exp):
    return sum(index * power for index, power in enumerate(exp)) % 8


def reverse_exp(exp):
    return tuple(reversed(exp))


def check_grading():
    expected = [5, 6, 7, 0, 1]
    for form, want in zip(FORMS, expected):
        assert {weight(exp) for _coef, exp in form} == {want}
    # Inversion sends weight w to 6 - w mod 8, with these signs.
    pairs = [(3, 1, 1), (1, 3, 1), (4, 0, -1), (0, 4, -1), (2, 2, -1)]
    dicts = [form_dict(form) for form in FORMS]
    for source, target, sign in pairs:
        image = {reverse_exp(exp): coef for exp, coef in dicts[source].items()}
        assert image == {exp: sign * coef for exp, coef in dicts[target].items()}


def check_identities():
    m0 = from_table(M0)
    m1 = from_table(M1)
    m2 = hankel_cubic(2)
    m3 = hankel_cubic(3)
    h = {((0, 1, 0, 0, 1, 0)): (1, 0), ((0, 0, 1, 1, 0, 0)): (-1, 0)}
    # weight 6: M2^2 - 4 i M0 H
    weight6 = as_real(_add_g(mul(m2, m2), mul(scale_i(m0, 1), h), -1))
    # weight 0: M3^2 + 4 i M1 H
    weight0 = as_real(_add_g(mul(m3, m3), mul(scale_i(m1, 1), h), 1))
    assert weight6 == form_dict(FORMS[1])
    assert weight0 == form_dict(FORMS[3])
    # Odd moments set to zero, the weight-0 sextic is the square of one cubic.
    phi = {
        (2, 0, 0, 0, 1, 0): 1,
        (1, 0, 2, 0, 0, 0): -2,
        (0, 0, 0, 0, 3, 0): 1,
    }
    square = {}
    for e1, c1 in phi.items():
        for e2, c2 in phi.items():
            exp = tuple(a + b for a, b in zip(e1, e2))
            square[exp] = square.get(exp, 0) + c1 * c2
    even = {
        exp: coef
        for exp, coef in weight0.items()
        if exp[1] == 0 and exp[3] == 0 and exp[5] == 0
    }
    assert even == square


def _add_g(left, right, scale):
    out = dict(left)
    for exp, (re, im) in right.items():
        a, b = out.get(exp, (0, 0))
        out[exp] = (a + scale * re, b + scale * im)
        if out[exp] == (0, 0):
            del out[exp]
    return out


def check_minors_against_the_matrix():
    """The hardcoded minors and the Hankel cubics are the Cramer minors over F_73."""
    prime = 73
    zeta = 10  # order 8
    imag = pow(zeta, 2, prime)  # i
    assert pow(imag, 2, prime) == prime - 1

    def inv(a):
        return pow(a, prime - 2, prime)

    def red(re, im):
        return (re + imag * im) % prime

    s = [11, 4, 8, 15, 6, 2]
    i = imag
    p0 = ((1 - i) * s[0] + 2 * s[2] + (1 + i) * s[4]) * inv(4) % prime
    p1 = (s[0] - s[4]) * inv(2) % prime
    p2 = ((1 + i) * s[0] - 2 * s[2] + (1 - i) * s[4]) * inv(4) % prime
    fibre_p = [p0, p1, p2, 0]
    fibre_v = [i % prime, prime - 1, (-i) % prime, 1]
    moment = [[0] * 3 for _ in range(3)]
    for row in range(3):
        for col in range(3):
            moment[row][col] = pow(zeta, col, prime) * pow(i, row * col, prime) % prime
    rhs = [s[1], s[3], s[5]]
    fibre_q = _solve(moment, rhs, prime) + [0]
    fibre_w = [pow(zeta, k + 2, prime) for k in range(4)]
    rows = []
    for k in range(4):
        rows.append(
            [
                pow(fibre_v[k], 2, prime),
                (-pow(fibre_w[k], 2, prime)) % prime,
                (2 * fibre_v[k] * fibre_p[k]) % prime,
                (-2 * fibre_w[k] * fibre_q[k]) % prime,
                (pow(fibre_p[k], 2, prime) - pow(fibre_q[k], 2, prime)) % prime,
            ]
        )
    minors = [_det([row[:j] + row[j + 1 :] for row in rows], prime) for j in range(5)]
    tables = [from_table(M0), from_table(M1), hankel_cubic(2), hankel_cubic(3)]
    scales = [4, 4, 2, 2]
    for minor, table, scale in zip(minors, tables, scales):
        value = _eval_gaussian(table, s, prime, imag)
        assert value == minor * scale % prime
    hankel = (s[1] * s[4] - s[2] * s[3]) % prime
    assert minors[4] == 4 * imag * hankel % prime


def _solve(matrix, rhs, prime):
    size = len(rhs)
    aug = [row[:] + [rhs[r]] for r, row in enumerate(matrix)]
    for col in range(size):
        pivot = next(r for r in range(col, size) if aug[r][col] % prime)
        aug[col], aug[pivot] = aug[pivot], aug[col]
        inv = pow(aug[col][col], prime - 2, prime)
        aug[col] = [entry * inv % prime for entry in aug[col]]
        for row in range(size):
            if row == col:
                continue
            factor = aug[row][col]
            aug[row] = [(aug[row][c] - factor * aug[col][c]) % prime for c in range(size + 1)]
    return [aug[r][size] for r in range(size)]


def _det(rows, prime):
    matrix = [row[:] for row in rows]
    size = len(matrix)
    sign = 1
    for col in range(size):
        pivot = next(r for r in range(col, size) if matrix[r][col] % prime)
        if pivot != col:
            matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
            sign = -sign
        inv = pow(matrix[col][col], prime - 2, prime)
        for row in range(col + 1, size):
            factor = matrix[row][col] * inv % prime
            for c in range(col, size):
                matrix[row][c] = (matrix[row][c] - factor * matrix[col][c]) % prime
    out = sign
    for col in range(size):
        out = out * matrix[col][col] % prime
    return out


def _eval_gaussian(table, point, prime, imag):
    total = 0
    for exp, (re, im) in table.items():
        value = 1
        for index, power in enumerate(exp):
            value = value * pow(point[index], power, prime) % prime
        total = (total + (re + imag * im) * value) % prime
    return total


def check_cubics():
    for weight, cubic in CUBICS.items():
        assert {weight_of(exp) for _coef, exp in cubic} == {weight}
    for prime in (73, 257):
        zeta = _zeta(prime)
        for mask in range(16):
            columns = []
            for k in range(4):
                sign = -1 if (mask >> k) & 1 else 1
                columns.append(sign * pow(zeta, k, prime) % prime)
            for coefs in itertools.product(range(4), repeat=4):
                point = [0] * 7
                for k in range(4):
                    for j in range(7):
                        point[j] = (point[j] + coefs[k] * pow(columns[k], j, prime)) % prime
                for cubic in CUBICS.values():
                    value = 0
                    for coef, exp in cubic:
                        term = coef
                        for index, power in enumerate(exp):
                            term = term * pow(point[index], power, prime) % prime
                        value = (value + term) % prime
                    assert value == 0


def weight_of(exp):
    return sum(index * power for index, power in enumerate(exp)) % 8


def _zeta(prime):
    for root in range(2, prime):
        zeta = pow(root, (prime - 1) // 8, prime)
        if pow(zeta, 4, prime) != 1 and pow(zeta, 8, prime) == 1:
            return zeta
    raise AssertionError(prime)


def main():
    check_grading()
    check_identities()
    check_minors_against_the_matrix()
    check_cubics()
    print("the fold writes two of the five sextics as Cramer relations")


if __name__ == "__main__":
    main()
