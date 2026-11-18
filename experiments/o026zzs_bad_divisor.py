"""The bad divisor of the smallest pencil (scroll note, section 57).

Characteristic 0, exact Gaussian rationals. Domain mu_4 = {1, -1, i, -i},
in that order. Code: polynomials of degree less than 2 (N=4, k=2, w=2, t=1).
A challenge z is bad when u + z v agrees with such a polynomial off one point.

Pencil: u = (0, 0, 0, 1), v = (0, 0, 1, 1).

Claims asserted:
  [X] the bad challenges are 0, -1, (-1+i)/2, (-1-i)/2, simple roots of
      Z(Z+1)(2Z^2+2Z+1) = 2Z^4 + 4Z^3 + 3Z^2 + Z.
      Degree 4 is larger than t+1 = 2.
      The support is not stable under z |-> -z, so the divisor is not the
      pullback of a divisor under z |-> z^2, nor under z |-> z^4.
  No error point works for every challenge.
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
    if den == 0:
        raise ZeroDivisionError
    return ((p[0] * q[0] + p[1] * q[1]) / den, (p[1] * q[0] - p[0] * q[1]) / den)


ZERO = G(0)
ONE = G(1)
XS = [G(1), G(-1), G(0, 1), G(0, -1)]
U = [G(0), G(0), G(0), G(1)]
V = [G(0), G(0), G(1), G(1)]


def det3(rows):
    (a0, a1, a2), (b0, b1, b2), (c0, c1, c2) = rows
    t0 = sub(mul(b1, c2), mul(b2, c1))
    t1 = sub(mul(b0, c2), mul(b2, c0))
    t2 = sub(mul(b0, c1), mul(b1, c0))
    return add(mul(a0, t0), add(mul(a1, (-t1[0], -t1[1])), mul(a2, t2)))


def challenge(omit):
    """The unique z for which the three kept points lie on a line a + b x, or None."""
    idx = [i for i in range(4) if i != omit]
    d0 = det3([(ONE, XS[i], U[i]) for i in idx])
    d1 = det3([(ONE, XS[i], V[i]) for i in idx])
    if d0 == ZERO and d1 == ZERO:
        return "all"
    if d1 == ZERO:
        return None
    return div((-d0[0], -d0[1]), d1)


def agrees(z, omit):
    idx = [i for i in range(4) if i != omit]

    def y(i):
        return add(U[i], mul(z, V[i]))

    b = div(sub(y(idx[1]), y(idx[0])), sub(XS[idx[1]], XS[idx[0]]))
    a = sub(y(idx[0]), mul(b, XS[idx[0]]))
    return add(a, mul(b, XS[idx[2]])) == y(idx[2])


def poly(z):
    """2Z^4 + 4Z^3 + 3Z^2 + Z."""
    z2 = mul(z, z)
    z3 = mul(z2, z)
    z4 = mul(z2, z2)
    return add(add(add(mul(G(2), z4), mul(G(4), z3)), mul(G(3), z2)), z)


def main():
    roots = [challenge(i) for i in range(4)]
    assert "all" not in roots
    expected = [
        G(Fraction(-1, 2), Fraction(1, 2)),  # omit 1
        G(Fraction(-1, 2), Fraction(-1, 2)),  # omit -1
        G(-1),  # omit i
        ZERO,  # omit -i
    ]
    assert roots == expected, roots
    for z, omit in zip(roots, range(4)):
        assert agrees(z, omit)
        assert poly(z) == ZERO
    assert not any(agrees(G(1), omit) for omit in range(4))
    # Degree 4, and the monic equation is not a polynomial in Z^2.
    # 2Z^4 + 4Z^3 + 3Z^2 + Z = Z(Z+1)(2Z^2+2Z+1).
    assert poly(G(1)) == G(2 + 4 + 3 + 1)
    negated = [mul(G(-1), z) for z in roots]
    # 0 is fixed; the other three negatives are outside the support.
    assert negated[3] == ZERO and negated[3] in roots
    assert negated[0] not in roots and negated[1] not in roots and negated[2] not in roots
    print("PASS")


if __name__ == "__main__":
    main()
