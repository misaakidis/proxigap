"""The coordinate line meets the triple arrangement of mu_8 in five orbits.

A three-element subset of the eighth roots of unity sums to a group element
exactly when it is that element together with an antipodal pair. There are
three such subsets for each group element, and none sums to zero. The other
thirty-two sums are four multiplicative orbits. On the coordinate line the
witness parameters are the reciprocals of these sums, five orbits in all,
each of trace zero. The prime 17 is the only split prime that collides them.

[P] The antipodal classification, the four sum orbits, the five witness orbits.
[T] Distinctness of the thirty-two sums, the norm primes, the reduction at 17
    and at the split primes through 641, and the coordinate-line match.

Runtime under a second.
The prize is not proved.
"""

import itertools
from collections import Counter


def mul(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (
        a * e + 2 * b * f - (c * g + 2 * d * h),
        a * f + b * e - (c * h + d * g),
        a * g + 2 * b * h + c * e + 2 * d * f,
        a * h + b * g + c * f + d * e,
    )


def mul_values(left, right):
    product = mul(left, right)
    if any(entry % 2 for entry in product):
        raise AssertionError(product)
    return tuple(entry // 2 for entry in product)


def conjugate(value, sign_root, sign_i):
    a, b, c, d = value
    return (a, sign_root * b, sign_i * c, sign_root * sign_i * d)


def norm(value):
    acc = (1, 0, 0, 0)
    for sign_root in (1, -1):
        for sign_i in (1, -1):
            acc = mul(acc, conjugate(value, sign_root, sign_i))
    if acc[1:] != (0, 0, 0):
        raise AssertionError(acc)
    return acc[0]


def eighth_roots():
    zeta = (0, 1, 0, 1)
    root = (2, 0, 0, 0)
    group = []
    for _ in range(8):
        group.append(root)
        root = mul_values(root, zeta)
    return group


def add(left, right):
    return tuple(x + y for x, y in zip(left, right))


def sub(left, right):
    return tuple(x - y for x, y in zip(left, right))


def orbit(representative, group):
    return [mul_values(representative, root) for root in group]


def factor(number):
    primes = []
    rest = abs(number)
    prime = 2
    while prime * prime <= rest:
        if rest % prime == 0:
            primes.append(prime)
            while rest % prime == 0:
                rest //= prime
        prime += 1 if prime == 2 else 2
    if rest > 1:
        primes.append(rest)
    return primes


def element_of_order_8(prime):
    for base in range(2, prime):
        if pow(base, 8, prime) == 1 and pow(base, 4, prime) != 1:
            return [pow(base, index, prime) for index in range(8)]
    raise RuntimeError("no eighth roots")


def locator(prime, points):
    coeff = [1]
    for point in points:
        nxt = [0] * (len(coeff) + 1)
        for index, value in enumerate(coeff):
            nxt[index] = (nxt[index] - point * value) % prime
            nxt[index + 1] = (nxt[index + 1] + value) % prime
        coeff = nxt
    return coeff


def coordinate_parameters(prime):
    group = element_of_order_8(prime)
    left = (1, 0, 0, 0)
    right = (0, 1, 0, 0)
    found = []
    for triple in itertools.combinations(group, 3):
        lam = locator(prime, triple)
        image_left = sum(lam[i] * left[i] for i in range(4)) % prime
        image_right = sum(lam[i] * right[i] for i in range(4)) % prime
        if image_right == 0:
            found.append(None)
            continue
        found.append((-image_left * pow(image_right, prime - 2, prime)) % prime)
    return group, found


def main():
    group = eighth_roots()
    assert len(set(group)) == 8
    zero = (0, 0, 0, 0)
    antipodal_pairs = [(group[k], group[(k + 4) % 8]) for k in range(4)]

    sums = {}
    antipodal = []
    exotic = []
    for indices in itertools.combinations(range(8), 3):
        total = zero
        for index in indices:
            total = add(total, group[index])
        sums.setdefault(total, []).append(indices)
        members = [group[index] for index in indices]
        if any(pair[0] in members and pair[1] in members for pair in antipodal_pairs):
            antipodal.append(total)
        else:
            exotic.append(total)

    assert len(antipodal) == 24
    assert len(exotic) == 32
    assert zero not in sums

    for root in group:
        witnesses = []
        for pair in antipodal_pairs:
            if root in pair:
                continue
            witnesses.append(add(root, add(pair[0], pair[1])))
        assert witnesses == [root, root, root]
        assert len(sums[root]) == 3

    # Stored tuples are twice the algebraic number.
    # 1+sqrt(2), sqrt(2)-1, 1+i sqrt(2), 1-i sqrt(2).
    representatives = {
        "plus": (2, 2, 0, 0),
        "minus": (-2, 2, 0, 0),
        "pos": (2, 0, 0, 2),
        "neg": (2, 0, 0, -2),
    }
    orbits = {name: orbit(rep, group) for name, rep in representatives.items()}
    for points in orbits.values():
        assert len(set(points)) == 8
        assert all(point not in group for point in points)
        assert sum(point[0] for point in points) == 0
    assert set().union(*orbits.values()) == set(exotic)

    assert mul_values(representatives["plus"], representatives["minus"]) == (2, 0, 0, 0)
    assert mul_values(representatives["pos"], representatives["neg"]) == (6, 0, 0, 0)

    primes_seen = set()
    for left, right in itertools.combinations(set(sums), 2):
        for prime in factor(norm(sub(left, right))):
            primes_seen.add(prime)
    assert primes_seen <= {2, 3, 5, 7, 17}
    assert 17 in primes_seen

    for prime in (41, 73, 97, 193, 257, 641):
        residue = element_of_order_8(prime)
        counted = Counter(
            sum(triple) % prime for triple in itertools.combinations(residue, 3)
        )
        assert len(counted) == 40
        assert all(counted[root] == 3 for root in residue)
        assert 0 not in counted
        reciprocal_trace = sum(pow(value, prime - 2, prime) for value in counted) % prime
        multiset_trace = sum(
            multiplicity * pow(value, prime - 2, prime)
            for value, multiplicity in counted.items()
        ) % prime
        assert reciprocal_trace == 0
        assert multiset_trace == 0
        field_group, parameters = coordinate_parameters(prime)
        predicted = []
        for triple in itertools.combinations(field_group, 3):
            reciprocal_sum = sum(pow(point, prime - 2, prime) for point in triple) % prime
            predicted.append(pow(reciprocal_sum, prime - 2, prime))
        assert parameters == predicted
        collapsed = [
            pow(sum(triple) % prime, prime - 2, prime)
            for triple in itertools.combinations(field_group, 3)
        ]
        assert Counter(parameters) == Counter(collapsed)

    prime = 17
    residue = element_of_order_8(prime)
    counted = Counter(
        sum(triple) % prime for triple in itertools.combinations(residue, 3)
    )
    odd = [value for value in range(1, prime) if pow(value, 8, prime) == prime - 1]
    assert sorted(counted) == list(range(1, prime))
    assert all(counted[root] == 4 for root in residue)
    assert all(counted[value] == 3 for value in odd)
    assert sum(residue) % prime == 0
    assert sum(odd) % prime == 0
    sqrt2 = next(base for base in range(prime) if (base * base - 2) % prime == 0)
    imag = next(base for base in range(prime) if (base * base + 1) % prime == 0)
    landed = ((1 - imag * sqrt2) * pow(3, prime - 2, prime)) % prime
    assert pow(landed, 8, prime) == 1
    _, parameters = coordinate_parameters(prime)
    assert None not in parameters
    assert Counter(parameters) == Counter(
        pow(value, prime - 2, prime) for value, multiplicity in counted.items() for _ in range(multiplicity)
    )

    print(
        "five orbits on the coordinate line; "
        "32 exotic sums; norm primes "
        + ",".join(str(prime) for prime in sorted(primes_seen))
        + "; only 17 collides a split fibre"
    )


if __name__ == "__main__":
    main()
