"""Verify §332's balanced deletion recovery and mixed-class deficit bound.

Enumerate balanced two-of-each deletions on the eight-label horizon.
At 128 labels evaluate the size-47 core tail and the new forest edge
by exact arithmetic. Runtime a few seconds, standard library only.
"""

from fractions import Fraction
from itertools import accumulate, combinations, product
from math import comb

from o026zzzzzl_reflection_tail_capacity import locator
from o026zzzzzs_joint_ordinary_charge import pinned_histogram
from o026zzzzzx_reflection_tree_charge import CAP, charge, cycle_histogram


def test_horizon():
    prime, record = 17, 3
    even = {pow(3, 2 * j, prime) for j in range(8)}
    odd = set(range(1, prime)) - even
    part = {2, 4, 8, 9, 13}
    dictionary = part | {record}
    weights = {}
    for label in dictionary:
        basis = locator(dictionary - {label}, prime)
        denominator = sum(coef * label**j for j, coef in enumerate(basis)) % prime
        weights[label] = basis[0] * pow(denominator, -1, prime) % prime
    weights[2] = weights[4] = 0
    weights[13] = 2 * weights[13] % prime

    def moments(labels, size):
        coefficients = locator(labels, prime)
        masses = {
            label: weight * sum(coef * label**j for j, coef in enumerate(coefficients)) % prime
            for label, weight in weights.items()
        }
        return [sum(value * label**j for label, value in masses.items()) % prime
                for j in range(size)]

    cores = set()
    for labels in map(set, combinations(sorted(even - {1}), 5)):
        denominator, numerator = moments(labels, 2)
        if not denominator or numerator * pow(denominator, -1, prime) % prime not in odd:
            continue
        constant, reflection = [], []
        for x in sorted(labels):
            a, b, c = moments(labels - {x}, 3)
            if (a * c - b**2) % prime == 0:
                constant.append(x)
            elif b == 0:
                reflection.append(x)
        for left, right in product(combinations(constant, 2), combinations(reflection, 2)):
            core = frozenset(labels - set(left) - set(right))
            assert core not in cores
            cores.add(core)
    core = frozenset({13})
    assert cores == {core}
    full = moments(core, 6)
    for labels, shifts in (({8, 9, record}, range(3)), ({2, 4}, range(1, 3))):
        coefficients = locator(labels, prime)
        for shift in shifts:
            assert sum(coef * full[j + shift] for j, coef in enumerate(coefficients)) % prime == 0
    print(f"Eight labels: {len(cores)} balanced cores")


def test_deficit_bound():
    mixed_counts = [
        (c, i) for c in range(8, 14) for i in range(8, 14)
        if c + i >= 20 and (min(c, i) >= 9 or max(c, i) == 13)
    ]
    costs = {}
    for empty, mate in pinned_histogram(64, 60):
        single = 67 - 2 * empty + mate
        peels = sorted(
            [charge(empty + 1, mate)] * single
            + [charge(empty, mate)] * (59 - single - mate)
            + [charge(empty, 0)] * mate
        )
        by_count = list(accumulate(peels, initial=0))
        for constant, reflection in mixed_counts:
            deficit = max(0, empty * (empty - 1) - by_count[59 - constant - reflection] / 59)
            multiplicity = comb(constant, 6) * comb(reflection, 6)
            costs[empty] = max(costs.get(empty, 0), deficit / multiplicity)

    histogram = pinned_histogram(64, 48)
    core_count = comb(127, 47)
    assert sum(histogram.values()) == core_count
    deficit_sum = previous = 0
    for empty in range(max(z for z, _ in histogram) + 1):
        current = max(previous, costs.get(empty, 0))
        tail = sum(count for (z, _), count in histogram.items() if z >= empty)
        deficit_sum += (current - previous) * min(core_count, 64 * tail)
        previous = current
    normalized_deficit = deficit_sum / comb(127, 62)
    assert Fraction(101435, 10**9) < normalized_deficit < Fraction(101436, 10**9)

    joint = cycle_histogram(128, 59, 128, cutoff=24)

    def excess(empty):
        return max(0, min(charge(empty, 0), charge(empty, 1)) - CAP)

    overlap = sum(count * min(excess(z), excess(w)) for (z, w), count in joint.items())
    extra_saving = Fraction(2, 59 * comb(127, 62)) * overlap
    assert Fraction(51531, 10**9) < extra_saving < Fraction(51532, 10**9)
    upper = Fraction(11174492 + 25439, 10**6) + normalized_deficit - extra_saving
    assert upper < Fraction(11199981, 10**6)
    print(f"Balanced mixed deficits: {float(normalized_deficit):.12f} C1")
    print(f"Covered classes with all six forest levels: < {float(upper):.9f} C1")


if __name__ == "__main__":
    test_horizon()
    test_deficit_bound()
