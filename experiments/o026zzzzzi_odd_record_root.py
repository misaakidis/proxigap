"""Check the completion/record root constraint over F17 and the prize count.

At the eight-label horizon use every base for the explicit pencil from
o026zzzzzh, and exhaust the label-record pairs
against both functionals. Check the roots in their required cosets and the fixed
and varying reflection upper bounds at the prize. Runtime under one second.
"""

from fractions import Fraction
from itertools import combinations
from math import comb

from o026zzzzzh_twist_weight_bias import locator_values


def test_horizon():
    prime, generator = 17, 3
    even = tuple(pow(generator, 2 * i, prime) for i in range(8))
    odd = tuple(generator * label % prime for label in even)
    functionals = ({0: 10, 1: 11, 4: 2, 5: 16}, {2: 12, 3: 7, 6: 8, 7: 1})
    hits = 0
    for base in combinations(even, 3):
        values = locator_values(base, even, prime)
        first, second = (
            tuple(sum(c * values[i] * even[i] ** j for i, c in functional.items()) % prime
                  for j in range(3))
            for functional in functionals
        )
        normal = (
            first[1] * second[2] - first[2] * second[1],
            first[2] * second[0] - first[0] * second[2],
            first[0] * second[1] - first[1] * second[0],
        )
        assert any(coefficient % prime for coefficient in normal)
        constant, linear, quadratic = normal
        expected = {
            (label, record)
            for label in even if label not in base
            for record in odd
            if all(
                (row[2] - (label + record) * row[1] + label * record * row[0]) % prime == 0
                for row in (first, second)
            )
        }
        roots = {
            value for value in (*even, *odd)
            if (constant + linear * value + quadratic * value**2) % prime == 0
        }
        predicted = {
            (label, record) for label in roots.intersection(even) if label not in base
            for record in roots.intersection(odd)
        }
        assert expected == predicted
        assert len(expected) <= 1
        hits += len(expected)
    assert hits == 8


def test_prize_arithmetic():
    bound = Fraction(64 * 63 * comb(124, 59), 60 * comb(127, 62))
    assert bound == Fraction(121024, 15875)
    assert bound < Fraction(112, 10)
    print(f"Fixed odd-record weighted bound: {float(bound):.6f} C1")

    bases = comb(128, 59)
    histogram = {
        5 + doubled: comb(64, doubled) * comb(64 - doubled, 59 - 2 * doubled)
        * 2 ** (59 - 2 * doubled)
        for doubled in range(30)
    }
    assert sum(histogram.values()) == bases
    capped_tails = sum(
        2 * (empty - 1) * min(
            bases,
            64 * sum(count for missing, count in histogram.items() if missing >= empty),
        )
        for empty in range(1, 35)
    )
    steered_bound = Fraction(capped_tails, 60 * comb(127, 62))
    assert Fraction(12258, 1000) < steered_bound < Fraction(12259, 1000)
    print(f"Varying odd-record weighted bound: {float(steered_bound):.9f} C1")


if __name__ == "__main__":
    test_horizon()
    test_prize_arithmetic()
