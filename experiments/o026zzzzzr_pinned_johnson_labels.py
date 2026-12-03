"""Verify §324's pinned occupancy counts and Johnson packing bounds.

Check all anchored supports at the eight-label F17 horizon. At 128 labels
reuse the rational Johnson-scheme linear program of §313 and evaluate the
joint representation bound. Runtime a few seconds.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, prod

from o026zzzzzg_fold_charge import delsarte_exact
from o026zzzzzq_fixed_size_orbit_packing import dictionary_count, orbit_state_bounds


def pinned_bounds(label_count, part_size, forced, doubled, mate_forced):
    single = forced - 2 * doubled
    free = label_count // 2 - single - doubled
    remaining = part_size - forced
    if mate_forced:
        return orbit_state_bounds(label_count, single - 1, free, remaining)
    absent = orbit_state_bounds(label_count, single, free - 1, remaining)
    present = orbit_state_bounds(label_count, single, free - 1, remaining - 1)
    return tuple(a + b for a, b in zip(absent, present))


def test_horizon():
    prime, record, pinned = 17, 3, 1
    labels = {pow(record, 2 * j, prime) for j in range(8)}
    matchings = (
        {x: record**2 * pow(x, -1, prime) % prime for x in labels},
        {x: -x % prime for x in labels},
    )
    ground = sorted(labels - {pinned})
    parts = [set(part) for part in combinations(ground, 4)]
    for size in range(5):
        for forced in map(set, combinations(ground, size)):
            completions = [part for part in parts if forced <= part]
            values = (
                {prod(record - x for x in part) % prime for part in completions},
                {(sum(part) % prime, prod(part) % prime) for part in completions},
            )
            for kind, matching in enumerate(matchings):
                doubles = sum(matching[x] in forced for x in forced) // 2
                bound = pinned_bounds(8, 4, size, doubles, matching[pinned] in forced)
                assert len(values[kind]) <= bound[kind]


def test_prize_bound():
    counts = {
        size: min(dictionary_count(size), int(delsarte_exact(127, size, 60 - size)))
        for size in range(30, 47)
    }
    assert counts[45] == 12602216523358188
    assert counts[46] == 306663207048025396

    costs = [[], []]
    for size in range(47):
        options = []
        for doubled in range(size // 2 + 1):
            if 64 - size + doubled > 0:
                options.append(pinned_bounds(128, 59, size, doubled, False))
            if size > 2 * doubled:
                options.append(pinned_bounds(128, 59, size, doubled, True))
        for kind in range(2):
            costs[kind].append(4032 * max(option[kind] for option in options))

    def bound(constant_limit, reflection_limit):
        large = [
            {size: counts[size] * costs[kind][size] for size in range(30, limit + 1)}
            for kind, limit in enumerate((constant_limit, reflection_limit))
        ]
        without_short = sum(sum(bucket.values()) for bucket in large)
        with_short = [
            costs[kind][short]
            + sum(cost for size, cost in large[kind].items() if size + short >= 60)
            + sum(cost for size, cost in large[1 - kind].items() if size + short >= 59)
            for kind in range(2) for short in range(30)
        ]
        return Fraction(max(without_short, *with_short), comb(127, 62))

    for limits, floor in (
        ((45, 45), 25438), ((45, 46), 62702),
        ((46, 45), 63147), ((46, 46), 102537),
    ):
        result = bound(*limits)
        assert Fraction(floor, 10**6) < result < Fraction(floor + 1, 10**6)
        if limits != (46, 46):
            assert result + Fraction(11135425, 10**6) < Fraction(56, 5)
        print(f"Deletion cutoffs {59 - limits[0]}/{59 - limits[1]}: {float(result):.9f} C1")


if __name__ == "__main__":
    test_horizon()
    test_prize_bound()
