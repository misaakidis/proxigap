"""Verify §323's fixed-size orbit and evaluation-family bounds.

Check the orbit counts against the eight-label F17 horizon. At 128 labels,
use exact subset intersection bounds and account jointly for the two
representation types. Runtime under a second, standard library only.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, prod


def occupancy_bounds(label_count, part_size, forced, doubled):
    singly_forced = forced - 2 * doubled
    free = label_count // 2 - singly_forced - doubled
    remaining = part_size - forced
    return orbit_state_bounds(label_count, singly_forced, free, remaining)


def orbit_state_bounds(label_count, singly_forced, free, remaining):
    constant = reflection = 0
    for added_mates in range(min(singly_forced, remaining) + 1):
        for singletons in range(min(free, remaining - added_mates) + 1):
            twice_pairs = remaining - added_mates - singletons
            if twice_pairs % 2 or twice_pairs // 2 > free - singletons:
                continue
            patterns = comb(singly_forced, added_mates) * comb(free, singletons)
            pair_choices = comb(free - singletons, twice_pairs // 2)
            signs = 2**singletons
            constant += patterns * pair_choices * min(2 * label_count, signs)
            reflection += patterns * signs * min(label_count // 2, pair_choices)
    return constant, reflection


def test_horizon():
    prime, record = 17, 3
    labels = {pow(record, 2 * j, prime) for j in range(8)}
    record_pairs = {
        frozenset((x, record**2 * pow(x, -1, prime) % prime)) for x in labels
    }
    antipodal_pairs = {frozenset((x, -x % prime)) for x in labels}
    parts = [set(part) for part in combinations(sorted(labels), 4)]
    for forced_size in range(5):
        for forced in map(set, combinations(sorted(labels), forced_size)):
            completions = [part for part in parts if forced <= part]
            constant = {prod(record - x for x in part) % prime for part in completions}
            reflection = {
                (sum(part) % prime, prod(part) % prime) for part in completions
            }
            record_doubles = sum(pair <= forced for pair in record_pairs)
            antipodal_doubles = sum(pair <= forced for pair in antipodal_pairs)
            assert len(constant) <= occupancy_bounds(8, 4, forced_size, record_doubles)[0]
            assert len(reflection) <= occupancy_bounds(8, 4, forced_size, antipodal_doubles)[1]


def dictionary_count(size):
    ground = 127
    overlap = 2 * size - 60
    bounds = []
    for pool_size in range(ground):
        tail = 0
        for threshold in range(min(size, pool_size), max(0, size + pool_size - ground) - 1, -1):
            tail += comb(pool_size, threshold) * comb(ground - pool_size, size - threshold)
            if threshold * ground < size * pool_size:
                break
            forced_overlap = Fraction((size - threshold)**2, ground - pool_size)
            if pool_size:
                forced_overlap += Fraction(threshold**2, pool_size)
            excess = forced_overlap - overlap
            if excess > 0:
                local = int((size - overlap) / excess)
                bounds.append(local * comb(ground, size) // tail)
    return min(bounds)


def test_prize_bound():
    costs = [[], []]
    for size in range(46):
        per_pairing = [
            occupancy_bounds(128, 59, size, doubled) for doubled in range(size // 2 + 1)
        ]
        for kind in range(2):
            costs[kind].append(4032 * max(pair[kind] for pair in per_pairing))
    counts = {size: dictionary_count(size) for size in range(30, 46)}
    assert counts[38] == 10182675 and counts[45] == 22530913013248715
    large = [
        {size: count * costs[kind][size] for size, count in counts.items()}
        for kind in range(2)
    ]
    with_short = [
        costs[kind][short]
        + sum(cost for size, cost in large[kind].items() if size + short >= 60)
        + sum(cost for size, cost in large[1 - kind].items() if size + short >= 59)
        for kind in range(2) for short in range(30)
    ]
    without_short = sum(sum(bucket.values()) for bucket in large)
    upper_count = max(without_short, *with_short)
    bound = Fraction(upper_count, comb(127, 62))
    assert Fraction(54832, 10**6) < bound < Fraction(54833, 10**6)
    assert bound + Fraction(11135425, 10**6) < Fraction(56, 5)
    print(f"At least 14 deletions of either type: {float(bound):.9f} C1")


if __name__ == "__main__":
    test_horizon()
    test_prize_bound()
