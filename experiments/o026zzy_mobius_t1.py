"""t=1 Moebius checks (scroll note, sections 59 and 60).

Exact integers. Runtime under a second.

Section 59. N = 2, points {1, -1}, constants, u(1) = 0, u(-1) = 1, v = 0.
  [X] every challenge is bad. This v is the zero function, so it is not a pencil.

Section 60. N = 2, points {1, -1}, only the zero polynomial (degree < 0),
  u = (1, 1), v = (1, 0). v is not zero.
  [X] no point is a vertex, and the only bad challenge is z = -1.
      This is not RS[k] for a positive k.

Section 61. N = 4, k = 2, u = (0, 0, 0, 1), v = (0, 0, 1, 1) on
  {1, -1, i, -i}. v is not zero, and 1 <= k < N.
  [X] no vertex, four distinct bad challenges, and v is nonzero at only two
      points, so those challenges are not the values of one function on
      {alpha : v(alpha) != 0}.

Section 62. N = 4, k = 2, u = (0, 1, 0, 0), v = (1, 0, 0, 0) on the same
  points. v is not zero.
  [X] no vertex. The bad challenges are exactly {0, i, -i}. A Moebius
      transformation is injective, so its image on four points has four
      values or one.

Section 63. The same two pencils, and one proportional pencil.
  [T] z(alpha) = (alpha*S1(u) - S2(u)) / (S2(v) - alpha*S1(v)) recovers
      (i*alpha - 1)/2 and contains {0, i, -i}.
  [T] For u = (0, (1-i)/2, 0, 1), v = (0, (1+i)/2, 1, 0), k = 1, the only
      bad challenge is 1, and the affine map through 1 and -i contains it.

Section 64. Pullback by x |-> x^2 on mu_4. u = (0, 0, 1, 1), v = (1, 1, 0, 0).
  [T] S_1(u) = S_1(v) = 0, and the ratio equals 1 at every point, which is
      -S_1 of the quotient words.

Section 65. Locator Lambda(X) = X^2 - 3, the pullback of Y - 3, same domain.
  Words u = (0, 0, 1, 1), v = (1, 1, 2, 2).
  [T] The root of <Lambda, S(u)> + z <Lambda, S(v)> = 0 equals the quotient
      root, both -2/5, and the pairings differ by the factor m = 2.

Section 66. N = 4. u(x) = x^2 + x, Lambda = 2 + 3X + 5X^2 + 7X^3.
  [T] The even pairing is 20 and the odd pairing, shifted by one index, is 28.
      Their sum equals <Lambda, S(u)>. The crossed sums are zero.

Section 67. Same locator. A = 20 + 28 = 48 from u(x) = x^2 + x.
  v(x) = x gives B = 28. The key equation is 48 + 28z = 0, one root
  z = -12/7. The second difference in z is zero.

Section 68. The same identity. even + odd equals the upstairs pairing of
  the one locator Lambda = Lambda_e(X^2) + X Lambda_o(X^2), for u and for v.
  Both sums zero is both upstairs pairings zero.

Section 69. The pairing <Lambda, S> is the zero shift of the window.
  [X] That one row is not the column. N = 4, Lambda = x - 1,
      a = (1, 1, 0, 0), b = (1, 1, 1, 0): both zero shifts cancel,
      and the columns are (0, -1, 0, 1) and (0, 0, -1, 1).
"""


def main():
    # Section 59: v = 0, not a pencil.
    value = {1: 0, -1: 1}
    for error, kept, constant in ((-1, 1, 0), (1, -1, 1)):
        assert value[kept] == constant
        assert value[error] != constant

    # Section 60. The only polynomial of degree < 0 is 0. v is not zero.
    u = {1: 1, -1: 1}
    v = {1: 1, -1: 0}
    assert any(val != 0 for val in v.values())
    # Off -1, the value at 1 is 1 + z, so it equals 0 only at z = -1.
    assert u[1] + (-1) * v[1] == 0
    # At that challenge the value at -1 is 1, so the agreement misses -1.
    assert u[-1] + (-1) * v[-1] == 1
    # Off 1, the value at -1 is 1 for every z, never 0.
    assert u[-1] != 0 and v[-1] == 0
    # A vertex at a point would make u + z v zero at the other point for every z.
    assert (u[1], v[1]) != (0, 0)
    assert (u[-1], v[-1]) != (0, 0)

    # Section 61. RS[2] on mu_4. Same pencil as section 58.
    from fractions import Fraction

    def G(a, b=0):
        return (Fraction(a), Fraction(b))

    def add(p, q):
        return (p[0] + q[0], p[1] + q[1])

    def sub(p, q):
        return (p[0] - q[0], p[1] - q[1])

    def mul(p, q):
        return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])

    def div(p, q):
        den = q[0] * q[0] + q[1] * q[1]
        return ((p[0] * q[0] + p[1] * q[1]) / den, (p[1] * q[0] - p[0] * q[1]) / den)

    zero, one, eye = G(0), G(1), G(0, 1)
    xs = [one, G(-1), eye, mul(eye, G(-1))]
    uu = [G(0), G(0), G(0), G(1)]
    vv = [G(0), G(0), G(1), G(1)]
    assert any(val != zero for val in vv)
    support = [x for x, val in zip(xs, vv) if val != zero]
    assert len(support) == 2

    def y_at(z, i):
        return add(uu[i], mul(z, vv[i]))

    def agrees_off(z, omit):
        idx = [i for i in range(4) if i != omit]
        x1, x2, x3 = xs[idx[0]], xs[idx[1]], xs[idx[2]]
        y1, y2, y3 = y_at(z, idx[0]), y_at(z, idx[1]), y_at(z, idx[2])
        slope = div(sub(y2, y1), sub(x2, x1))
        intercept = sub(y1, mul(slope, x1))
        return add(intercept, mul(slope, x3)) == y3

    def mobius(alpha):
        return div(sub(mul(eye, alpha), one), G(2))

    bad = [mobius(alpha) for alpha in xs]
    assert len(set(bad)) == 4
    for omit, z in enumerate(bad):
        assert agrees_off(z, omit)
    # z = 1 fails at every point, so no point is a vertex.
    assert not any(agrees_off(one, omit) for omit in range(4))
    on_support = {mobius(alpha) for alpha in support}
    assert on_support != set(bad)

    # Section 62. Same code, different pencil. One linear condition per omitted point.
    u_p = [zero, one, zero, zero]
    v_p = [one, zero, zero, zero]
    assert any(val != zero for val in v_p)

    def y_p(z, i):
        return add(u_p[i], mul(z, v_p[i]))

    def agrees_p(z, omit):
        idx = [i for i in range(4) if i != omit]
        x1, x2, x3 = xs[idx[0]], xs[idx[1]], xs[idx[2]]
        y1, y2, y3 = y_p(z, idx[0]), y_p(z, idx[1]), y_p(z, idx[2])
        slope = div(sub(y2, y1), sub(x2, x1))
        intercept = sub(y1, mul(slope, x1))
        return add(intercept, mul(slope, x3)) == y3

    found = []
    for omit in range(4):
        idx = [i for i in range(4) if i != omit]
        x1, x2, x3 = xs[idx[0]], xs[idx[1]], xs[idx[2]]
        # (y2 - y1)(x3 - x1) = (y3 - y1)(x2 - x1), and y = u + z v.
        du = [sub(u_p[idx[j]], u_p[idx[0]]) for j in (1, 2)]
        dv = [sub(v_p[idx[j]], v_p[idx[0]]) for j in (1, 2)]
        dx = [sub(x3, x1), sub(x2, x1)]
        A = sub(mul(du[0], dx[0]), mul(du[1], dx[1]))
        B = sub(mul(dv[0], dx[0]), mul(dv[1], dx[1]))
        assert not (A == zero and B == zero)
        if B == zero:
            assert A != zero
            continue
        z = div(sub(zero, A), B)
        assert agrees_p(z, omit)
        found.append(z)
    assert found == [zero, mul(eye, G(-1)), eye]
    assert len(set(found)) == 3

    # Section 63. Power-sum ratio, then the proportional pencil.
    def power(vals, m):
        total = zero
        for x, val in zip(xs, vals):
            p = one
            for _ in range(m):
                p = mul(p, x)
            total = add(total, mul(val, p))
        return total

    def ratio(uu, vv, alpha):
        num = sub(mul(alpha, power(uu, 1)), power(uu, 2))
        den = sub(power(vv, 2), mul(alpha, power(vv, 1)))
        if den == zero:
            return None
        return div(num, den)

    assert [ratio(uu, vv, alpha) for alpha in xs] == bad
    finite62 = [ratio(u_p, v_p, alpha) for alpha in xs if ratio(u_p, v_p, alpha) is not None]
    assert set(finite62) == set(found)

    half_m = div(sub(one, eye), G(2))
    half_p = div(add(one, eye), G(2))
    u_c = [zero, half_m, zero, one]
    v_c = [zero, half_p, one, zero]
    assert any(val != zero for val in v_c)
    images = [ratio(u_c, v_c, alpha) for alpha in xs]
    assert images[0] is None
    assert images[1:] == [mul(eye, G(-1))] * 3

    def three_equal(pairs):
        (a0, a1), (b0, b1), (c0, c1) = pairs
        if a1 != b1:
            z = div(sub(b0, a0), sub(a1, b1))
        elif a0 != b0:
            return None
        elif b1 != c1:
            z = div(sub(c0, b0), sub(b1, c1))
        elif b0 != c0:
            return None
        else:
            return "all"
        target = add(c0, mul(z, c1))
        if add(a0, mul(z, a1)) == target and add(b0, mul(z, b1)) == target:
            return z
        return None

    only = []
    for omit in range(4):
        ans = three_equal([(u_c[i], v_c[i]) for i in range(4) if i != omit])
        assert ans != "all"
        if ans is not None:
            only.append((omit, ans))
    assert only == [(0, one)]
    # Affine map through z* = 1 at alpha0 = 1 and lambda = -i at beta = -1.
    alpha0, beta = xs[0], xs[1]
    lam, zstar = mul(eye, G(-1)), one

    def affine(alpha):
        return add(
            mul(zstar, div(sub(alpha, beta), sub(alpha0, beta))),
            mul(lam, div(sub(alpha, alpha0), sub(beta, alpha0))),
        )

    assert affine(alpha0) == zstar and affine(beta) == lam
    assert zstar in {affine(alpha) for alpha in xs}

    # Section 64. Constant on the cosets of mu_2. Order: 1, -1, i, -i.
    u_q = [zero, zero, one, one]
    v_q = [one, one, zero, zero]
    assert power(u_q, 1) == zero and power(v_q, 1) == zero
    pulled = [ratio(u_q, v_q, alpha) for alpha in xs]
    assert pulled == [one, one, one, one]
    # Quotient words on mu_2 = {1, -1}: u~(1)=0, u~(-1)=1, v~(1)=1, v~(-1)=0.
    # z = -S_1(u~)/S_1(v~) = -(-1)/1 = 1, and z(alpha) = z(-alpha).
    assert div(sub(zero, G(-1)), one) == one
    for alpha in xs:
        assert ratio(u_q, v_q, alpha) == ratio(u_q, v_q, mul(alpha, G(-1)))

    # Section 65. Lambda(X) = X^2 - 3 = Lambda'(X^2), Lambda'(Y) = Y - 3.
    u65 = [zero, zero, one, one]
    v65 = [one, one, G(2), G(2)]
    # <Lambda, S> = -3 S_0 + S_2.
    def pair_up(vals):
        return add(mul(G(-3), power(vals, 0)), power(vals, 2))

    def pair_down(vals):
        # vals on {1, -1}. <Y - 3, S> = -3 S_0 + S_1.
        s0 = add(vals[0], vals[1])
        s1 = add(vals[0], mul(vals[1], G(-1)))
        return add(mul(G(-3), s0), s1)

    up_u, up_v = pair_up(u65), pair_up(v65)
    down_u, down_v = pair_down([zero, one]), pair_down([one, G(2)])
    assert up_u == mul(G(2), down_u) and up_v == mul(G(2), down_v)
    z_up = div(sub(zero, up_u), up_v)
    z_down = div(sub(zero, down_u), down_v)
    assert z_up == z_down == G(Fraction(-2, 5))

    # Section 66. u(x) = x^2 + x. Lambda = 2 + 3X + 5X^2 + 7X^3.
    u66 = [add(mul(x, x), x) for x in xs]
    coeffs = [G(2), G(3), G(5), G(7)]
    upstairs = zero
    for i, c in enumerate(coeffs):
        upstairs = add(upstairs, mul(c, power(u66, i)))
    # u_e(y) = y, u_o = 1 on {1, -1}.
    ye = [one, G(-1)]
    yo = [one, one]

    def quot_sum(vals, m):
        total = zero
        ys = [one, G(-1)]
        for y, val in zip(ys, vals):
            p = one
            for _ in range(m):
                p = mul(p, y)
            total = add(total, mul(val, p))
        return total

    even = mul(G(2), add(mul(G(2), quot_sum(ye, 0)), mul(G(5), quot_sum(ye, 1))))
    odd = mul(
        G(2),
        add(mul(G(3), quot_sum(yo, 1)), mul(G(7), quot_sum(yo, 2))),
    )
    assert even == G(20) and odd == G(28)
    assert add(even, odd) == upstairs
    # Pullback recovery: Lambda_o = 0, u_o = 0 reproduces the factor 2.
    assert pair_up(u65) == mul(G(2), pair_down([zero, one]))

    # Section 67. The sum 20+28 is the constant term of an affine equation.
    A = add(even, odd)
    assert A == G(48)
    # v(x) = x, so v_e = 0 and v_o = 1. The odd pairing is the same 28.
    B = G(28)
    def key(z):
        return add(A, mul(G(z), B))

    assert key(0) == G(48)
    assert key(1) == G(76)
    assert key(2) == G(104)
    # Second difference of an affine function is zero; a quadratic would not vanish.
    assert sub(sub(key(2), key(1)), sub(key(1), key(0))) == zero
    root = div(sub(zero, A), B)
    assert root == G(Fraction(-12, 7))
    assert key(0) != zero and B != zero

    # Section 68. The two sums are the upstairs pairings of this one locator.
    v68 = list(xs)
    upstairs_v = zero
    for i, c in enumerate(coeffs):
        upstairs_v = add(upstairs_v, mul(c, power(v68, i)))
    odd_v = mul(
        G(2),
        add(mul(G(3), quot_sum([one, one], 1)), mul(G(7), quot_sum([one, one], 2))),
    )
    assert add(even, odd) == upstairs
    assert add(zero, odd_v) == upstairs_v == B

    # Section 69. The zero shift is one row. These columns are not that row.
    def column(lam, seq):
        length = len(seq)
        return [
            sum(coeff * seq[(j + i) % length] for i, coeff in enumerate(lam))
            for j in range(length)
        ]

    lam69 = [-1, 1, 0, 0]
    col_a = column(lam69, (1, 1, 0, 0))
    col_b = column(lam69, (1, 1, 1, 0))
    assert col_a == [0, -1, 0, 1]
    assert col_b == [0, 0, -1, 1]
    assert col_a[0] == 0 and col_b[0] == 0
    print("PASS")


if __name__ == "__main__":
    main()
