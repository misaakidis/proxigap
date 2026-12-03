"""Verify §325's joint ordinary charge with zero or one lost deletion.

Check the pinned-core histogram and all feasible local charge inequalities.
Evaluate the capped charge bounds at 128 labels using exact rationals.
Runtime under a second, standard library only.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def pinned_histogram(pair_count, core_size):
    histogram = Counter()
    for pinned_mate in (0, 1):
        remaining = core_size - 1 - pinned_mate
        for empty in range(pair_count):
            occupied = pair_count - 1 - empty
            doubled = remaining - occupied
            single = occupied - doubled
            if doubled >= 0 and single >= 0:
                histogram[empty, pinned_mate] = (
                    comb(pair_count - 1, empty) * comb(occupied, doubled) * 2**single
                )
    return histogram


def test_horizon():
    for core_size in range(1, 9):
        direct = Counter()
        for rest in combinations(range(1, 8), core_size - 1):
            core = {0, *rest}
            empty = sum(not core.intersection(pair) for pair in
                        ((0, 1), (2, 3), (4, 5), (6, 7)))
            direct[empty, int(1 in core)] += 1
        assert pinned_histogram(4, core_size) == direct


def test_charges():
    histogram = pinned_histogram(64, 59)
    core_count = comb(127, 58)
    assert sum(histogram.values()) == core_count
    scale = comb(127, 62)
    tables = (
        {24: (586, 580), 25: (482, 498), 26: (894, 836)},
        {24: (600, 594), 25: (484, 501), 26: (945, 877)},
    )
    for lost, special in enumerate(tables):
        cap = Fraction(59 * 22 * 21, 59 - lost)

        def charge(empty, pinned_mate):
            if empty <= 23:
                return cap
            if empty in special:
                return special[empty][pinned_mate]
            return Fraction(59 * empty * (empty - 1), 59 - lost)

        for empty, pinned_mate in pinned_histogram(64, 60):
            single = 67 - 2 * empty + pinned_mate
            unchanged = 59 - pinned_mate - single
            charges = (
                [charge(empty + 1, pinned_mate)] * single
                + [charge(empty, pinned_mate)] * unchanged
                + [charge(empty, 0)] * pinned_mate
            )
            assert len(charges) == 59
            assert sum(sorted(charges)[:59 - lost]) >= 59 * empty * (empty - 1)

        excess = sum(count * max(0, charge(*state) - cap)
                     for state, count in histogram.items())
        bound = 2 * (core_count * cap + 64 * excess) / (59 * scale)
        floor = (10940836, 11151473)[lost]
        assert Fraction(floor, 10**6) < bound < Fraction(floor + 1, 10**6)
        compressed = Fraction((102538, 25439)[lost], 10**6)
        assert bound + compressed < Fraction(56, 5)
        print(f"At most {lost} exceptional deletions: {float(bound):.9f} C1")


if __name__ == "__main__":
    test_horizon()
    test_charges()
