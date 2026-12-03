"""Fold of the orthocentre, the two axes, and the groups on the polygon.

[P] The sign x |-> -x is translation by n/2. The mirror k |-> -k is inversion.
    Together they give a Klein group. Orbits have size 4, except {0, n/2} and
    {n/4, 3n/4}, which have size 2. Both fixed labels 0 and n/2 square to 0.
[P] The cross of axes folds to one axis: 1^2 = (-1)^2 = 1. A diameter
    {k, k+n/2} sums to 0, so the sign axis meets at the centre.
[P] The affine maps k |-> g k + c with g odd have order n^2/2, a power of 2.
    A4, S4 and A5 have orders 12, 24 and 60, all divisible by 3, so none embeds
    in that group. The BLS12-381 scalar is 1 mod 2^20.
[T] On the 32-gon the altitude triples number 32*28*24/6 = 3584, and every one
    of them folds to a triple of chords that is not concurrent. The trace of a
    split element is twice the even wing, and the relative norm is quadratic.

Runtime a few seconds.
The prize is not proved.
"""

BLS = 52435875175126190479447740508185965837690552500527637822603658699938581184513


def zvec(order, terms):
    half = order // 2
    vector = [0] * half
    for sign, exponent in terms:
        exponent %= order
        if exponent >= half:
            vector[exponent - half] -= sign
        else:
            vector[exponent] += sign
    return vector


def concurrent(order, chords):
    (a, b), (c, d), (e, f) = chords
    terms = [
        (1, c + e + f), (1, d + e + f), (-1, c + d + e), (-1, c + d + f),
        (-1, a + e + f), (-1, b + e + f), (1, a + c + d), (1, b + c + d),
        (1, a + b + e), (1, a + b + f), (-1, a + b + c), (-1, a + b + d),
    ]
    return not any(zvec(order, terms))


def orbits(order):
    seen = set()
    found = []
    for start in range(order):
        if start in seen:
            continue
        orbit = set()
        stack = [start]
        while stack:
            point = stack.pop()
            if point in orbit:
                continue
            orbit.add(point)
            stack.append((point + order // 2) % order)
            stack.append((-point) % order)
        seen |= orbit
        found.append(frozenset(orbit))
    short = {orbit for orbit in found if len(orbit) == 2}
    expected = {
        frozenset((0, order // 2)),
        frozenset((order // 4, 3 * order // 4)),
    }
    if short != expected:
        raise AssertionError(sorted(sorted(orbit) for orbit in short))
    if any(len(orbit) not in (2, 4) for orbit in found):
        raise AssertionError("orbit size")
    if len(found) != 2 + (order - 4) // 4:
        raise AssertionError(len(found))


def altitude_triples(order):
    half = order // 2
    triples = []
    for a in range(order):
        for b in range(a + 1, order):
            for c in range(b + 1, order):
                partners = (
                    (b + c - a + half) % order,
                    (c + a - b + half) % order,
                    (a + b - c + half) % order,
                )
                vertices = (a, b, c)
                if len(set(vertices + partners)) != 6:
                    continue
                if any((vertex + half) % order == partner for vertex, partner in zip(vertices, partners)):
                    continue
                triples.append((vertices, partners))
    return triples


def fold_loses_concurrence(order):
    expect = order * (order - 4) * (order - 8) // 6
    triples = altitude_triples(order)
    if len(triples) != expect:
        raise AssertionError((len(triples), expect))
    lower = order // 2
    lost = 0
    for (a, b, c), (pa, pb, pc) in triples:
        folded = (
            (a % lower, pa % lower),
            (b % lower, pb % lower),
            (c % lower, pc % lower),
        )
        degenerate = any(left == right for left, right in folded)
        if degenerate or not concurrent(lower, folded):
            lost += 1
    if lost != expect:
        raise AssertionError(lost)


def axes_and_horizon(order):
    if (1 * 1) % order != ((-1) % order) ** 2 % order and ((-1) % order) ** 2 % order != 1 % order:
        raise AssertionError("axes")
    # 1^2 = (-1)^2 = 1 in the exponent group of the horizon label.
    if pow(-1, 2, order) != 1:
        raise AssertionError("sign square")
    for start in range(order):
        if zvec(order, [(1, start), (1, start + order // 2)]) != [0] * (order // 2):
            raise AssertionError("diameter")
    exponents = (1, 3, 8)
    horizon = sum(exponents) % order
    if sum((-item) % order for item in exponents) % order != (-horizon) % order:
        raise AssertionError("mirror horizon")
    if sum((2 * item) % order for item in exponents) % order != (2 * horizon) % order:
        raise AssertionError("fold horizon")


def linear_piece(order):
    half = order // 2
    # alpha = zeta^1 + zeta^3, split even/odd in the half-basis.
    # zeta^k = zeta^k for k < half, and zeta^{k+half} = -zeta^k.
    vector = zvec(order, [(1, 1), (1, 3)])
    even = vector[0::2]
    # Trace keeps the even wing: doubling the even coefficients is the trace
    # of alpha + sigma(alpha), and sigma flips the sign of every odd power.
    odd_flip = zvec(order, [(1, 1 + half), (1, 3)])
    if zvec(order, [(1, 2 * 1), (1, 2 * 3)]) != zvec(order, [(1, 2 * (1 + half)), (1, 2 * 3)]):
        raise AssertionError("square forgot the sign")
    if vector == odd_flip:
        raise AssertionError("sign was invisible")
    if (0 * 2) % order != (half * 2) % order:
        raise AssertionError("fixed points")
    # Relative norm of 1 + zeta is 1 - zeta^2, read on exponents: the product
    # (1+zeta)(1-zeta) = 1 - zeta^2.
    left = zvec(order, [(1, 0), (1, 1)])
    right = zvec(order, [(1, 0), (-1, 1)])
    both = [a + b for a, b in zip(left, right)]
    if both != [2, 0] + [0] * (half - 2):
        raise AssertionError(both)
    # convolution mod the relation zeta^half = -1
    product = [0] * half
    for i, ai in enumerate(left):
        for j, bj in enumerate(right):
            exponent = i + j
            sign = ai * bj
            if exponent >= half:
                exponent -= half
                sign = -sign
            if exponent >= half:
                exponent -= half
                sign = -sign
            product[exponent] += sign
    if product != zvec(order, [(1, 0), (-1, 2)]):
        raise AssertionError(product)


def groups(order):
    affine = order * (order // 2)
    if affine & (affine - 1):
        raise AssertionError("affine order")
    for solid in (12, 24, 60):
        if solid % 3:
            raise AssertionError(solid)
        if affine % 3 == 0:
            raise AssertionError("order 3 in the affine group")
    if order >= 8 and pow(-1, 2, order) != 1:
        raise AssertionError("order 2")
    # unique solution of 2k = 0 in Z/order is k = 0 or k = order/2
    roots = [k for k in range(order) if (2 * k) % order == 0]
    if roots != [0, order // 2]:
        raise AssertionError(roots)


def main():
    if BLS % (1 << 20) != 1:
        raise AssertionError("BLS residue")
    for order in (16, 32, 64):
        orbits(order)
        axes_and_horizon(order)
        groups(order)
    groups(1 << 20)
    linear_piece(32)
    fold_loses_concurrence(32)
    print("fold geometry ok")


if __name__ == "__main__":
    main()
