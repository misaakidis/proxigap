"""Section 355. Check the exact half-size record for signed mirror sums.

Tests the real multiplier and matrix composition over cyclotomic
integer rings of orders 16 through 256. Includes a finite-field check
that the relative norm alone does not distinguish the two fold signs.
Runtime is a few seconds.
"""

from random import Random

import ns1011_squeezed_window as ring


def conjugate(n, coeffs):
    result = ring.zero(n // 2)
    for j, c in enumerate(coeffs):
        if c:
            result = ring.add(result, ring.mono(n, -j, c))
    return result


def embed(coeffs):
    return [entry for c in coeffs for entry in (c, 0)]


def dipole(n, record):
    lifted = embed(record)
    return ring.sub(lifted, ring.mulmono(n, conjugate(n, lifted), -1))


def unit(n, a):
    result = ring.zero(n // 2)
    for j in range(-(a // 2), a // 2 + 1):
        result = ring.add(result, ring.mono(n, j))
    return result


def folded(n, multiplier, record):
    b, c = multiplier[::2], multiplier[1::2]
    return ring.sub(ring.mul(b, record), ring.mul(c, conjugate(n, record)))


def check():
    rng = Random(355)
    for n in (16, 32, 64, 128, 256):
        u, v = unit(n, 3), unit(n, 5)
        uv = ring.mul(u, v)
        assert all(conjugate(n, w) == w for w in (u, v, uv))
        for _ in range(24):
            a = [rng.choice((-1, 0, 1)) for _ in range(n // 4)]
            j = dipole(n, a)
            assert j[::2] == a
            assert sum(c * c for c in j) == 2 * sum(c * c for c in a)
            for multiplier in (u, v, uv):
                image = folded(n // 2, multiplier, a)
                assert ring.mul(multiplier, j) == dipole(n, image)
            assert folded(n // 2, uv, a) == folded(n // 2, u, folded(n // 2, v, a))

    field, n = 97, 32
    zeta = ring.order_n_elt(n, field)
    eta = zeta * zeta % field
    zi, ei = pow(zeta, -1, field), pow(eta, -1, field)
    a = -(eta + zi * ei) * pow(1 + zi, -1, field) % field
    d, d_bar = (a + eta) % field, (a + ei) % field
    assert (d * d - ei * d_bar * d_bar) % field == 0
    assert (d + zi * d_bar) % field == 0
    assert (d - zi * d_bar) % field != 0
    print("120 signed records folded exactly; relative norm loses the sign in F_97")


if __name__ == "__main__":
    check()
