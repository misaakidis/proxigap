"""Verify §328's group-algebra and singleton formulas with forced labels.

Enumerate anchored supports at the eight-label horizon and check the
integer coefficients and Boolean group-algebra sums at F17. At 128
labels check all completions of a forced 58-set. Runtime under a second,
standard library only.
"""

from collections import Counter
from itertools import combinations
from math import comb


def matchings(length):
    return [
        [(x, (2 * index + 1 - x) % length) for x in range(0, length, 2)]
        for index in range(length // 2)
    ]


def selected_counts(length, size, forced, origin, power):
    modulus = length // 2
    counts = Counter()
    for index, matching in enumerate(matchings(length)):
        polynomial = Counter({(0, 0, 0): 1})
        for x, y in matching:
            updated = Counter()
            for subset in (set(), {x}, {y}, {x, y}):
                if ({x, y} & forced) - subset:
                    continue
                for (chosen, empty, residue), coefficient in polynomial.items():
                    if chosen + len(subset) <= size:
                        term = (chosen + len(subset), empty + int(not subset),
                                (residue + sum(subset)) % modulus)
                        updated[term] += coefficient
            polynomial = updated
        for (chosen, empty, residue), coefficient in polynomial.items():
            if chosen == size and (origin - power * residue) % modulus == index:
                counts[empty] += coefficient
    return counts


def singleton_choices(length, size, forced, singletons, origin, power):
    modulus = length // 2
    double_count = (size - len(singletons)) // 2
    inverse = pow(1 + 2 * power * double_count, -1, modulus)
    index = (origin - power * (double_count + sum(singletons))) * inverse % modulus
    optional = []
    mandatory = []
    for x, y in matchings(length)[index]:
        pair = {x, y}
        if pair & singletons:
            if len(pair & singletons) != 1 or (pair - singletons) & forced:
                return index, [], [], -1
        elif pair & forced:
            mandatory.append((x, y))
        else:
            optional.append((x, y))
    return index, mandatory, optional, double_count - len(mandatory)


def direct_profiles(length, size, forced, origin, power):
    modulus = length // 2
    fibers = {}
    counts = Counter()
    for extra in combinations(sorted(set(range(length)) - forced), size - len(forced)):
        support = forced | set(extra)
        index = (origin - power * sum(support)) % modulus
        singles = frozenset(x for x in support if (2 * index + 1 - x) % length not in support)
        fibers.setdefault(singles, []).append((index, support))
        counts[modulus - (size + len(singles)) // 2] += 1
    return counts, fibers


def test_horizon():
    length, size, prime, generator = 8, 4, 17, 9
    for extra_count in range(4):
        for anchors in combinations(range(1, length), extra_count):
            forced = {0, *anchors}
            for power in (1, 2):
                counts, fibers = direct_profiles(length, size, forced, 1, power)
                assert counts == selected_counts(length, size, forced, 1, power)
                for singles, fiber in fibers.items():
                    index, fixed, optional, needed = singleton_choices(
                        length, size, forced, singles, 1, power,
                    )
                    assert all(chosen == index for chosen, _ in fiber)
                    assert len(fiber) == comb(len(optional), needed)
                    base = sum(pow(generator, x, prime) for x in singles)
                    base += sum(pow(generator, x, prime) for pair in fixed for x in pair)
                    sums = [{base % prime}] + [set() for _ in range(needed)]
                    for x, y in optional:
                        value = (pow(generator, x, prime) + pow(generator, y, prime)) % prime
                        for degree in range(needed, 0, -1):
                            sums[degree].update((z + value) % prime for z in sums[degree - 1])
                    assert sums[needed] == {
                        sum(pow(generator, x, prime) for x in support) % prime
                        for _, support in fiber
                    }


def test_prize_size():
    length, size = 128, 60
    pairs = sorted(tuple(sorted(pair)) for pair in matchings(length)[0])
    forced = set().union(*(set(pair) for pair in pairs[:29]))
    counts, fibers = direct_profiles(length, size, forced, 30, 1)
    assert sum(counts.values()) == comb(70, 2)
    assert counts[34] == 35 and counts[33] == 18
    for singles, fiber in fibers.items():
        index, _, options, needed = singleton_choices(length, size, forced, singles, 30, 1)
        assert all(chosen == index for chosen, _ in fiber)
        assert len(fiber) == comb(len(options), needed)
    print("128 labels, 2,415 anchored supports: 35 fully paired, 18 with two singletons")


if __name__ == "__main__":
    test_horizon()
    test_prize_size()
