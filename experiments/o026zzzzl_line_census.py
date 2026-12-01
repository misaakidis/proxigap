"""Every line of RS on mu_8, codimension 4, and the degree-2 cut at weight 1.

Claims.
  [P] A line meets the moment curve in at most two parameters. The first Hankel
      minor is a polynomial of degree at most 2. If it vanishes identically, the
      next minor does. Both cannot: the sum of two distinct geometric sequences
      is not geometric, since its Hankel minor is -(a-b)^2.
  [P] At weight 2, three distinct geometric sequences of length at least 3 are
      independent, so each pair of domain points spans its own correlated line
      and there are C(8, 2) = 28 of them.
  [T] Over F_17, every one of the 89030 lines satisfies: weight 1 has at most 2
      bad parameters and no correlated line; weight 2 has exactly 28 correlated
      lines and every other line has at most 7 bad parameters; weight 3, the
      first weight that can meet more than one antipodal pair once, has a
      non-correlated line bad at all 18 parameters.
  [T] Over F_41 the line (34, 38, 6, 7), (34, 29, 6, 28) is non-correlated and
      bad at all 42 parameters, 22 of them witnessed only by a spread support.

Runtime about two minutes.
"""

import itertools

P17 = 17
P41 = 41


def primitive_root(prime):
    order = prime - 1
    factors = []
    rest = order
    divisor = 2
    while divisor * divisor <= rest:
        if rest % divisor == 0:
            factors.append(divisor)
            while rest % divisor == 0:
                rest //= divisor
        divisor += 1
    if rest > 1:
        factors.append(rest)
    return next(
        root
        for root in range(2, prime)
        if all(pow(root, order // factor, prime) != 1 for factor in factors)
    )


def domain(prime, length):
    root = pow(primitive_root(prime), (prime - 1) // length, prime)
    return [pow(root, index, prime) for index in range(length)]


def locator(prime, points):
    coeff = [1]
    for point in points:
        nxt = [0] * (len(coeff) + 1)
        for index, value in enumerate(coeff):
            nxt[index] = (nxt[index] - point * value) % prime
            nxt[index + 1] = (nxt[index + 1] + value) % prime
        coeff = nxt
    return tuple(coeff)


def singles(support, half):
    owned = set(support)
    return sum((index in owned) ^ ((index + half) in owned) for index in range(half))


def planes(prime, dim):
    for pivots in itertools.combinations(range(dim), 2):
        slots = [
            (row, col)
            for row, pivot in enumerate(pivots)
            for col in range(pivot + 1, dim)
            if col not in pivots
        ]
        for values in itertools.product(range(prime), repeat=len(slots)):
            basis = [[0] * dim, [0] * dim]
            for row, pivot in enumerate(pivots):
                basis[row][pivot] = 1
            for (row, col), value in zip(slots, values):
                basis[row][col] = value
            yield basis[0], basis[1]


def supports(prime, points, weight):
    half = len(points) // 2
    built = []
    for support in itertools.combinations(range(len(points)), weight):
        built.append(
            (
                locator(prime, [points[index] for index in support]),
                singles(support, half),
            )
        )
    return built


def window(lam, syndrome, excess, prime):
    degree = len(lam) - 1
    return [
        sum(lam[index] * syndrome[row + index] for index in range(degree + 1)) % prime
        for row in range(excess)
    ]


def census(prime, excess):
    length, dim = 8, 4
    weight = dim - excess
    points = domain(prime, length)
    book = supports(prime, points, weight)
    correlated = 0
    worst = 0
    worst_spread = 0
    for left, right in planes(prime, dim):
        if any(
            window(lam, left, excess, prime) == [0] * excess
            and window(lam, right, excess, prime) == [0] * excess
            for lam, _ in book
        ):
            correlated += 1
            continue
        bad = 0
        spread = 0
        for parameter in list(range(prime)) + ["inf"]:
            syndrome = (
                right
                if parameter == "inf"
                else [(left[i] + parameter * right[i]) % prime for i in range(dim)]
            )
            kinds = [
                count
                for lam, count in book
                if window(lam, syndrome, excess, prime) == [0] * excess
            ]
            if not kinds:
                continue
            bad += 1
            if min(kinds) > excess:
                spread += 1
        worst = max(worst, bad)
        worst_spread = max(worst_spread, spread)
    return correlated, worst, worst_spread


def moment_curve_cut():
    """The sum of two distinct geometrics is not geometric."""
    for left in range(1, 12):
        for right in range(left + 1, 13):
            minor = (left + right) ** 2 - 2 * (left * left + right * right)
            assert minor == -(left - right) ** 2
            assert minor != 0


def vandermonde_triples(prime):
    points = domain(prime, 8)
    for triple in itertools.combinations(points, 3):
        minor = 1
        for i in range(3):
            for j in range(i + 1, 3):
                minor = minor * (triple[j] - triple[i]) % prime
        assert minor != 0


def full_line_over_41():
    prime = P41
    left = [34, 38, 6, 7]
    right = [34, 29, 6, 28]
    assert any((left[i] * right[j] - left[j] * right[i]) % prime for i in range(4) for j in range(i + 1, 4))
    points = domain(prime, 8)
    book = []
    for support in itertools.combinations(range(8), 3):
        book.append(
            (
                locator(prime, [points[index] for index in support]),
                singles(support, 4),
            )
        )
    witnesses = {parameter: [] for parameter in list(range(prime)) + ["inf"]}
    for lam, count in book:
        image_left = window(lam, left, 1, prime)[0]
        image_right = window(lam, right, 1, prime)[0]
        assert not (image_left == 0 and image_right == 0)
        if image_right == 0:
            continue
        parameter = (-image_left * pow(image_right, prime - 2, prime)) % prime
        witnesses[parameter].append(count)
    # The parameter at infinity is the second basis vector.
    for lam, count in book:
        if window(lam, right, 1, prime)[0] == 0:
            witnesses["inf"].append(count)
    assert all(witnesses.values())
    spread_only = sum(1 for kinds in witnesses.values() if min(kinds) > 1)
    assert spread_only == 22
    assert len(witnesses) == 42


def main():
    moment_curve_cut()
    vandermonde_triples(P17)
    vandermonde_triples(P41)
    weight1 = census(P17, 3)
    weight2 = census(P17, 2)
    weight3 = census(P17, 1)
    assert weight1 == (0, 2, 0)
    assert weight2 == (28, 7, 0)
    assert weight3 == (16012, 18, 13)
    full_line_over_41()
    print(
        f"mu_8 over F_17: weight 1 {weight1}, weight 2 {weight2}, weight 3 {weight3}; "
        "F_41 line covers all 42 parameters, 22 of them only by spread supports"
    )


if __name__ == "__main__":
    main()
