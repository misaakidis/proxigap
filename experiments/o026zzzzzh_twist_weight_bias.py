"""Check the first nonconstant weight in the even-layer reflection model.

At 8 labels and m=4, exhaust the 70 pair parts of a pencil with record
point kappa. Every pierced part has rank two and maximum weight two.
Check that the same product class contains a zero-weight part. At the
prize, check the union-bound inequality, the exact population mean, and
the weighted packing bound.
Runtime under one second with the Python standard library.
"""

from fractions import Fraction
from itertools import combinations
from math import comb


def locator_values(support, labels, prime):
    """Evaluate the monic locator at the labels."""
    values = []
    for label in labels:
        value = 1
        for root in support:
            value = value * (label - root) % prime
        values.append(value)
    return values


def test_horizon():
    prime = 17
    kappa = 3
    assert pow(kappa, 8, prime) == prime - 1
    reflection_product = kappa**2 % prime
    labels = tuple(pow(reflection_product, i, prime) for i in range(8))
    left = (0, 1, 4, 5)
    right = (2, 3, 6, 7)
    mixed = (0, 2, 3, 5)
    parts = tuple(combinations(range(8), 4))
    locators = {
        part: locator_values(tuple(labels[i] for i in part), labels, prime)
        for part in parts
    }
    reflection_pairs = {
        frozenset((i, (1 - i) % 8)) for i in range(8)
    }

    def weight(part):
        empty = sum(pair.isdisjoint(part) for pair in reflection_pairs)
        return empty * (empty - 1)

    def row(coefficients, part, top_correction):
        values = locators[part]
        return tuple(
            (sum(c * values[i] * pow(labels[i], degree, prime)
                 for i, c in coefficients.items()) + (top_correction if degree == 2 else 0))
            % prime
            for degree in range(3)
        )

    first = {0: 10, 1: 11, 4: 2, 5: 16}
    second = {2: 12, 3: 7, 6: 8, 7: 1}
    pierced = {}
    for part in parts:
        a, b, c = row(first, part, top_correction=5)
        d, e, f = row(second, part, top_correction=8)
        if (a * e - b * d) % prime == 0:
            pierced[part] = (
                (b - kappa * a) % prime == (e - kappa * d) % prime == 0,
                (a * f - c * d) % prime != 0,
                weight(part),
            )
    assert pierced == {left: (True, True, 2), right: (True, True, 2)}
    assert sum(left) % 8 == sum(right) % 8 == sum(mixed) % 8 == 2
    assert weight(mixed) == 0
    assert Fraction(sum(map(weight, parts)), len(parts)) == Fraction(6, 35)
    print("8 labels over F17: two rank-two piercings of weight 2, product class includes weight 0")


def test_prize_arithmetic():
    prime = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
    labels, size = 128, 60
    assert (prime - 1) % (2 * labels) == 0
    assert 2 * comb(labels, size) < prime
    mean = Fraction(64 * 63 * comb(124, 60), comb(128, 60))
    assert mean == Fraction(977262, 3175)
    maximum = 34 * 33
    assert Fraction(364, 100) < maximum / mean < Fraction(365, 100)
    print(f"128 labels: maximum {maximum}, population mean {float(mean):.6f}, union bound below r")

    ground_size = labels - 4
    ball_size = 1 + (size + 1) * (ground_size - size - 1)
    assert ball_size == 3844
    near_ca_bound = Fraction(comb(ground_size, size + 1), ball_size)
    weighted_bound = Fraction(64 * 63, size) * (
        comb(ground_size, size - 1) + comb(size + 1, 2) * near_ca_bound
    )
    normalized_bound = weighted_bound / comb(127, 62)
    assert Fraction(11748, 1000) < normalized_bound < Fraction(11749, 1000)
    print(f"Fixed-record weighted packing bound: {float(normalized_bound):.6f} C1")


if __name__ == "__main__":
    test_horizon()
    test_prize_arithmetic()
