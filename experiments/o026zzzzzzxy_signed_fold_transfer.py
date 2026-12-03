"""Section 356. Count the ternary records preserved by the first folded unit.

The nine-state transfer agrees with exhaustive enumeration through N=32.
At N=256 it counts all signed inputs and the slices of equal weight 7 and
25 exactly. Runs in a few seconds with the Python standard library.
"""

from collections import Counter
from itertools import product


SIGNS = (-1, 0, 1)
STATES = tuple(product(SIGNS, repeat=2))
TERMINAL = tuple(int(x + 2 * y in SIGNS) for x, y in STATES)


def transitions(x, y):
    for index, (u, v) in enumerate(STATES):
        first, second = x + y + u, u + y + v
        if first in SIGNS and second in SIGNS:
            yield index, int(bool(u)) + bool(v), int(bool(first)) + bool(second)


EDGES = tuple(tuple(transitions(x, y)) for x, y in STATES)


def transfer(pairs):
    counts = [Counter({(int(bool(x)) + bool(y), bool(y)): 1}) for x, y in STATES]
    for _ in range(pairs - 1):
        next_counts = [Counter() for _ in STATES]
        for src, edges in enumerate(EDGES):
            for dest, input_weight, output_weight in edges:
                for (a, b), count in counts[src].items():
                    next_counts[dest][a + input_weight, b + output_weight] += count
        counts = next_counts

    result = Counter()
    for (x, y), entries in zip(STATES, counts):
        last = x + 2 * y
        if last in SIGNS:
            for (a, b), count in entries.items():
                result[a, b + bool(last)] += count
    return result


def brute_force(size):
    result = Counter()
    for record in product(SIGNS, repeat=size):
        def coeff(index):
            return record[index] if index >= 0 else -record[size + index]

        image = [record[j] - coeff(-j) - coeff(-j - 1) for j in range(size)]
        if all(c in SIGNS for c in image):
            result[sum(map(bool, record)), sum(map(bool, image))] += 1
    return result


def apply_matrix(vector):
    return tuple(sum(vector[dest] for dest, _, _ in edges) for edges in EDGES)


def check():
    for size in (4, 8):
        assert transfer(size // 2) == brute_force(size)

    columns = [TERMINAL]
    for _ in range(4):
        columns.append(apply_matrix(columns[-1]))
    fixed = tuple(a4 - 5 * a3 - 2 * a2 + a0 for a0, _, a2, a3, a4 in zip(*columns))
    assert apply_matrix(fixed) == fixed and sum(fixed) == -1
    assert tuple(map(sum, columns[:4])) == (5, 29, 155, 831)

    counts = transfer(32)
    assert sum(counts.values()) == 224019575985805448591229
    assert counts[7, 7] == 4871230
    assert counts[25, 25] == 7772609721476492178
    assert 2 * 16 * 7 <= 252
    print(f"N=256: {sum(counts.values())} signed records preserved")
    print(f"equal weights 7 and 25: {counts[7, 7]}, {counts[25, 25]}")


if __name__ == "__main__":
    check()
