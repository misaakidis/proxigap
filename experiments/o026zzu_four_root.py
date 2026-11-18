"""Are the four roots of the N=4 pencil sector values? (scroll note, section 58).

Exact Gaussian rationals. Domain mu_4 = {1, -1, i, -i}. Code: degree less than 2.
Pencil u = (0, 0, 0, 1), v = (0, 0, 1, 1), in that order of points.

Claims asserted:
  [T] each of 0, -1, (-1+i)/2, (-1-i)/2 is at distance 1 from a polynomial
      of degree less than 2, and z = 1 is not;
  [T] these four challenges are the values of the one function
      z(alpha) = (i*alpha - 1)/2 on mu_4;
  [T] the degree-2 quotient has no invariant support of size t = 1, and the
      only monochrome syndrome equation is z = -1/2, which is not a bad root.
      The Gal(Q(i)/Q) orbit of (-1+i)/2 is the quadratic pair, and that pair
      is not {sqrt(w), -sqrt(w)} for any w.
Runtime: under a second.
"""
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


ZERO = G(0)
ONE = G(1)
I = G(0, 1)
XS = [ONE, G(-1), I, mul(I, G(-1))]
U = [G(0), G(0), G(0), G(1)]
V = [G(0), G(0), G(1), G(1)]


def y_at(z, i):
    return add(U[i], mul(z, V[i]))


def fit(z, omit):
    """Interpolate a + b x on two kept points and test the third. Return (ok, value at omit minus prediction)."""
    idx = [i for i in range(4) if i != omit]
    x1, x2, x3 = XS[idx[0]], XS[idx[1]], XS[idx[2]]
    y1, y2, y3 = y_at(z, idx[0]), y_at(z, idx[1]), y_at(z, idx[2])
    b = div(sub(y2, y1), sub(x2, x1))
    a = sub(y1, mul(b, x1))
    return add(a, mul(b, x3)) == y3, sub(y_at(z, omit), add(a, mul(b, XS[omit])))


def ratio(alpha):
    """(i*alpha - 1)/2."""
    return div(sub(mul(I, alpha), ONE), G(2))


def power_sum(values, exp):
    total = ZERO
    for x, val in zip(XS, values):
        p = ONE
        for _ in range(exp):
            p = mul(p, x)
        total = add(total, mul(val, p))
    return total


def main():
    bad = [ratio(alpha) for alpha in XS]
    assert bad == [
        G(Fraction(-1, 2), Fraction(1, 2)),
        G(Fraction(-1, 2), Fraction(-1, 2)),
        G(-1),
        ZERO,
    ]
    for omit, z in enumerate(bad):
        ok, residual = fit(z, omit)
        assert ok and residual != ZERO
    assert not any(fit(G(1), omit)[0] for omit in range(4))

    # Conjugation fixes 0 and -1 and swaps the quadratic pair.
    conj = lambda p: (p[0], -p[1])
    assert conj(bad[0]) == bad[1]
    assert conj(bad[2]) == bad[2] and conj(bad[3]) == bad[3]

    # Not a fibre of z |-> z^2.
    assert mul(G(-1), bad[0]) not in bad

    # Degree-2 quotient: mu_2 = {1, -1} acting by multiplication. No singleton is invariant.
    mu2 = [ONE, G(-1)]
    invariant = []
    for alpha in XS:
        orbit = {mul(g, alpha) for g in mu2}
        if orbit == {alpha}:
            invariant.append(alpha)
    assert invariant == []

    # Syndromes j = 1, 2. Classes mod 2 are distinct, and only j = 2 gives a root.
    a1, a2 = power_sum(U, 1), power_sum(U, 2)
    b1, b2 = power_sum(V, 1), power_sum(V, 2)
    assert a1 == mul(I, G(-1)) and b1 == ZERO
    assert a2 == G(-1) and b2 == G(-2)
    # a2 + z b2 = 0
    assert b2 != ZERO
    z_class = div((-a2[0], -a2[1]), b2)
    assert z_class == G(Fraction(-1, 2))
    assert z_class not in bad
    # a1 + z b1 = -i, never zero.
    assert b1 == ZERO and a1 != ZERO

    # The quadratic pair is not {sqrt(w), -sqrt(w)}.
    pair = bad[:2]
    assert mul(G(-1), pair[0]) != pair[1]
    print("PASS")


if __name__ == "__main__":
    main()
