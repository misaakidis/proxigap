"""Section 370. Check the folded locator matrix and its local exponents.

Tests determinants, all determinantal ideals at fibre labels, and the
evaluation lines on mu_16 over F_97. Runs in under a second.
"""

from itertools import combinations, permutations
from math import comb
from random import Random

from o026zzzzzy02_locator_projection import evaluate, locator
from o026zzzzzy03_projection_and_reflection_swaps import P, subgroup


def multiplication_matrix(coeffs, degree):
    width = (len(coeffs) + degree - 2) // degree + 1
    matrix = [[[0] * width for _ in range(degree)] for _ in range(degree)]
    for col in range(degree):
        for j, coeff in enumerate(coeffs):
            power, row = divmod(j + col, degree)
            matrix[row][col][power] = coeff
    return matrix


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] = (result[i + j] + x * y) % P
    return result


def determinant(matrix):
    size = len(matrix)
    result = [0] * (1 + size * (len(matrix[0][0]) - 1))
    for cols in permutations(range(size)):
        inversions = sum(cols[i] > cols[j] for i, j in combinations(range(size), 2))
        term = [(-1) ** inversions]
        for row, col in enumerate(cols):
            term = multiply(term, matrix[row][col])
        result = [(x + y) % P for x, y in zip(result, term)]
    return result


def order_at(coeffs, y):
    for j in range(len(coeffs)):
        if sum(c * comb(i, j) * pow(y, i - j, P) for i, c in enumerate(coeffs) if i >= j) % P:
            return j
    return len(coeffs)


def check_support(domain, support, degree):
    matrix = multiplication_matrix(locator(support, P), degree)
    labels = {pow(x, degree, P) for x in domain}
    image = [pow(x, degree, P) for x in support]
    norm = locator(image, P)
    expected = [(-1) ** ((degree - 1) * len(support)) * c % P for c in norm]
    det = determinant(matrix)
    assert det[:len(expected)] == expected and not any(det[len(expected):])

    for size in range(1, degree + 1):
        subsets = tuple(combinations(range(degree), size))
        minors = [
            determinant([[matrix[i][j] for j in cols] for i in rows])
            for rows in subsets for cols in subsets
        ]
        for y in labels:
            assert min(order_at(f, y) for f in minors) == max(0, size - degree + image.count(y))

    for x in domain:
        y = pow(x, degree, P)
        row = [
            sum(pow(x, i, P) * evaluate(matrix[i][j], y, P) for i in range(degree)) % P
            for j in range(degree)
        ]
        assert (not any(row)) == (x in support)


def check():
    domain = subgroup(16)
    rng = Random(370)
    for degree in (2, 4):
        labels = sorted({pow(x, degree, P) for x in domain})
        fibres = [[x for x in domain if pow(x, degree, P) == label] for label in labels]
        support = fibres[0] + fibres[1][:-1] + fibres[2][:1]
        check_support(domain, support, degree)
        for size in (1, 5, 8, 13, 16):
            check_support(domain, rng.sample(domain, size), degree)

        for k in range(1, 16):
            for t in range(k, 17):
                twists = [(k - 1 - t - j) // degree for j in range(degree)]
                assert sum(max(0, -d - 1) for d in twists) == t - k
    print("12 support matrices checked, with every local minor ideal and evaluation line.")


if __name__ == "__main__":
    check()
