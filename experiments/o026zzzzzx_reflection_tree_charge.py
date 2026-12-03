"""Verify §330's reflection-tree correction and extended state budget.

Count joint empty-pair states by alternating-cycle transfer. Use five
levels of the reflection forest at 128 labels and verify the rational
deletion charges. Runtime under a minute, standard library only.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

from o026zzzzzs_joint_ordinary_charge import pinned_histogram


def cycle_histogram(length, size, cycle_length, cutoff=0):
    states = {(0, 0, 0): 1}
    for start in range(0, length, cycle_length):
        # The first vertex of the first cycle is pinned.
        bits = (1,) if start == 0 else (0, 1)
        active = {
            (n + bit, z0, z1, bit, bit): count
            for (n, z0, z1), count in states.items() for bit in bits
            if n + bit <= size
        }
        for offset in range(1, cycle_length):
            remaining = length - start - offset - 1
            first_color = offset % 2 == 1
            updated = Counter()
            for (n, z0, z1, first, last), count in active.items():
                max_new_pairs = (remaining + 3) // 2
                if min(z0, z1) + max_new_pairs < cutoff:
                    continue
                if n + remaining >= size:
                    updated[n, z0 + int(first_color and not last),
                            z1 + int(not first_color and not last), first, 0] += count
                if n < size <= n + remaining + 1:
                    updated[n + 1, z0, z1, first, 1] += count
            active = updated
        states = Counter()
        for (n, z0, z1, first, last), count in active.items():
            states[n, z0, z1 + int(first == last == 0)] += count
    return Counter({(z0, z1): count for (n, z0, z1), count in states.items()
                    if n == size and min(z0, z1) >= cutoff})


def test_horizon():
    for cycle_length in (4, 8, 16):
        matchings = [
            [(start + i, start + (i + 1) % cycle_length)
             for start in range(0, 16, cycle_length) for i in range(color, cycle_length, 2)]
            for color in (0, 1)
        ]
        direct = Counter()
        for tail in combinations(range(1, 16), 6):
            part = {0, *tail}
            direct[tuple(sum(not part.intersection(pair) for pair in matching)
                         for matching in matchings)] += 1
        assert cycle_histogram(16, 7, cycle_length) == direct
        assert cycle_histogram(16, 7, cycle_length, cutoff=2) == {
            state: count for state, count in direct.items() if min(state) >= 2
        }


CAP = Fraction(59 * 22 * 21, 58)
AT_24 = ((59 * 506 - 38 * CAP) / 20, (59 * 506 - 37 * CAP) / 21)
AT_25 = ((59 * 552 - 39 * AT_24[0]) / 19, (59 * 552 - 38 * AT_24[1]) / 20)
AT_26 = (Fraction(59 * 650, 37), Fraction(59 * 650, 40))


def charge(empty, mate):
    if empty <= 23:
        return CAP
    if empty <= 26:
        return (AT_24, AT_25, AT_26)[empty - 24][mate]
    return Fraction(59 * empty * (empty - 1), 33)


def test_prize_bound():
    middle = {17: 24, 18: 20, 19: 16, 20: 11, 21: 6,
              22: 1, 23: 1, 24: 1, 25: 2}
    for empty, mate in pinned_histogram(64, 60):
        lost = (19 if mate else 22) if empty == 26 else middle.get(empty, 26)
        single = 67 - 2 * empty + mate
        charges = sorted(
            [charge(empty + 1, mate)] * single
            + [charge(empty, mate)] * (59 - single - mate)
            + [charge(empty, 0)] * mate
        )
        assert sum(charges[:59 - lost]) >= 59 * empty * (empty - 1)

    marginal = pinned_histogram(64, 59)
    excess = sum(count * max(0, charge(*state) - CAP)
                 for state, count in marginal.items())
    uncorrected = sum(marginal.values()) * CAP + 64 * excess

    def lower_excess(empty):
        return max(0, min(charge(empty, 0), charge(empty, 1)) - CAP)

    correction = 0
    for level in range(1, 6):
        cycle_length = 2 ** (level + 1)
        joint = cycle_histogram(128, 59, cycle_length, cutoff=24)
        overlap = sum(count * min(lower_excess(z0), lower_excess(z1))
                      for (z0, z1), count in joint.items())
        correction += (64 >> level) * overlap
    scale = Fraction(2, 59 * comb(127, 62))
    bound = scale * (uncorrected - correction)
    assert Fraction(11174491, 10**6) < bound < Fraction(11174492, 10**6)
    assert bound + Fraction(25439, 10**6) < Fraction(56, 5)
    print(f"Reflection-tree correction: {float(scale * correction):.9f} C1")
    print(f"Extended deletion budget: {float(bound):.9f} C1")


if __name__ == "__main__":
    test_horizon()
    test_prize_bound()
