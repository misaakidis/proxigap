"""Verify §331's two-reflection plane and exact binary refinement.

Check the centered Bessel inequality at the eight-label horizon.
On a 16-label conditional slice, compare the four-cell formula and
the exponent-filtered polynomial with direct enumeration. Runtime
under a second, standard library only.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def test_plane():
    half = 4
    indices = set(range(half))
    for stationary_size in range(half + 1):
        for stationary in map(set, combinations(sorted(indices), stationary_size)):
            reflected = ({-x % half for x in stationary}, {(1 - x) % half for x in stationary})
            a = Fraction(stationary_size * (half - stationary_size), half)
            c = len(reflected[0] & reflected[1]) - Fraction(stationary_size**2, half)
            for moving_size in range(half + 1):
                mean = Fraction(stationary_size * moving_size, half)
                b = Fraction(moving_size * (half - moving_size), half)
                for moving in map(set, combinations(sorted(indices), moving_size)):
                    u, v = (len(moving & subset) - mean for subset in reflected)
                    cost = 0
                    for value, denominator in ((u + v, 2 * (a + c)), (u - v, 2 * (a - c))):
                        if denominator:
                            cost += value**2 / denominator
                        else:
                            assert value == 0
                    assert cost <= b


def polynomial(half, allowed, forced, first, second, size):
    states = Counter({(0, 0, 0, 0): 1})
    for j in sorted(allowed):
        updated = Counter() if j in forced else states.copy()
        for (chosen, z0, z1, residue), count in states.items():
            if chosen < size:
                updated[chosen + 1, z0 + int(j in first), z1 + int(j in second),
                        (residue + j) % half] += count
        states = updated
    return Counter({(z0, z1, residue): count for (chosen, z0, z1, residue), count
                    in states.items() if chosen == size})


def test_four_cells():
    half = 8
    stationary = {1, 2, 5, 7}
    first = {(2 - x) % half for x in stationary}
    second = {(5 - x) % half for x in stationary}
    cells = (first & second, first - second, second - first,
             set(range(half)) - first - second)
    allowed, forced = set(range(half)) - {3}, {1, 5}
    size = 4
    direct = Counter()
    for extra in combinations(sorted(allowed - forced), size - len(forced)):
        moving = forced | set(extra)
        direct[len(moving & first), len(moving & second), sum(moving) % half] += 1
    assert polynomial(half, allowed, forced, first, second, size) == direct

    cell_count = Counter()
    for choice0 in range(len(cells[0]) + 1):
        for choice1 in range(len(cells[1]) + 1):
            for choice2 in range(len(cells[2]) + 1):
                counts = (choice0, choice1, choice2, size - choice0 - choice1 - choice2)
                coefficient = 1
                for count, cell in zip(counts, cells):
                    mandatory = len(cell & forced)
                    optional = len(cell & (allowed - forced))
                    if not 0 <= count - mandatory <= optional:
                        coefficient = 0
                        break
                    coefficient *= comb(optional, count - mandatory)
                if coefficient:
                    cell_count[choice0 + choice1, choice0 + choice2] += coefficient
    direct_marginal = Counter()
    for (z0, z1, _), count in direct.items():
        direct_marginal[z0, z1] += count
    assert cell_count == direct_marginal

    # For an inverse-product record k=origin-E(S), with holes (A,B),
    # E(S) is congruent to -(2 sum(A)+2 sum(B)+|B|) modulo half.
    origin, target = 1, 5
    filtered = sum(count for (_, _, res), count in direct.items()
                   if (origin + 2 * sum(stationary) + 2 * res + size) % half == target)
    expected = 0
    for extra in combinations(sorted(allowed - forced), size - len(forced)):
        moving = forced | set(extra)
        exponent = sum(2 * j for j in range(half) if j not in stationary)
        exponent += sum(2 * j + 1 for j in range(half) if j not in moving)
        expected += (origin - exponent) % half == target
    assert 0 < filtered == expected < sum(direct.values())
    print(f"Forced 16-label slice: {sum(direct.values())} supports, {filtered} at the selected record")


if __name__ == "__main__":
    test_plane()
    test_four_cells()
