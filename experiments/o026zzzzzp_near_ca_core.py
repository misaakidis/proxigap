"""The core of a near-CA family, and the fibres of an affine line.

[P] A monic family f + t g of degree d splits into members whose roots outside the
    common core are pairwise disjoint. The core has size c <= d - 3 when two members
    meet in at most d - 3 points, so the number of members is at most (n - d + 3) // 3.
[P] If the members span the whole annihilator of a non-degenerate pencil, dimension
    d - 1 inside polynomials of degree at most d, the common core has size at most 1.
    Non-degenerate means the annihilator contains no full vanishing space of a set of
    size at most d - 2.
[P] The members through one label whose direction does not vanish there are a split
    family of degree d - 1 and affine dimension one less.
[T] Over F_17 a pencil of cubics has five disjoint split members on a 17-set, so a
    uniform cap of m + 2 fails at m = 2. Four quartics on twelve labels span an affine
    plane, with empty core and pairwise intersections of size at most 1; the three
    members through 0 become an affine line of cubics.
[T] At the prize (n, d) = (128, 61) an affine line contributes at most
    23 * C(61, 2) / C(128, 59) < 10^{-30} to the double share.

Runtime under a second.
The prize is not proved.
"""

from math import comb


def locator(points):
    coeff = [1]
    for root in points:
        coeff = [0] + coeff
        for i in range(len(coeff) - 1):
            coeff[i] -= root * coeff[i + 1]
    return coeff


def rank(rows, prime):
    matrix = [[x % prime for x in row] for row in rows]
    if not matrix:
        return 0
    width = len(matrix[0])
    rk = 0
    for col in range(width):
        pivot = next((i for i in range(rk, len(matrix)) if matrix[i][col] % prime), None)
        if pivot is None:
            continue
        matrix[rk], matrix[pivot] = matrix[pivot], matrix[rk]
        inverse = pow(matrix[rk][col], -1, prime)
        matrix[rk] = [x * inverse % prime for x in matrix[rk]]
        for i in range(len(matrix)):
            if i != rk and matrix[i][col] % prime:
                factor = matrix[i][col]
                matrix[i] = [(matrix[i][j] - factor * matrix[rk][j]) % prime for j in range(width)]
        rk += 1
    return rk


def check_line_bound():
    # (n - c) / (d - c) is largest at the largest legal core c = d - 3.
    for n, d in ((17, 3), (12, 4), (16, 5), (128, 61)):
        cap = (n - d + 3) // 3
        for c in range(0, d - 2):
            assert (n - c) // (d - c) <= cap


def check_cubic_pencil():
    prime = 17
    # Y^3 + (a2 + t b2) Y^2 + (a1 + t b1) Y + (a0 + t b0), coefficients low to high.
    low = [1, 2, 11]
    direction = [1, 7, 7]
    fibres = {}
    for label in range(prime):
        direction_value = (direction[0] + direction[1] * label + direction[2] * label * label) % prime
        if direction_value == 0:
            continue
        fixed = (pow(label, 3, prime) + low[0] + low[1] * label + low[2] * label * label) % prime
        slope = (-fixed * pow(direction_value, -1, prime)) % prime
        fibres.setdefault(slope, []).append(label)
    members = [tuple(sorted(roots)) for roots in fibres.values() if len(roots) == 3]
    assert len(members) == 5
    assert set(members) == {
        (0, 1, 12),
        (2, 9, 11),
        (4, 15, 16),
        (5, 7, 14),
        (6, 8, 10),
    }
    covered = [label for roots in members for label in roots]
    assert len(covered) == len(set(covered)) == 15
    # Affine line: three monic locators, two differences, rank 1.
    locs = [locator(roots) for roots in members[:3]]
    diffs = [[(a - b) % prime for a, b in zip(loc, locs[0])] for loc in locs[1:]]
    assert rank(diffs, prime) == 1
    # Five members is more than m + 2 = 4, and the core is empty, so the pencil is non-degenerate.
    assert set.intersection(*(set(roots) for roots in members)) == set()


def check_quartic_plane():
    prime = 10007
    members = [(0, 5, 6, 7), (0, 1, 3, 8), (2, 3, 7, 11), (0, 4, 9, 11)]
    for i, left in enumerate(members):
        for right in members[i + 1 :]:
            assert len(set(left) & set(right)) <= 1
    assert set.intersection(*(set(roots) for roots in members)) == set()
    locs = [locator(roots) for roots in members]
    diffs = [[(a - b) % prime for a, b in zip(loc, locs[0])] for loc in locs[1:]]
    assert rank(diffs, prime) == 2
    # Span of the four monic locators: affine dimension 2 gives vector dimension 3 = d - 1.
    assert rank(locs, prime) == 3
    through_zero = [tuple(root for root in roots if root) for roots in members if 0 in roots]
    assert len(through_zero) == 3
    quotients = [locator(roots) for roots in through_zero]
    qdiffs = [[(a - b) % prime for a, b in zip(loc, quotients[0])] for loc in quotients[1:]]
    assert rank(qdiffs, prime) == 1
    covered = [label for roots in through_zero for label in roots]
    assert len(covered) == len(set(covered)) == 9


def check_prize_share():
    members = (128 - 61 + 3) // 3
    assert members == 23
    numerator = members * comb(61, 2)
    denominator = comb(128, 59)
    assert numerator * 10**30 < denominator


def main():
    check_line_bound()
    check_cubic_pencil()
    check_quartic_plane()
    check_prize_share()
    print("near-CA core ok")


if __name__ == "__main__":
    main()
