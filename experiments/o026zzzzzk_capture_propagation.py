"""Check two-label charging and one-odd capture bounds.

Exhaust two deletions on the 8-label reflection model and all mixed
evaluation chords for an anchored pencil over F17. At the prize compute
the monotone charges and exact upper bounds for smallest one-odd
captures with 1, 2, 3, or at least 33 even labels. Runtime under a second.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

from o026zzzzzj_cubic_record_capacity import core_histogram


def weight(empty):
    return empty * (empty - 1)


def deletion_counts(labels, size, empty):
    singles = labels - size - 2 * empty
    doubles = size + empty - labels // 2
    return 4 * comb(doubles, 2), 2 * doubles * singles + doubles, comb(singles, 2)


def test_deletions():
    labels = tuple(range(8))
    reflection = [frozenset((i, (1 - i) % 8)) for i in range(0, 8, 2)]
    for part in map(frozenset, combinations(labels, 4)):
        empty = sum(pair.isdisjoint(part) for pair in reflection)
        counts = Counter(
            sum(pair.isdisjoint(part.difference(deleted)) for pair in reflection) - empty
            for deleted in combinations(part, 2)
        )
        assert tuple(counts[i] for i in range(3)) == deletion_counts(8, 4, empty)


def test_anchored_chords():
    prime, generator = 17, 3
    even = tuple(pow(generator, 2 * i, prime) for i in range(8))
    odd = tuple(generator * label % prime for label in even)

    def evaluation(x):
        return tuple(pow(x, i, prime) for i in range(6))

    def projective_point(vector):
        inverse = pow(next(a for a in vector if a), -1, prime)
        return tuple(a * inverse % prime for a in vector)

    first = tuple((a + b) % prime for a, b in zip(evaluation(even[0]), evaluation(odd[0])))
    second = tuple((a + 2 * b) % prime for a, b in zip(evaluation(even[1]), evaluation(odd[1])))
    pencil = {
        projective_point(tuple((a + t * b) % prime for a, b in zip(first, second)))
        for t in range(prime)
    } | {projective_point(second)}
    hits = {
        (x, y)
        for x in even
        for y in odd
        if any(
            projective_point(tuple((a + t * b) % prime for a, b in zip(evaluation(x), evaluation(y))))
            in pencil
            for t in range(1, prime)
        )
    }
    assert hits == {(even[0], odd[0]), (even[1], odd[1])}
    print("8 labels over F17: the anchored pencil has exactly one mixed chord off its anchor")


def prize_charges():
    charges = {35: Fraction(weight(35))}
    pairs = comb(60, 2)
    for empty in range(34, 3, -1):
        zero, one, two = deletion_counts(128, 60, empty)
        assert zero + one + two == pairs
        inherited = one * charges[empty + 1]
        if two:
            inherited += two * charges[empty + 2]
        target = pairs * weight(empty)
        charges[empty] = max(Fraction(0), (target - inherited) / zero) if zero else Fraction(0)
        assert zero * charges[empty] + inherited >= target
    charges[3] = Fraction(0)
    assert all(charges[z - 1] <= charges[z] for z in range(4, 36))
    return charges


def pointed_share(minimum_even_support, anchored):
    core_count = comb(128, 58)
    b = minimum_even_support
    if not anchored:
        unpointed_parents = Fraction(71 * 70, (129 - b) * (128 - b))
        return min(1, (3 + 68 * (1 - unpointed_parents + Fraction(1, 72))) / 71)

    result = Fraction(0)
    for overlap in range(b):
        unpointed_parents = Fraction(1)
        for parent_size in range(b - 1, 57):
            # Two disjoint off-anchor pairs plus the surviving anchor support.
            cap = 1 if b - overlap + 5 <= 62 - parent_size else 2
            unpointed_parents *= 1 - Fraction(cap, 128 - b - parent_size + overlap)
        free = 71 - b + overlap
        cone_share = Fraction(1, free + 1)
        local = min(1, (3 + (free - 3) * (1 - unpointed_parents + cone_share)) / free)
        type_share = Fraction(comb(b, overlap) * comb(128 - b, 58 - overlap), core_count)
        result += type_share * local
    return result


def prize_bound(minimum_even_support, anchored):
    charges = prize_charges()
    histogram = core_histogram(128, 60)
    core_count = comb(128, 58)
    pointed = pointed_share(minimum_even_support, anchored) * core_count
    bound = Fraction(0)
    for empty in range(4, 36):
        tail = sum(count for missing, count in histogram.items() if missing >= empty)
        extra = 33 * (min(pointed, (63 if anchored else 64) * tail) + anchored * tail)
        multiplicity = min(35 * core_count, 128 * tail + extra)
        bound += (charges[empty] - charges[empty - 1]) * multiplicity
    return bound / (comb(60, 2) * comb(127, 62))


def test_prize():
    for size, anchored, lower, upper in (
        (1, True, 10661410, 10661411),
        (2, True, 11024917, 11024918),
        (3, True, 11191365, 11191366),
        (33, False, 11187886, 11187887),
        (58, False, 9650039, 9650040),
    ):
        bound = prize_bound(size, anchored)
        assert Fraction(lower, 10**6) < bound < Fraction(upper, 10**6)
        assert bound < Fraction(56, 5)
        print(f"Minimum {size:2} even labels: {float(bound):.9f} C1")


if __name__ == "__main__":
    test_deletions()
    test_anchored_chords()
    test_prize()
