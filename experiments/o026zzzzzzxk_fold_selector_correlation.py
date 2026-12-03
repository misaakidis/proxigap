"""Verify §343's fold correlation and dyadic balance criterion.

Exhaust pairs of nonempty phase sets at size eight, then realize two
forced-filter examples on the 128-label product-law family.
Runtime a few seconds, standard library only.
"""

from fractions import Fraction
from itertools import combinations, product

from o026zzzzzxa_michell_reflection_green import convolve
from o026zzzzzzxj_fold_time_stress import fold, normalized_convolution


def balanced_shells(points, size):
    balanced = set()
    half = 1
    while half < size:
        counts = [0] * (2 * half)
        for point in points:
            counts[point % (2 * half)] += 1
        if counts[:half] == counts[half:]:
            balanced.add(half)
        half *= 2
    return balanced


def test_shell_criterion():
    size = 8
    data = []
    for count in range(1, size + 1):
        for points in combinations(range(size), count):
            data.append((
                [int(j in points) for j in range(size)],
                balanced_shells(points, size),
            ))
    for (first, first_balance), (second, second_balance) in product(data, repeat=2):
        counts = convolve(first, second)
        assert (len(set(counts)) == 1) == (first_balance | second_balance == {1, 2, 4})


def inner(first, second):
    return Fraction(sum(a * b for a, b in zip(first, second)), len(first))


def negacyclic(left, right):
    length = len(left)
    return [Fraction(sum(left[i] * right[(k - i) % length] * (1 if i <= k else -1)
                         for i in range(length)), length) for k in range(length)]


def test_forced_128_labels():
    length, step, size = 64, 8, 8
    first = {j for j in range(length) if j % step in (1, 2, 3, 4)} | {5, 15}
    second = {j for j in range(length) if j % step in (0, 1, 2, 3)} | {4, 22}

    def translated(mask, phase):
        return {(j + step * phase) % length for j in mask}

    def selector(a, b):
        return (21 + 2 * sum(a) + 2 * sum(b) + len(b)) % length

    def score(z):
        return z * (z - 1)

    profile = convolve([int(j in first) for j in range(length)],
                       [int(j in second) for j in range(length)])
    start = selector(first, second)
    values = [score(profile[(start + step * j) % length]) for j in range(size)]
    assert values == [600, 600, 552, 552, 552, 552, 552, 552]
    mean = inner(values, [1] * size)

    for phases_a, phases_b, expected in (
        ({0, 2, 4, 6}, {0, 1, 4, 5}, Fraction(564)),
        ({0, 1, 7}, {0, 1, 7}, Fraction(1736, 3)),
    ):
        # Multiplication by three translates physical phases to relative ones.
        # Force the first marked index to be occupied at every excluded phase.
        forced_a = {0} | {(5 + step * j) % length for j in range(size)
                          if 3 * j % size not in phases_a}
        forced_b = {(4 + step * j) % length for j in range(size) if 3 * j % size not in phases_b}
        allowed_a = [translated(first, j) for j in range(size)
                     if not translated(first, j) & forced_a]
        allowed_b = [translated(second, j) for j in range(size)
                     if not translated(second, j) & forced_b]
        assert len(allowed_a) == len(phases_a) and len(allowed_b) == len(phases_b)
        selected = sum(score(sum((selector(a, b) - x) % length in b for x in a))
                       for a, b in product(allowed_a, allowed_b))
        assert Fraction(selected, len(allowed_a) * len(allowed_b)) == expected

        f = [Fraction(size * int(j in phases_a), len(phases_a)) for j in range(size)]
        g = [Fraction(size * int(j in phases_b), len(phases_b)) for j in range(size)]
        q = values
        assert inner(q, normalized_convolution(f, g)) == expected
        cross_terms = []
        while len(q) > 1:
            density = normalized_convolution(f, g)
            detail = negacyclic(fold(f, -1), fold(g, -1))
            assert detail == fold(density, -1)
            cross_terms.append(inner(fold(q, -1), detail))
            q, f, g = fold(q), fold(f), fold(g)
        assert mean + sum(cross_terms) == expected
        if expected == mean:
            assert cross_terms == [0, 0, 0]
    print("128 labels: complementary forced phase sets give mean 564; aligned sets give 1736/3")


if __name__ == "__main__":
    test_shell_criterion()
    test_forced_128_labels()
