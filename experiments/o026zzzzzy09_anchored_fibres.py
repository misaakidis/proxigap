"""Section 373. Check auxiliary colours and the anchored fibre count.

Checks the distance construction at a small horizon and the prize size
by integers. Checks an anchored full-fibre fixture over F_97.
Runs in under a second.
"""

from collections import defaultdict
from itertools import combinations
from math import comb

from o026zzzzzzxu_real_dipoles import R
from o026zzzzzy02_locator_projection import locator
from o026zzzzzy03_projection_and_reflection_swaps import P, subgroup


def check_colours():
    n, t, auxiliary = 8, 5, 17
    for d in (2, 3):
        classes = defaultdict(list)
        for indices in combinations(range(n), t):
            coefficients = locator([pow(2, i, auxiliary) for i in indices], auxiliary)
            classes[sum(indices) % n, tuple(coefficients[-d:-1])].append(set(indices))
        assert all(len(u - v) > d for family in classes.values() for u, v in combinations(family, 2))
    assert comb(256, 131) // (256 * 257**14) > R // 2**128


def check_anchored():
    domain = subgroup(32)
    labels = sorted({pow(x, 4, P) for x in domain})
    fibres = {y: [x for x in domain if pow(x, 4, P) == y] for y in labels}
    core = [x for y in labels[:3] for x in fibres[y]]
    free = labels[3:]
    assert len(core) == 16 - 4 and len(free) == 5
    maps = dict(zip(free, [(0, 0), (0, 0), (0, 0), (-7, 1), (-11, 1)]))
    witnesses = []
    for labels_u in combinations(free, 4):
        directions = {maps[y][1] for y in labels_u}
        for gamma in range(P):
            values = {(maps[y][0] + gamma * maps[y][1]) % P for y in labels_u}
            if len(values) == 1 and len(directions) > 1:
                witnesses.append(gamma)
    assert sorted(witnesses) == [7, 11]
    assert comb(129, 2) // 3 == 2752


if __name__ == "__main__":
    check_colours()
    check_anchored()
    print("Auxiliary colour packing verified. The anchored fixture has challenges 7 and 11.")
