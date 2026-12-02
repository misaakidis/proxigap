"""Check unique constant/reflection completions and the exact weighted bound.

Enumerate the 35 supports through the pinned label at the F17 horizon,
using the mixed fixture of §320. Check recovery from four core moments.
At 128 labels evaluate the anchored matching tails and bound the weighted
sum with deletion multiplicities. Runtime under a second, stdlib only.
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb

from o026zzzzzj_cubic_record_capacity import core_histogram
from o026zzzzzl_reflection_tail_capacity import locator


def test_horizon():
    prime = 17
    even = {pow(3, 2 * i, prime) for i in range(8)}
    odd = set(range(1, prime)) - even
    weights = {}
    roots = (2, 4, 8, 3)
    for label in roots:
        basis = locator([root for root in roots if root != label], prime)
        value = sum(a * label**j for j, a in enumerate(basis)) % prime
        weights[label] = basis[0] * pow(value, -1, prime) % prime
    weights[2] = 0
    weights[8] = 2 * weights[8] % prime

    def moments(labels, count):
        coefficients = locator(labels, prime)
        values = {
            label: sum(a * label**j for j, a in enumerate(coefficients)) % prime
            for label in roots
        }
        return [
            sum(weights[label] * values[label] * label**j for label in roots) % prime
            for j in range(count)
        ]

    recovered = set()
    for labels in combinations(sorted(even - {1}), 3):
        denominator, numerator = moments(labels, 2)
        if not denominator:
            continue
        record = numerator * pow(denominator, -1, prime) % prime
        if record not in odd:
            continue
        constant, reflection = [], []
        for label in labels:
            a, b, c = moments(set(labels) - {label}, 3)
            if (a * c - b * b) % prime == 0:
                constant.append(label)
            elif b == 0:
                reflection.append(label)
        for x, z in product(constant, reflection):
            core = tuple(set(labels) - {x, z})
            assert core not in recovered
            recovered.add(core)
            a, b, c, d = moments(core, 4)
            assert b
            determinant = (a * c - b * b) % prime
            assert determinant
            inverse = pow(determinant, -1, prime)
            root_sum = (a * d - b * c) * inverse % prime
            root_product = (b * d - c * c) * inverse % prime
            assert (c * pow(b, -1, prime) % prime, root_sum, root_product) == (
                x, (z + record) % prime, z * record % prime,
            )
    assert len(recovered) == 2 and (8,) in recovered
    print(f"F17 horizon: {len(recovered)} distinct cores with both deletion types")


def test_weighted_bound():
    core_count = comb(127, 57)
    histogram = {
        empty: Fraction(58 * count, 128)
        for empty, count in core_histogram(128, 60).items()
    }
    assert all(count.denominator == 1 for count in histogram.values())
    assert sum(histogram.values()) == core_count
    assert max(histogram) == 35
    numerator = 0
    for empty in range(2, max(histogram) + 1):
        tail = sum(count for missing, count in histogram.items() if missing >= empty)
        numerator += 2 * (empty - 1) * min(core_count, 64 * tail)
    bound = numerator / comb(127, 62)
    assert Fraction(293346556, 10**6) < bound < Fraction(293346557, 10**6)
    assert bound / 100 < Fraction(2933466, 10**6)
    print(f"Weighted constant/reflection pairs: {float(bound):.9f} C1")


if __name__ == "__main__":
    test_horizon()
    test_weighted_bound()
