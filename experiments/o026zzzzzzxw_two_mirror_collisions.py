"""Section 354. Check the exceptional fixed sums for two moving mirror pairs.

Direct syndrome contractions at N=32 and at the BLS12-381 scalar prime
check the collision equation, including collisions in the smaller field.
Runtime is under thirty seconds.
"""

from collections import Counter
from itertools import combinations, product
from math import comb, prod
from random import Random

import o026gb_mixed_stratum as mixed
from o026zzzzzzxu_real_dipoles import N, R


def options(line, available):
    result = []
    for i, j in combinations(available, 2):
        for a, b in product(range(2), repeat=2):
            first = line.orbs[i][2 * a:2 * a + 2]
            second = line.orbs[j][2 * b:2 * b + 2]
            d1 = sum(pow(line.pt[x], -1, line.q) for x in first) % line.q
            d2 = sum(pow(line.pt[x], -1, line.q) for x in second) % line.q
            result.append((first + second, (d1 + d2) % line.q, d1 * d2 % line.q))
    return result


def exceptions(records, field):
    result = Counter()
    for (_, s1, p1), (_, s2, p2) in combinations(records, 2):
        if p1 == p2:
            assert s1 != s2
            continue
        j = (p2 * s1 - p1 * s2) * pow((p1 - p2) % field, -1, field) % field
        if (j + s1) % field and (j + s2) % field:
            result[j] += 1
    return result


def compare(line, t, errors, records, expected):
    roots = [1] + [line.pt[i] for i in errors]
    j = sum(pow(x, -1, line.q) for x in roots) % line.q
    p0 = -pow(line.pt[1], line.n // 4 - 1, line.q) % line.q
    c = t * line.pt[1] ** 2 * prod(t - x for x in roots) * pow(p0, -1, line.q) % line.q
    counts = Counter()
    dead = 0
    for pair, s, p in records:
        gamma = line.gamma(errors + pair)
        if (j + s) % line.q == 0:
            assert gamma is None
            dead += 1
            continue
        assert gamma == c * p * pow((j + s) % line.q, -1, line.q) % line.q
        counts[gamma] += 1
    assert sum(comb(count, 2) for count in counts.values()) == expected[j]
    return len(counts), dead, expected[j]


def check():
    toy = mixed.Line(32, 16, 193)
    t_toy = next(x for x in range(193) if x * x % 193 == toy.pt[1])
    records = options(toy, range(4, 8))
    expected = exceptions(records, toy.q)
    toy_result = [
        compare(toy, t_toy, toy.build([17], [1, 2], sheets, [], [], [3]), records, expected)
        for sheets in product(range(2), repeat=2)
    ]
    assert toy_result[1] == (21, 1, 2)
    print("N=32 (challenges, dead options, colliding pairs):", toy_result)

    t = mixed.W.order_n_elt(2 * N, R)
    zeta = t * t % R
    line = mixed.Line(N, N // 2, R)
    line.pt = [pow(zeta, i, R) for i in range(N)]
    line.su, line.sw = mixed.W.reduce_line(mixed.line_for(N, N // 2), zeta, R)
    rng = Random(354)
    for _ in range(500):
        order = rng.sample(range(1, N // 4), N // 4 - 1)
        mirror, anti, full, available = order[:24], order[24:28], order[28:44], order[44:]
        patterns = mixed.pin_patterns(N, anti, 0)
        if patterns:
            break
    else:
        raise AssertionError("No pinned prize fixture")
    records = options(line, available)
    assert len(records) == 684
    errors = line.build([N // 2 + 1], mirror, [0] * len(mirror), anti, patterns[0], full)
    core_dipoles = [
        sum(pow(line.pt[x], -1, R) for x in line.orbs[i][:2]) % R
        for i in mirror
    ]
    start = sum(pow(line.pt[x], -1, R) for x in [1, N // 2 + 1]) % R
    sums = {start}
    for d in core_dipoles[:12]:
        sums = {(j + sign * d) % R for j in sums for sign in (1, -1)}
    sums = {(j + sum(core_dipoles[12:])) % R for j in sums}
    expected = exceptions(records, R)
    assert len(sums) == 4096 and not sums.intersection(expected)
    assert compare(line, t, errors, records, expected) == (684, 0, 0)
    collision_bound = comb(684, 2) - 38 * comb(36, 2) - 684 // 2
    assert collision_bound == 209304 and 80 * collision_bound < 2**24
    print("BLS12-381: 684 options, 4096 fixed sums checked, zero colliding pairs")


if __name__ == "__main__":
    check()
