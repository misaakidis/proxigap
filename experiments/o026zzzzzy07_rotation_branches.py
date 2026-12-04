"""Section 371. Exact branch counts, rotation orbits, and the half-orbit test.

Exhausts small product-normalized orbits and half-orbits over F_97.
Checks the odd-order degree calculation through conductor 256.
Runs in a few seconds.
"""

from collections import defaultdict
from itertools import combinations
from math import prod

from o026zzzzzy02_locator_projection import evaluate, locator
from o026zzzzzy03_projection_and_reflection_swaps import P, subgroup


def branch_counts():
    n = 16
    domain = subgroup(n)
    w = domain[1]
    alpha, beta = [x for x in range(1, P) if x not in domain][:2]
    groups = defaultdict(list)
    for support in combinations(range(n), 5):
        values = tuple(
            (prod(alpha - pow(root, i, P) for i in support)
             + 3 * prod(beta - pow(root, i, P) for i in support)) % P
            for root in (w, -w)
        )
        groups[sum(support) % n].append(values)
    counts = {}
    for j, values in groups.items():
        plus = sum(x == 1 for x, _ in values)
        minus = sum(y == 1 for _, y in values)
        either = sum(x == 1 or y == 1 for x, y in values)
        both = sum(x == y == 1 for x, y in values)
        assert plus + minus == either + both
        counts[j] = (plus, minus, either, both)
    assert (counts[0], counts[1], counts[9]) == ((3, 3, 5, 1), (9, 2, 10, 1), (2, 9, 10, 1))


def collinear(points):
    x0, y0 = points[0]
    u, v = next(((x - x0, y - y0) for x, y in points if (x, y) != (x0, y0)), (0, 0))
    return all(((x - x0) * v - (y - y0) * u) % P == 0 for x, y in points)


def rotation_records(coeffs, t, rotations, poles):
    return [
        tuple(evaluate(coeffs, x * pow(a, -1, P) % P, P) * pow(a, t, P) % P for x in poles)
        for a in rotations
    ]


def check_orbits():
    full_counts = []
    half_counts = []
    for n, t in ((8, 5), (16, 9), (16, 11), (16, 13)):
        m, delta = n // 2, t - n // 2
        domain = subgroup(n)
        halves = [{x for x in domain if pow(x, m, P) == sign % P} for sign in (1, -1)]
        outside = [x for x in range(1, P) if x not in domain]
        poles = [(outside[0], -outside[0] % P)]
        poles += [
            (a, b) for a, b in combinations(outside[:12], 2)
            if pow(a * pow(b, -1, P), 3, P) != 1
        ][:7]
        cases = hits = 0
        for roots in combinations(domain, t):
            if prod(roots) % P != 1:
                continue
            cases += 1
            coeffs = locator(roots, P)
            assert not collinear(rotation_records(coeffs, t, domain, outside[:2]))
            if n != 16:
                continue
            support = set(roots)
            for pole_pair in poles:
                for half in halves:
                    if not collinear(rotation_records(coeffs, t, half, pole_pair)):
                        continue
                    hits += 1
                    closed = [
                        i for i, domain_half in enumerate(halves)
                        if all(-x % P in support for x in support & domain_half)
                    ]
                    assert len(closed) == 1
                    assert len(support & halves[closed[0]]) > n // 4
                    other = support & halves[1 - closed[0]]
                    assert sum(-x % P in other for x in other) // 2 <= (delta - 1) // 2
        full_counts.append(cases)
        if n == 16:
            half_counts.append(hits)
    assert full_counts == [7, 715, 273, 35]
    assert half_counts == [16, 0, 0]

    for n in (8, 16, 32, 64, 128, 256):
        for t in range(n // 2 + 1, n, 2):
            for d in range(3, 2 * n, 2):
                e = t * pow(d, -1, n) % n
                m = (t - 1) // d
                assert min(max(e, m), n - e + m) < t


if __name__ == "__main__":
    branch_counts()
    check_orbits()
    print("Branch counts verified. Full half-orbit counts at T=9,11,13: 16, 0, 0.")
