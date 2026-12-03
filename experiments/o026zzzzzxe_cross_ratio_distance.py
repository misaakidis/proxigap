"""Verify §337's cross-ratio closure and dyadic distance law.

Check the projective identity on 16 roots over F17, and the exact
ramified valuation in the corresponding cyclotomic ring. Count the
norm exclusions obtained from distances alone at 256 roots.
Runtime under a minute, standard library only.
"""

from collections import Counter
from itertools import combinations

from o026zzzzzn_mixed_record_involutions import PRIZE_PRIME
from o026zzzzzxd_arithmetic_mixed_barrier import candidates, collision_forms, energy


def chord_depth(half_difference):
    return 2 * (half_difference & -half_difference)


def distance_bound(coordinates):
    a, b, c, d = coordinates
    even = tuple(map(chord_depth, (a, b, a - b)))
    odd = tuple(map(chord_depth, (c, d, c - d)))
    tied = []
    exact = []
    for i, j in combinations(range(3), 2):
        first, second = even[i] + odd[j], even[j] + odd[i]
        if first == second:
            tied.append(2 + first)
        else:
            exact.append(1 + min(first, second))
    if exact:
        assert len(set(exact)) == 1 and all(bound <= exact[0] for bound in tied)
        assert even != odd
        return exact[0], True
    assert even == odd
    return max(tied), False


def exact_depth(coefficients):
    depth = 0
    assert any(coefficients)
    total = sum(coefficients)
    while total % 2 == 0:
        current = coefficients[0] - total // 2
        quotient = [current]
        for coefficient in coefficients[1:]:
            current += coefficient
            quotient.append(current)
        coefficients = quotient
        depth += 1
        total = sum(coefficients)
    return depth


def path_products(x, r, prime):
    first = (x[0] - x[2]) * (x[1] - r[0]) * (r[1] - r[2])
    second = (x[1] - x[2]) * (r[0] - r[2]) * (r[1] - x[0])
    return first % prime, second % prime


def test_horizon(terms):
    order, prime = 8, 17
    roots = [pow(3, 2 * j, prime) for j in range(order)]
    for a, b in combinations(range(1, order), 2):
        for c in range(1, order):
            for d in range(1, order):
                if c == d or ((a + c) % order == (b + d) % order == 0):
                    continue
                coordinates = a, b, c, d
                bound, forced = distance_bound(coordinates)
                for shift in range(order):
                    coefficients = [0] * order
                    for offset, group in enumerate(terms, 1):
                        for row, sign in group:
                            exponent = offset * (1 + 2 * shift)
                            exponent += 2 * sum(i * j for i, j in zip(row, coordinates))
                            coefficients[exponent % order] += sign * (-1)**(exponent // order)
                    depth = exact_depth(coefficients)
                    assert depth == bound if forced else depth >= bound

                    scale = 3 * roots[shift] % prime
                    x = (1, roots[a], roots[b])
                    r = (scale, scale * roots[c] % prime, scale * roots[d] % prime)
                    first, second = path_products(x, r, prime)
                    s0, s1, s2 = (x[i] + r[i] for i in range(3))
                    p0, p1, p2 = (x[i] * r[i] for i in range(3))
                    determinant = (s1 - s0) * (p2 - p0) - (s2 - s0) * (p1 - p0)
                    assert (first + second - determinant) % prime == 0
                    inv_x = [pow(u, -1, prime) for u in x]
                    inv_r = [pow(u, -1, prime) for u in r]
                    reciprocal, other = path_products(inv_x, inv_r, prime)
                    assert (reciprocal * second - first * other) % prime == 0


def test_prize(relations):
    matched = 0
    excluded = Counter()
    for coordinates in candidates(128, relations):
        trace_energy = energy(coordinates, 128, relations)
        if trace_energy <= 16:
            continue
        bound, forced = distance_bound(coordinates)
        matched += not forced
        if trace_energy**64 < PRIZE_PRIME << max(4, bound):
            excluded[trace_energy] += 1
    assert matched == 22881
    assert excluded == {20: 17496, 24: 7308, 28: 48, 32: 189, 40: 6}
    print(f"Dyadic distances exclude {sum(excluded.values()):,} above-energy triples")


if __name__ == "__main__":
    terms, relations = collision_forms()
    test_horizon(terms)
    test_prize(relations)
