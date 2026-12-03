"""Verify §322's representation count and mandatory-label saving.

Check the one-step propagation and the orbit occupancy savings over F17.
Evaluate the shortened subset-family bounds and aggregate them at 128
labels with exact rational arithmetic. Runtime under a second, stdlib only.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, prod


def test_propagation():
    prime = 17
    even = {pow(3, 2 * j, prime) for j in range(8)}
    odd = set(range(1, prime)) - even

    def children(parent):
        constant, reflection = set(), set()
        for t in even:
            a, b, c, d = (
                (hi - t * lo) % prime for lo, hi in zip(parent, parent[1:])
            )
            if a and b:
                record = b * pow(a, -1, prime) % prime
                if record in odd and (c, d) == (
                    a * record**2 % prime, a * record**3 % prime,
                ):
                    constant.add(t)
            if a and d and b == c == 0:
                reflection.add(t)
        return constant, reflection

    assert children([pow(3, j, prime) for j in range(5)]) == (even, set())
    assert children([pow(3, j, prime) + pow(2, j, prime) for j in range(5)]) == (
        {2}, set(),
    )
    assert children([1, 0, 0, 0, 1]) == (set(), even)
    assert children([1, 1, 2, 4, 1]) == (set(), {2})


def test_mandatory_labels():
    prime, record = 17, 3
    even = {pow(3, 2 * j, prime) for j in range(8)}
    powers = {pow(record, j, prime) for j in range(16)}
    # Check the ratio between the two singleton choices.
    for label in even:
        mate = record**2 * pow(label, -1, prime) % prime
        ratio = (record - label) * pow(record - mate, -1, prime) % prime
        assert ratio == -label * pow(record, -1, prime) % prime
        assert ratio in powers
    for matching in (
        {x: -x % prime for x in even},
        {x: record**2 * pow(x, -1, prime) % prime for x in even},
    ):
        pairs = {frozenset((x, matching[x])) for x in even}
        for size in range(len(even) + 1):
            for fixed in combinations(sorted(even), size):
                forced = set(fixed)
                capacities = [3 - len(pair & forced) for pair in pairs]
                assert prod(capacities) <= 3**len(pairs) * Fraction(2, 3)**size


def dictionary_count(size):
    ground = 127
    overlap = 2 * size - 60
    bounds = []
    for fixed in range(overlap + 1):
        excess = Fraction((size - fixed)**2, ground - fixed) - (overlap - fixed)
        if excess > 0:
            local = int((size - overlap) / excess)
            bounds.append(comb(ground, fixed) * local // comb(size, fixed))
    return min(bounds)


def test_packing():
    counts = [dictionary_count(size) for size in range(30, 39)]
    assert counts == [4, 5, 6, 10, 23, 470, 12807, 399242, 13713507]
    baseline = Fraction(256 * comb(64, 2) * 3**64, comb(127, 62))
    costs = [baseline * Fraction(2, 3)**size for size in range(39)]
    tail = {size: count * costs[size] for size, count in enumerate(counts, 30)}
    bound = max(
        [sum(tail.values())] + [
            costs[small] + sum(cost for size, cost in tail.items() if small + size >= 60)
            for small in range(30)
        ]
    )
    assert bound == sum(tail.values())
    assert Fraction(891201, 10**6) < 2 * bound < Fraction(891202, 10**6)
    print(f"At least 21 deletions of either type: {float(2 * bound):.9f} C1")


if __name__ == "__main__":
    test_propagation()
    test_mandatory_labels()
    test_packing()
