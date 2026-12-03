"""Verify §344's complement identity and forced-phase bounds.

Exhaust phase-set pairs at eight phases. On 128 labels, check
diffuse exclusions and a forcing condition that localizes the
phase to an occupied defect. Runtime under a second, stdlib only.
"""

from fractions import Fraction
from itertools import combinations, product

from o026zzzzzxa_michell_reflection_green import convolve


def test_complements():
    size = 8
    masks = [[int(j in subset) for j in range(size)]
             for count in range(1, size + 1) for subset in combinations(range(size), count)]
    for first, second in product(masks, repeat=2):
        excluded_a = [1 - x for x in first]
        excluded_b = [1 - x for x in second]
        shift = size - sum(excluded_a) - sum(excluded_b)
        assert convolve(first, second) == [
            shift + incidence for incidence in convolve(excluded_a, excluded_b)
        ]


def allowed_phases(mask, forced, length, step):
    return [t for t in range(0, length, step)
            if all((j - t) % length not in mask for j in forced)]


def test_forcing():
    length, step = 64, 8
    reference_a = {j for j in range(length) if j % step in (1, 2, 3, 4)}
    reference_b = {j for j in range(length) if j % step in (0, 1, 2, 3)}
    a, b = reference_a | {5, 15}, reference_b | {4, 22}
    allowed_a = allowed_phases(a, {0, 5}, length, step)
    assert sorted(set(range(0, length, step)) - set(allowed_a)) == [0]
    first_count = len(a)
    second_count = len(b)
    assert first_count == second_count == 34

    def score(first, second):
        record = (21 + 2 * sum(first) + 2 * sum(second) + len(second)) % length
        empty = sum((record - x) % length in second for x in first)
        return empty * (empty - 1)

    mean = Fraction(sum(score(a, {(x + v) % length for x in b})
                        for v in range(0, length, step)), length // step)
    assert mean == 564
    for forced_b, missing, expected in (
        ({4}, 0, Fraction(36, 49)),
        ({12}, 8, Fraction(-12, 49)),
    ):
        allowed_b = allowed_phases(b, forced_b, length, step)
        assert sorted(set(range(0, length, step)) - set(allowed_b)) == [missing]
        total = sum(score({(x + u) % length for x in a},
                          {(x + v) % length for x in b})
                    for u, v in product(allowed_a, allowed_b))
        bias = Fraction(total, len(allowed_a) * len(allowed_b)) - mean
        excluded_score = score(a, {(x + missing) % length for x in b})
        assert bias == expected == (excluded_score - mean) / 49

    localized = (reference_a - {1, 25}) | {5}
    assert allowed_phases(localized, {1}, length, step) == [0, 40]
    assert allowed_phases(localized, {1, 5}, length, step) == [40]
    print("Two one-phase exclusions give exact biases +36/49 and -12/49")


if __name__ == "__main__":
    test_complements()
    test_forcing()
