"""The nearest neighbours already meet the link bound, and every intersection size occurs.

[P] In the Johnson scheme, two sets at distance a from a third meet in at least
    k - 2a points, so their distance is at most 2a. That is the triangle
    inequality of the scheme, and the Eberlein transform is built from it.
[T] On J(128, 61) at distance at least 3, the Delsarte optimum is positive at
    every distance 3 through 61. The number at distance 3 equals the Johnson
    link bound T(3, 61, 3, 67, 6) = 449570. Every other distance lies under
    its link bound.
[T] Five 6-subsets of a 16-set, spanning an affine flat of dimension 4 and
    meeting in at most 3 points, use every intersection size 0, 1, 2, 3.

Runtime about a second.
The prize is not proved.
"""

import math
from fractions import Fraction
from functools import lru_cache

C = math.comb


def locator(points):
    coeff = [1]
    for root in points:
        coeff = [0] + coeff
        for index in range(len(coeff) - 1):
            coeff[index] -= root * coeff[index + 1]
    return coeff


def rank(rows, prime):
    matrix = [[value % prime for value in row] for row in rows]
    width = len(matrix[0])
    rk = 0
    for col in range(width):
        pivot = next((i for i in range(rk, len(matrix)) if matrix[i][col] % prime), None)
        if pivot is None:
            continue
        matrix[rk], matrix[pivot] = matrix[pivot], matrix[rk]
        inverse = pow(matrix[rk][col], -1, prime)
        matrix[rk] = [value * inverse % prime for value in matrix[rk]]
        for i in range(len(matrix)):
            if i != rk and matrix[i][col] % prime:
                factor = matrix[i][col]
                matrix[i] = [(matrix[i][j] - factor * matrix[rk][j]) % prime for j in range(width)]
        rk += 1
    return rk


def check_all_sizes():
    prime = 10007
    members = [
        (1, 2, 4, 10, 12, 15),
        (5, 7, 8, 10, 13, 15),
        (0, 1, 6, 8, 11, 13),
        (2, 3, 5, 8, 9, 13),
        (0, 5, 7, 9, 11, 13),
    ]
    sizes = set()
    for i, left in enumerate(members):
        for right in members[i + 1 :]:
            sizes.add(len(set(left) & set(right)))
    if sizes != {0, 1, 2, 3}:
        raise AssertionError(sizes)
    locs = [locator(member) for member in members]
    diffs = [[(a - b) % prime for a, b in zip(loc, locs[0])] for loc in locs[1:]]
    if rank(diffs, prime) != 4:
        raise AssertionError(rank(diffs, prime))


@lru_cache(None)
def johnson_constant_weight(length, distance, weight):
    if weight < 0 or length < weight:
        return 0
    if weight == 0 or 2 * weight < distance:
        return 1
    if distance <= 0:
        return C(length, weight)
    half = distance // 2
    acc = (length - weight + half) // half
    for den in range(half + 1, weight + 1):
        num = (length - weight + half) + (den - half)
        acc = (num * acc) // den
    return max(acc, 1)


@lru_cache(None)
def link_bound(weight_in, length_in, weight_out, length_out, distance):
    if min(weight_in, weight_out) < 0 or weight_in > length_in or weight_out > length_out:
        return 0
    if 2 * (weight_in + weight_out) < distance:
        return 1
    if weight_in == 0:
        return johnson_constant_weight(length_out, distance, weight_out)
    if weight_out == 0:
        return johnson_constant_weight(length_in, distance, weight_in)
    if distance <= 2:
        return C(length_in, weight_in) * C(length_out, weight_out)
    inward = (length_in * link_bound(weight_in - 1, length_in - 1, weight_out, length_out, distance)) // weight_in
    outward = (length_out * link_bound(weight_in, length_in, weight_out - 1, length_out - 1, distance)) // weight_out
    return min(inward, outward)


def eberlein(degree, order, weight, length):
    return sum(
        (-1) ** s * C(order, s) * C(weight - order, degree - s) * C(length - weight - order, degree - s)
        for s in range(degree + 1)
    )


def delsarte_distribution(length, weight, minimum):
    val = [C(weight, degree) * C(length - weight, degree) for degree in range(weight + 1)]
    distances = list(range(minimum, weight + 1))
    rows = []
    for slack, order in enumerate(range(1, weight + 1)):
        row = [-Fraction(eberlein(distance, order, weight, length), val[distance]) for distance in distances]
        row += [Fraction(int(index == slack)) for index in range(weight)] + [Fraction(1)]
        rows.append(row)
    objective = [Fraction(-1)] * len(distances) + [Fraction(0)] * (weight + 1)
    basis = [len(distances) + index for index in range(weight)]
    while True:
        enter = next((col for col in range(len(distances) + weight) if objective[col] < 0), None)
        if enter is None:
            break
        candidates = [(rows[row][-1] / rows[row][enter], row) for row in range(weight) if rows[row][enter] > 0]
        _, pivot = min(candidates)
        scale = rows[pivot][enter]
        rows[pivot] = [value / scale for value in rows[pivot]]
        for row in range(weight):
            if row != pivot and rows[row][enter]:
                factor = rows[row][enter]
                rows[row] = [value - factor * other for value, other in zip(rows[row], rows[pivot])]
        factor = objective[enter]
        objective = [value - factor * other for value, other in zip(objective, rows[pivot])]
        basis[pivot] = enter
    distribution = {distance: Fraction(0) for distance in distances}
    for row, column in enumerate(basis):
        if column < len(distances):
            distribution[distances[column]] = rows[row][-1]
    return distribution


def check_link():
    distribution = delsarte_distribution(128, 61, 3)
    if any(distribution[distance] <= 0 for distance in range(3, 62)):
        raise AssertionError("a distance is empty")
    bound = 1 + sum(distribution.values())
    if round(float(Fraction(C(128, 59), bound)), 1) != 3188.8:
        raise AssertionError(float(Fraction(C(128, 59), bound)))
    if distribution[3] != 449570:
        raise AssertionError(distribution[3])
    if link_bound(3, 61, 3, 67, 6) != 449570:
        raise AssertionError(link_bound(3, 61, 3, 67, 6))
    for distance, value in distribution.items():
        if link_bound(distance, 61, distance, 67, 6) < value:
            raise AssertionError(distance)


def main():
    check_all_sizes()
    check_link()
    print("johnson link ok")


if __name__ == "__main__":
    main()
