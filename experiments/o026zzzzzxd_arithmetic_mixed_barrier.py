"""Verify §336's cyclotomic norm cut and exact exceptional cases.

Check the collision forms at the F17 horizon. At 256 roots, generate
only normalized triples with two positive coefficient collisions.
Apply the two-adic norm refinement and check the remaining triples
at the BLS12-381 scalar prime. Runtime under a minute, stdlib only.
"""

from collections import Counter, defaultdict
from itertools import combinations
from math import comb

from o026zzzzzn_mixed_record_involutions import PRIZE_PRIME, root_of_order


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def collision_forms():
    even = [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0)]
    odd = [(0, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    terms = [[], []]
    for i, j in ((0, 1), (1, 2), (2, 0)):
        for sign, u, v in ((1, i, j), (-1, j, i)):
            terms[0].append((add(even[u], even[v], odd[v]), sign))
            terms[1].append((add(odd[u], even[v], odd[v]), sign))
    return terms, collision_relations(terms)


def collision_relations(terms):
    directions = defaultdict(list)
    for group in terms:
        for (first, sign), (second, other_sign) in combinations(group, 2):
            row = tuple(a - b for a, b in zip(first, second))
            if next(a for a in row if a) < 0:
                row = tuple(-a for a in row)
            directions[row].append(sign * other_sign)
    assert len(directions) == 15
    assert len({tuple(a % 2 for a in row) for row in directions}) == 15
    assert all(len(signs) == 2 and signs[0] == signs[1] for signs in directions.values())
    return [(row, signs[0]) for row, signs in directions.items()]


def candidates(order, relations, admissible=None):
    if admissible is None:
        def admissible(x, y, z, w):
            return 0 < x < y and z and w and z != w and ((x + z) % order or (y + w) % order)
    found = set()
    for (first, sign), (second, other_sign) in combinations(relations, 2):
        i, j = next((i, j) for i, j in combinations(range(4), 2)
                    if (first[i] * second[j] - first[j] * second[i]) % 2)
        k, l = (q for q in range(4) if q not in (i, j))
        determinant = first[i] * second[j] - first[j] * second[i]
        target_a = 0 if sign == 1 else order // 2
        target_b = 0 if other_sign == 1 else order // 2
        coordinates = [0] * 4
        for u in range(order):
            coordinates[k] = u
            for v in range(order):
                coordinates[l] = v
                a = target_a - first[k] * u - first[l] * v
                b = target_b - second[k] * u - second[l] * v
                coordinates[i] = (a * second[j] - first[j] * b) * determinant % order
                coordinates[j] = (first[i] * b - a * second[i]) * determinant % order
                if admissible(*coordinates):
                    found.add(tuple(coordinates))
    return found


def energy(coordinates, order, relations):
    total = 12
    for row, sign in relations:
        delta = sum(a * b for a, b in zip(row, coordinates)) % order
        if delta == 0:
            total += 4 * sign
        elif delta == order // 2:
            total -= 4 * sign
    return total


def arithmetic_test(order, coordinates, roots, prime):
    x, y, z, w = (roots[j] for j in coordinates)
    u, v = x * z % prime - 1, y * w % prime - 1
    a = ((x - 1) * v - (y - 1) * u) % prime
    b = ((z - 1) * v - (w - 1) * u) % prime
    return (pow(a, order, prime) + pow(b, order, prime)) % prime == 0


def cyclotomic_data(coordinates, order, terms, expansions):
    coefficients = Counter()
    binary = []
    for offset, group in enumerate(terms, 1):
        mask = 0
        for row, sign in group:
            exponent = offset + 2 * sum(a * b for a, b in zip(row, coordinates))
            index = exponent % order
            mask ^= expansions[index]
            coefficients[index] += sign if (exponent // order) % 2 == 0 else -sign
        binary.append(mask)

    def depth(mask):
        return (mask & -mask).bit_length() - 1 if mask else order

    uniform_depth = max(4, min(depth(binary[0] ^ binary[1]), depth(binary[1]) + 2))
    return coefficients, uniform_depth


def test_horizon(terms, relations):
    order, prime = 8, 17
    roots = [pow(3, 2 * j, prime) for j in range(order)]
    selected = candidates(order, relations)
    failures = Counter()
    for x, y in combinations(range(1, order), 2):
        for z in range(1, order):
            for w in range(1, order):
                if z == w or ((x + z) % order == (y + w) % order == 0):
                    continue
                coordinates = (x, y, z, w)
                coefficients = Counter()
                for offset, group in enumerate(terms, 1):
                    for row, sign in group:
                        exponent = offset + 2 * sum(a * b for a, b in zip(row, coordinates))
                        coefficients[exponent % order] += sign * (-1)**(exponent // order)
                trace_energy = sum(coef**2 for coef in coefficients.values())
                assert trace_energy == energy(coordinates, order, relations)
                assert trace_energy <= 16 or coordinates in selected
                if arithmetic_test(order, coordinates, roots, prime):
                    failures[trace_energy] += 1
    assert failures[24] == 126
    assert failures[40] == 6


def test_prize(terms, relations):
    order, prime = 128, PRIZE_PRIME
    assert 16**64 < 16 * prime
    root = root_of_order(order, prime)**2 % prime
    roots = [pow(root, j, prime) for j in range(order)]
    expansions = [sum(1 << k for k in range(order) if k & j == k)
                  for j in range(order)]
    selected = candidates(order, relations)
    assert len(selected) == 410145
    high_energy = excluded = checked = 0
    for coordinates in selected:
        trace_energy = energy(coordinates, order, relations)
        if trace_energy <= 16:
            continue
        high_energy += 1
        _, uniform_depth = cyclotomic_data(coordinates, order, terms, expansions)
        if trace_energy**64 < prime << uniform_depth:
            excluded += 1
            continue
        checked += 1
        assert not arithmetic_test(order, coordinates, roots, prime)

    assert (high_energy, excluded, checked) == (361035, 27351, 333684)
    total = comb(127, 2) * (127 * 126 - 1)
    assert checked * 10000 < 27 * total
    print(f"{total:,} normalized triples: {checked:,} need the scalar-field check")


if __name__ == "__main__":
    terms, relations = collision_forms()
    test_horizon(terms, relations)
    test_prize(terms, relations)
