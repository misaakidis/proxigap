"""Verify §326's variable deletion budget and opposite-reflection correction.

Check the joint histogram on eight labels, then convolve the four-cycle
occupancies of the two matchings at 128 labels. Verify all the local
deletion budgets and evaluate the weighted overlap exactly. Runtime a
few seconds, standard library only.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

from o026zzzzzs_joint_ordinary_charge import pinned_histogram


def four_cycle_states(pinned):
    states = Counter()
    for a, b, c, d in product((0, 1), repeat=4):
        if pinned and not a:
            continue
        first = int(a == b == 0) + int(c == d == 0)
        second = int(a == c == 0) + int(b == d == 0)
        states[a + b + c + d, first, second] += 1
    return states


def joint_histogram(cycles, size):
    states = four_cycle_states(True)
    free_cycle = four_cycle_states(False)
    for used in range(1, cycles):
        remaining = 4 * (cycles - used - 1)
        updated = Counter()
        for (chosen, first, second), count in states.items():
            for (added, first_delta, second_delta), multiplicity in free_cycle.items():
                total = chosen + added
                if size - remaining <= total <= size:
                    updated[total, first + first_delta, second + second_delta] += (
                        count * multiplicity
                    )
        states = updated
    return Counter({(first, second): count for (chosen, first, second), count
                    in states.items() if chosen == size})


def test_horizon():
    first_pairs = ((0, 1), (2, 3), (4, 5), (6, 7))
    second_pairs = ((0, 2), (1, 3), (4, 6), (5, 7))
    for size in range(1, 9):
        direct = Counter()
        for tail in combinations(range(1, 8), size - 1):
            core = {0, *tail}
            first = sum(not core.intersection(pair) for pair in first_pairs)
            second = sum(not core.intersection(pair) for pair in second_pairs)
            direct[first, second] += 1
        assert joint_histogram(2, size) == direct


CAP = Fraction(59 * 22 * 21, 58)
CHARGES = {24: (600, 594), 25: (484, 501), 26: (1008, 936)}


def charge(empty, mate):
    if empty <= 23:
        return CAP
    if empty in CHARGES:
        return CHARGES[empty][mate]
    return Fraction(59 * empty * (empty - 1), 33)


def test_prize_bound():
    middle = {17: 24, 18: 20, 19: 16, 20: 11, 21: 6,
              22: 1, 23: 1, 24: 1, 25: 2}
    for empty, mate in pinned_histogram(64, 60):
        lost = (18 if mate else 20) if empty == 26 else middle.get(empty, 26)
        single = 67 - 2 * empty + mate
        charges = sorted(
            [charge(empty + 1, mate)] * single
            + [charge(empty, mate)] * (59 - single - mate)
            + [charge(empty, 0)] * mate
        )
        assert len(charges) == 59
        assert sum(charges[:59 - lost]) >= 59 * empty * (empty - 1)

    core_count = comb(127, 58)
    histogram = pinned_histogram(64, 59)
    joint = joint_histogram(32, 59)
    assert sum(joint.values()) == core_count
    marginal = Counter()
    for (first, second), count in joint.items():
        assert count == joint[second, first]
        marginal[first] += count
    assert all(count == histogram[empty, 0] + histogram[empty, 1]
               for empty, count in marginal.items())

    excess = sum(count * max(0, charge(*state) - CAP)
                 for state, count in histogram.items())

    def lower_excess(empty):
        return max(0, min(charge(empty, 0), charge(empty, 1)) - CAP)

    overlap = sum(count * min(lower_excess(first), lower_excess(second))
                  for (first, second), count in joint.items())
    scale = Fraction(2, 59 * comb(127, 62))
    saving = scale * 32 * overlap
    bound = scale * (core_count * CAP + 64 * excess) - saving
    assert Fraction(2386, 10**6) < saving < Fraction(2387, 10**6)
    assert Fraction(11174085, 10**6) < bound < Fraction(11174086, 10**6)
    assert bound + Fraction(25439, 10**6) < Fraction(56, 5)
    print(f"Opposite-reflection correction: {float(saving):.9f} C1")
    print(f"Variable ordinary-deletion budget: {float(bound):.9f} C1")


if __name__ == "__main__":
    test_horizon()
    test_prize_bound()
