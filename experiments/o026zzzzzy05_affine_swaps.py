"""Section 369. Check short swaps on non-origin affine pole lines.

Enumerates all six-root locators on mu_16 over F_97. Checks the record
determined by a directed swap and the two-root matching. Also verifies
the prize-budget arithmetic exactly. Runs in under a second.
"""

from collections import defaultdict
from itertools import combinations
from math import comb, prod

from o026zzzzzzxu_real_dipoles import R
from o026zzzzzy03_projection_and_reflection_swaps import P, subgroup


def value(roots, pole):
    return prod(pole - x for x in roots) % P


def check_geometry():
    domain = subgroup(16)
    alpha, beta = [x for x in range(1, P) if x not in domain][:2]
    classes = defaultdict(list)
    for roots in combinations(domain, 6):
        x, y = value(roots, alpha), value(roots, beta)
        constant = (x + y) % P
        if constant:
            classes[prod(roots) % P, constant].append((frozenset(roots), x, y))
    totals = [0, 0, 0]
    for (_, constant), witnesses in classes.items():
        by_swap = {}
        by_record = defaultdict(set)
        for (left, x, y), (right, xx, yy) in combinations(witnesses, 2):
            old, new = left - right, right - left
            t = len(old)
            if t > 3:
                continue
            assert prod(old) % P == prod(new) % P
            ra = value(new, alpha) * pow(value(old, alpha), -1, P) % P
            rb = value(new, beta) * pow(value(old, beta), -1, P) % P
            if (x, y) == (xx, yy):
                assert (ra, rb) == (1, 1)
                continue
            assert ra != rb
            predicted = constant * (1 - rb) * pow((ra - rb) % P, -1, P) % P
            assert x == predicted and xx == ra * x % P and yy == rb * y % P
            assert by_swap.setdefault((old, new), (x, y)) == (x, y)
            assert by_swap.setdefault((new, old), (xx, yy)) == (xx, yy)
            totals[t - 1] += 1
            if t == 2:
                for pair, point in ((old, (x, y)), (new, (xx, yy))):
                    by_record[point].add(pair)
                    z = point[0] * pow(constant, -1, P) % P
                    a = ((1 - z) * alpha + z * beta) % P
                    b = ((1 - z) * pow(alpha, -1, P) + z * pow(beta, -1, P)) % P
                    first, second = sorted(pair)
                    assert (first + second - a - b * first * second) % P == 0
        point_for_pair = {}
        for point, pairs in by_record.items():
            assert len(set().union(*pairs)) == 2 * len(pairs)
            for pair in pairs:
                assert point_for_pair.setdefault(pair, point) == point
    return tuple(totals)


def check_budget():
    counts = [comb(256, t) * (comb(256 - t, t - 1) // t) for t in range(1, 13)]
    budget = R // 2**128
    assert sum(counts[:11]) * 1500 < budget
    assert sum(counts) * 3 < budget


if __name__ == "__main__":
    counts = check_geometry()
    assert counts == (0, 2023, 5833)
    check_budget()
    print("Record-changing short swaps (one, two, three roots):", counts)
