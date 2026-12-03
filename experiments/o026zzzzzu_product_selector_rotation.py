"""Verify §327's rotation identity and fixed-reflection distribution.

Check complete selected profiles on the eight-label horizon, including
stationary constraints and rotation by a subgroup. Compute the exact
pinned product-law mean and middle-range mass at 128 labels. Runtime
under a second, standard library only.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

from o026zzzzzs_joint_ordinary_charge import pinned_histogram


def test_horizon():
    length = 4
    even, odd = set(range(length)), set(range(length))

    def profile(stationary, moving, start):
        states = []
        for offset in range(length):
            index = (start + offset) % length
            empty = sum((index - a) % length not in moving for a in even - stationary)
            states.append((empty, int(index in moving)))
        return tuple(states)

    for stationary_size in range(1, 5):
        for others in combinations(range(1, length), stationary_size - 1):
            stationary = {0, *others}
            moving_size = 4 - stationary_size
            full = [set(points) for points in combinations(sorted(odd), moving_size)]
            # The second family has a forced orbit under shifts by two.
            restricted = [moving for moving in full if {0, 2} <= moving]
            for family, stride in ((full, 1), (restricted, 2)):
                for power in (0, 1, 2, 3):
                    selected, fixed = Counter(), Counter()
                    for moving in family:
                        exponent = sum(2 * a for a in stationary)
                        exponent += sum(2 * b + 1 for b in moving)
                        index = (1 - power * exponent) % length
                        origin = index % stride
                        recentered = {(b + origin - index) % length for b in moving}
                        assert recentered in family
                        assert profile(stationary, moving, index) == profile(
                            stationary, recentered, origin,
                        )
                        selected[origin, profile(stationary, moving, index)] += 1
                        fixed[origin, profile(stationary, moving, origin)] += 1
                    assert selected == fixed


def test_prize_distribution():
    histogram = pinned_histogram(64, 60)
    total = sum(histogram.values())
    assert total == comb(127, 59)
    weight = sum(count * empty * (empty - 1) for (empty, _), count in histogram.items())
    assert weight == 63 * 62 * comb(123, 59)
    assert Fraction(weight, total) == Fraction(977262, 3175)
    middle = sum(count for (empty, _), count in histogram.items() if 17 <= empty <= 26)
    assert Fraction(765308, 10**6) < Fraction(middle, total) < Fraction(765309, 10**6)
    print(f"Pure product selector: mean weight {weight / total:.9f}")
    print(f"Pure product selector: {100 * middle / total:.6f}% in the middle range")


if __name__ == "__main__":
    test_horizon()
    test_prize_distribution()
