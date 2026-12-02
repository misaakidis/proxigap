"""Check the cubic record capacity and the exact weighted upper bounds.

At the first nonzero-weight horizon (8 labels, two-point parts), enumerate
the monic cubics in one base-point-free pencil and one pencil with a common
odd root. Check capacity two per reflection in the first, and its failure
in the second. Compare the mixed fibers of a birational quartic and a
conic double cover over the same field, and check the unique conic
projection of a rational quintic. At 128 labels check the exact capped
tails for these bounds.
Runtime under one second, Python standard library only.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, prod


def cubic(roots, prime):
    a, b, c = roots
    return (-a * b * c % prime, (a * b + a * c + b * c) % prime, -(a + b + c) % prime)


def fibers(first, second, even, odd, prime):
    """Enumerate cubics with two label roots and one odd root."""
    for parameter in range(prime):
        coefficients = [(a + parameter * (b - a)) % prime for a, b in zip(first, second)]
        roots = {
            x for x in (*even, *odd)
            if (x**3 + coefficients[2] * x**2 + coefficients[1] * x + coefficients[0]) % prime == 0
        }
        labels = roots.intersection(even)
        records = roots.intersection(odd)
        if len(labels) == 2 and len(records) == 1:
            yield labels, next(iter(records))


def test_horizon():
    prime, generator = 17, 3
    even = tuple(pow(generator, 2 * i, prime) for i in range(8))
    odd = tuple(generator * label % prime for label in even)
    first_pair = (even[0], even[1])
    second_pair = (even[2], even[7])
    assert prod(first_pair) % prime == prod(second_pair) % prime == generator**2 % prime
    first = cubic((*first_pair, generator), prime)
    second = cubic((*second_pair, -generator), prime)
    free = list(fibers(first, second, even, odd, prime))
    assert len(free) >= 2
    assert len(set().union(*(part | {record} for part, record in free))) == 3 * len(free)
    assert max(Counter(record**2 % prime for _, record in free).values()) == 2

    second = cubic((*second_pair, generator), prime)
    pointed = list(fibers(first, second, even, odd, prime))
    assert len(pointed) == 4
    assert {record for _, record in pointed} == {generator}
    assert len(set().union(*(part for part, _ in pointed))) == 8
    print("8 labels over F17: one reflection attains capacity two, or four with a common root")


def quadratic_rank(coordinates, prime):
    """Rank of the products of pairs of coordinate polynomials."""
    pivots = {}
    product_length = 2 * max(map(len, coordinates)) - 1
    for first, second in combinations_with_replacement(coordinates, 2):
        product = [0] * product_length
        for i, a in enumerate(first):
            for j, b in enumerate(second):
                product[i + j] = (product[i + j] + a * b) % prime
        for i in range(len(product)):
            coefficient = product[i]
            if coefficient == 0:
                continue
            if i not in pivots:
                inverse = pow(coefficient, -1, prime)
                pivots[i] = [a * inverse % prime for a in product]
                break
            product = [(a - coefficient * b) % prime for a, b in zip(product, pivots[i])]
    return len(pivots)


def mixed_pairs(coordinates, prime, generator):
    by_image = defaultdict(list)
    for x in range(1, prime):
        vector = [sum(a * x**i for i, a in enumerate(row)) % prime for row in coordinates]
        inverse = pow(next(a for a in vector if a), -1, prime)
        by_image[tuple(a * inverse % prime for a in vector)].append(x)
    even = {pow(generator, 2 * i, prime) for i in range(8)}
    return {
        (label, record)
        for preimages in by_image.values()
        for label in preimages if label in even
        for record in preimages if record not in even
    }


def test_plane_projections():
    prime, generator = 17, 3
    quartic = ((1, 0, 0, 0, 0), (3, 5, 13, 5, 4), (12, 16, 15, 8, 14))
    assert quadratic_rank(quartic, prime) == 6
    assert mixed_pairs(quartic, prime, generator) == {(2, 6), (9, 3), (16, 5)}

    conic = ((9, 0, 6, 0, 1), (0, 3, 0, 1, 0), (0, 0, 1, 0, 0))
    assert quadratic_rank(conic, prime) == 5
    pairs = mixed_pairs(conic, prime, generator)
    assert len(pairs) == 8
    assert {label * record % prime for label, record in pairs} == {generator}
    print("Plane projections over F17: three mixed pairs on a quartic and eight on a conic cover")


def test_quintic_projections():
    prime = 17
    quintic = [
        tuple(comb(degree, i) * (-1) ** (degree - i) % prime if i <= degree else 0
              for i in range(6))
        for degree in (5, 3, 1, 0)
    ]
    assert quadratic_rank(quintic, prime) == 9
    double_covers = []
    for x in range(1, prime):
        # The last coordinate is 1. Subtract the value at x, then divide by Y-x.
        quartics = []
        for row in quintic[:-1]:
            value = sum(a * x**i for i, a in enumerate(row)) % prime
            divided = [0] * 5
            for i in range(4, -1, -1):
                next_coefficient = divided[i + 1] if i < 4 else 0
                divided[i] = (row[i + 1] + x * next_coefficient) % prime
            assert -x * divided[0] % prime == (row[0] - value) % prime
            quartics.append(divided)
        if quadratic_rank(quartics, prime) < 6:
            double_covers.append(x)
    assert double_covers == [1]
    print("Space quintic over F17: one conic double cover among 16 inner projections")


def core_histogram(label_count, part_size):
    core_size = part_size - 2
    matching_size = label_count // 2
    return {
        matching_size - core_size + doubled: (
            comb(matching_size, doubled)
            * comb(matching_size - doubled, core_size - 2 * doubled)
            * 2 ** (core_size - 2 * doubled)
        )
        for doubled in range(core_size // 2 + 1)
        if core_size - doubled <= matching_size
    }


def weighted_bound(label_count, part_size, pointing_reflections):
    fibers_per_core = (label_count - part_size + 2) // 2
    core_count = comb(label_count, part_size - 2)
    histogram = core_histogram(label_count, part_size)
    assert sum(histogram.values()) == core_count
    tail_multiplier = label_count + max(0, fibers_per_core - 2) * pointing_reflections
    numerator = sum(
        2 * (empty - 1) * min(
            fibers_per_core * core_count,
            tail_multiplier * sum(count for missing, count in histogram.items() if missing >= empty),
        )
        for empty in range(2, max(histogram) + 1)
    )
    return Fraction(numerator, comb(part_size, 2))


def test_prize_arithmetic():
    census_unit = comb(127, 62)
    base = weighted_bound(128, 60, 0) / census_unit
    five = weighted_bound(128, 60, 5) / census_unit
    six = weighted_bound(128, 60, 6) / census_unit
    assert Fraction(10212527, 10**6) < base < Fraction(10212528, 10**6)
    assert Fraction(11114345, 10**6) < five < Fraction(11114346, 10**6)
    assert Fraction(11262433, 10**6) < six < Fraction(11262434, 10**6)
    assert five < Fraction(56, 5) < six
    print(f"Prize bounds in C1 for 0, 5, 6 pointing reflections: {float(base):.9f}, "
          f"{float(five):.9f}, {float(six):.9f}")

    core_count = comb(128, 58)
    histogram = core_histogram(128, 60)
    for double_cover_share, upper in [(Fraction(0), 10806180), (Fraction(1, 72), 10981758)]:
        pointed_count = core_count * (3 + 68 * double_cover_share) / 71
        correction = sum(
            2 * (empty - 1) * 33 * min(
                pointed_count,
                64 * sum(count for missing, count in histogram.items() if missing >= empty),
            )
            for empty in range(2, max(histogram) + 1)
        )
        bound = base + correction / (comb(60, 2) * census_unit)
        assert Fraction(upper - 1, 10**6) < bound < Fraction(upper, 10**6)
        assert bound < Fraction(56, 5)
        print(f"Share of double covers {float(double_cover_share):.2%}: bound {float(bound):.9f} C1")


if __name__ == "__main__":
    test_horizon()
    test_plane_projections()
    test_quintic_projections()
    test_prize_arithmetic()
