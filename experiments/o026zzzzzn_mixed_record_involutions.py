"""Verify mixed involutions, the ordinary tail bound, and exceptional deletions.

Exhaust simultaneous even-to-odd pairs at the eight-root horizon and at
the BLS12-381 scalar prime. Reproduce the modular counterexample over F17
on sixteen roots. Check the exact one-deletion tail sum and the
coefficient tests for constant and inversion deletions at the horizon.
Runtime a few seconds, standard library only.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from o026zzzzzj_cubic_record_capacity import core_histogram
from o026zzzzzl_reflection_tail_capacity import locator

PRIZE_PRIME = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def root_of_order(half_order, prime):
    assert (prime - 1) % (2 * half_order) == 0
    for candidate in range(2, prime):
        root = pow(candidate, (prime - 1) // (2 * half_order), prime)
        if pow(root, half_order, prime) == prime - 1:
            return root
    raise AssertionError("No primitive root of the requested dyadic order")


def inverses(values, prime):
    prefixes = [1]
    for value in values:
        prefixes.append(prefixes[-1] * value % prime)
    inverse = pow(prefixes.pop(), -1, prime)
    for i in range(len(values) - 1, -1, -1):
        result = prefixes[i] * inverse % prime
        inverse = inverse * values[i] % prime
        prefixes[i] = result
    return prefixes


def mixed_directions(half_order, prime):
    root = root_of_order(half_order, prime)
    even = [pow(root, 2 * i, prime) for i in range(half_order)]
    odd = [root * x % prime for x in even]
    histogram = Counter()
    # Rotate the first even endpoint to 1. Inversion exchanges y0 and y0^-1.
    for y0 in odd[:half_order // 2]:
        numerators = []
        denominators = []
        vertical = 0
        for x, y in product(even[1:], odd):
            if y == y0:
                continue
            numerator = (x * y - y0) % prime
            if numerator == 0:
                continue  # Product fixed, so the map is a reflection.
            denominator = (x + y - 1 - y0) % prime
            if denominator == 0:
                vertical += 1
            else:
                numerators.append(numerator)
                denominators.append(denominator)
        slopes = Counter(
            a * b % prime for a, b in zip(numerators, inverses(denominators, prime))
        )
        if vertical:
            slopes["vertical"] = vertical
        histogram.update(slopes.values())
    return histogram


def test_mixed_directions():
    assert mixed_directions(4, 17) == {1: 12}
    assert mixed_directions(8, 17) == {1: 8, 2: 6, 3: 36, 4: 10}
    prize = mixed_directions(128, PRIZE_PRIME)
    assert prize == {1: 64 * 127 * 126}
    print("Prize prime: 1,024,128 mixed non-reflection directions, all with one other pair")


def test_ordinary_weight():
    retained = 59
    core_count = comb(127, 58)
    histogram = {
        empty: Fraction(retained * count, 128)
        for empty, count in core_histogram(128, 61).items()
    }
    assert sum(histogram.values()) == core_count
    assert all(count.denominator == 1 for count in histogram.values())

    charges = {34: Fraction(34 * 33)}
    for empty in range(33, 3, -1):
        single_deletions = max(0, 67 - 2 * empty)
        unchanged = retained - single_deletions
        target = retained * empty * (empty - 1)
        remainder = target - single_deletions * charges[empty + 1]
        charges[empty] = max(0, remainder / unchanged) if unchanged else Fraction(0)
        assert unchanged * charges[empty] + single_deletions * charges[empty + 1] >= target
    charges[3] = Fraction(0)
    assert all(charges[z - 1] <= charges[z] for z in range(4, 35))

    numerator = 0
    for empty in range(4, 35):
        tail = sum(count for missing, count in histogram.items() if missing >= empty)
        numerator += 2 * (charges[empty] - charges[empty - 1]) * min(core_count, 64 * tail)
    bound = numerator / (retained * comb(127, 62))
    assert Fraction(11135424, 10**6) < bound < Fraction(11135425, 10**6)
    print(f"All-ordinary supports: {float(bound):.9f} C1")


def test_deletion_types():
    prime, record = 17, 3
    labels = (2, 4, 8)
    roots = (*labels, record)
    weights = {}
    for x in roots:
        basis = locator([y for y in roots if y != x], prime)
        denominator = sum(a * x**i for i, a in enumerate(basis)) % prime
        weights[x] = basis[0] * pow(denominator, -1, prime) % prime
    weights[2] = 0
    weights[8] = 2 * weights[8] % prime

    def read(poly):
        return sum(
            weights[x] * sum(a * x**i for i, a in enumerate(poly))
            for x in roots
        ) % prime

    for x, expected in zip(labels, ("constant", "inversion", "ordinary")):
        base = locator([y for y in labels if y != x], prime)
        a, b, c = (read([0] * j + base) for j in range(3))
        denominator = (b - x * a) % prime
        assert denominator
        assert (c - x * b) * pow(denominator, -1, prime) % prime == record
        kind = "constant" if (a * c - b * b) % prime == 0 else "inversion" if b == 0 else "ordinary"
        assert kind == expected

    count = 256 * comb(64, 2) * 3**64
    assert count == 128 * 4032 * 3**64
    assert Fraction(count, comb(127, 62)) < Fraction(152675, 10**6)
    print("Horizon: constant, inversion, and ordinary deletions verified")


if __name__ == "__main__":
    test_deletion_types()
    test_ordinary_weight()
    test_mixed_directions()
