"""Section 368. Check the weighted reflection specialization bound.

Checks paired collision bounds and weighted energy on small polygons,
and verifies the prize-field fraction by exact integer arithmetic.
Runs in under a second.
"""

from collections import Counter, defaultdict
from itertools import combinations
from math import comb, prod

from o026zzzzzzxu_real_dipoles import R
from o026zzzzzy03_projection_and_reflection_swaps import P, subgroup


def toy(index):
    domain = subgroup(16)
    c = domain[index]
    sectors = defaultdict(dict)
    for roots in combinations(domain, 6):
        reflected = {c * pow(x, -1, P) % P for x in roots}
        divisor = tuple(int(x in roots) - int(x in reflected) for x in domain)
        sector = sectors[prod(roots) % P]
        if divisor not in sector:
            sector[divisor] = (roots, 0)
        representative, weight = sector[divisor]
        sector[divisor] = (representative, weight + 1)

    sector = max(sectors.values(), key=len)
    poles = [
        (a, b) for a in range(1, P)
        if a not in domain and a < (b := c * pow(a, -1, P) % P)
    ]
    evaluations = {
        divisor: [
            prod(a - x for x in roots) * pow(prod(b - x for x in roots) % P, -1, P) % P
            for a, b in poles
        ]
        for divisor, (roots, _) in sector.items()
    }
    observed = budget = 0
    hit_distances = Counter()
    for a, b in combinations(sector, 2):
        h = sum(max(x - y, 0) for x, y in zip(a, b))
        cap = max(0, (h - 2) // 2)
        collisions = sum(x == y for x, y in zip(evaluations[a], evaluations[b]))
        assert collisions <= cap
        if collisions:
            hit_distances[h] += 1
        pair_weight = 2 * sector[a][1] * sector[b][1]
        observed += pair_weight * collisions
        budget += pair_weight * cap

    diagonal = sum(weight**2 for _, weight in sector.values())
    excess = 0
    for i in range(len(poles)):
        multiplicities = Counter()
        for divisor, (_, weight) in sector.items():
            multiplicities[evaluations[divisor][i]] += weight
        excess += sum(count**2 for count in multiplicities.values()) - diagonal
    assert excess == observed <= budget
    return len(sector), len(poles), min(hit_distances)


def check():
    assert toy(1) == (191, 39, 6)
    assert toy(2) == (238, 40, 4)

    supports = comb(256, 131)
    per_product = supports // 132
    budget = R // 2**128
    largest_component = comb(127, 65)
    poles = (R - 259) // 2
    scale = poles * budget * (budget - largest_component)
    one_class = 124 * per_product**2
    all_classes = 124 * per_product * supports
    assert 2500 * one_class < scale
    assert 100 * all_classes < 5 * scale
    print(f"Prize bound: exceptional fractions <= {one_class / scale:.7f} and {all_classes / scale:.7f}")


if __name__ == "__main__":
    check()
