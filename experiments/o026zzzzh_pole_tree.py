"""Poles, the fold tree, and the lines that meet equal chords.

Two adjacent chords of one angle have poles whose midpoint is the shared
vertex of the circle. The pole of the skip chord, the child in the fold
tree, lies on the same ray. The ray meets the line at infinity exactly when
the child chord is a diameter.

In the moment space the same path is straight in every codimension. The
three points nu(a) + nu(rho a), nu(rho a) + nu(rho^2 a) and
nu(rho^2 a) - nu(a) satisfy the third equals the second minus the first.
The first two points lie on chords of ratio rho. The third lies on the
chord of ratio rho^2. When rho^3 = 1 that child chord is the third side of
the same triangle, and the line meets three chords of one ring in every
codimension. When rho^2 = -1 the child chord is a diameter.

From codimension 6 a line meets an interior point of at most two chords of
one ratio, unless that ratio has order 3. On mu_8 over F_17 the maxima are
4, 3, 2 at codimensions 4, 5, 6 for every non-antipodal step, and 4, 4, 2
for the antipodal step. The prize circle has only 2-power ratios, so the
order-3 line does not occur there.

[P] The midpoint of the two parent poles is the middle vertex, and the
    child pole is that vertex divided by the cosine of the angle.
[P] The signed side-sums are collinear in every codimension.
[P] For codimension at least 6 and ratio not of order 3, a line meets at
    most two chords of that ratio in an interior point.
[T] The F_17 maxima and the equilateral line over F_7 and F_13.

Runtime about three seconds.
The prize is not proved.
"""

from fractions import Fraction


def moment(value, codim, prime):
    coordinates = [1]
    for _ in range(codim - 1):
        coordinates.append(coordinates[-1] * value % prime)
    return coordinates


def rank(vectors, prime):
    matrix = [[entry % prime for entry in row] for row in vectors]
    row_count = len(matrix)
    column_count = len(matrix[0])
    found = 0
    for column in range(column_count):
        pivot = None
        for row in range(found, row_count):
            if matrix[row][column] % prime:
                pivot = row
                break
        if pivot is None:
            continue
        matrix[found], matrix[pivot] = matrix[pivot], matrix[found]
        inverse = pow(matrix[found][column], prime - 2, prime)
        for row in range(row_count):
            if row == found or matrix[row][column] % prime == 0:
                continue
            factor = matrix[row][column] * inverse % prime
            for index in range(column, column_count):
                matrix[row][index] = (matrix[row][index] - factor * matrix[found][index]) % prime
        found += 1
        if found == row_count:
            break
    return found


def interior(point, left, right, prime):
    codim = len(point)
    left_moment = moment(left, codim, prime)
    right_moment = moment(right, codim, prime)
    for left_weight in range(1, prime):
        for right_weight in range(1, prime):
            if all(
                (left_weight * left_moment[index] + right_weight * right_moment[index] - point[index]) % prime == 0
                for index in range(codim)
            ):
                return True
    return False


def meets_interior(start, direction, left, right, prime):
    codim = len(start)
    left_moment = moment(left, codim, prime)
    right_moment = moment(right, codim, prime)
    columns = [start, direction, left_moment, right_moment]
    matrix = [[columns[vector][index] % prime for vector in range(4)] for index in range(codim)]
    found = 0
    pivots = []
    for column in range(4):
        pivot = None
        for row in range(found, codim):
            if matrix[row][column] % prime:
                pivot = row
                break
        if pivot is None:
            continue
        matrix[found], matrix[pivot] = matrix[pivot], matrix[found]
        inverse = pow(matrix[found][column], prime - 2, prime)
        for row in range(codim):
            if row == found or matrix[row][column] % prime == 0:
                continue
            factor = matrix[row][column] * inverse % prime
            for index in range(4):
                matrix[row][index] = (matrix[row][index] - factor * matrix[found][index]) % prime
        pivots.append(column)
        found += 1
    for free in [column for column in range(4) if column not in pivots]:
        weights = [0, 0, 0, 0]
        weights[free] = 1
        for row, column in enumerate(pivots):
            weights[column] = (-matrix[row][free] * pow(matrix[row][column], prime - 2, prime)) % prime
        if (weights[0] or weights[1]) and weights[2] and weights[3]:
            return True
    return False


def pole_ray():
    # Right angle: the child chord is the diameter, and its pole is at infinity.
    origin = (Fraction(1), Fraction(0))
    middle = (Fraction(0), Fraction(1))
    far = (Fraction(-1), Fraction(0))
    parent = _poles(origin, middle, far)
    assert parent[0] == middle
    assert parent[1] == 0

    # 3-4-5 angle: the child pole is the middle vertex divided by the cosine.
    cosine = Fraction(3, 5)
    sine = Fraction(4, 5)
    middle = (cosine, sine)
    far = (2 * cosine * cosine - 1, 2 * sine * cosine)
    parent = _poles(origin, middle, far)
    assert parent[0] == middle
    assert parent[2] == tuple(coordinate / cosine for coordinate in middle)


def _poles(origin, middle, far):
    def pole(left, right):
        dot = left[0] * right[0] + left[1] * right[1]
        scale = 1 + dot
        if scale == 0:
            return None
        return tuple((left[index] + right[index]) / scale for index in range(2))

    first = pole(origin, middle)
    second = pole(middle, far)
    midpoint = tuple((first[index] + second[index]) / 2 for index in range(2))
    child_dot = origin[0] * far[0] + origin[1] * far[1]
    child = pole(origin, far)
    return midpoint, 1 + child_dot, child


def connector(prime, ratio, root, codim):
    child = ratio * ratio % prime
    first = [
        (moment(root, codim, prime)[index] + moment(root * ratio % prime, codim, prime)[index]) % prime
        for index in range(codim)
    ]
    second = [
        (moment(root * ratio % prime, codim, prime)[index] + moment(root * child % prime, codim, prime)[index]) % prime
        for index in range(codim)
    ]
    third = [
        (moment(root * child % prime, codim, prime)[index] - moment(root, codim, prime)[index]) % prime
        for index in range(codim)
    ]
    assert all((second[index] - first[index] - third[index]) % prime == 0 for index in range(codim))
    assert rank([first, second, third], prime) == 2
    assert interior(first, root, root * ratio % prime, prime)
    assert interior(second, root * ratio % prime, root * child % prime, prime)
    assert interior(third, root, root * child % prime, prime)
    return first, second


def equilateral():
    for prime, ratio, other in ((7, 2, 3), (13, 3, 2)):
        assert pow(ratio, 3, prime) == 1 and ratio != 1
        for codim in (4, 6, 12, 20):
            first, second = connector(prime, ratio, 1, codim)
            for step in range(3):
                left = other * pow(ratio, step, prime) % prime
                right = other * ratio % prime * pow(ratio, step, prime) % prime
                assert not meets_interior(first, second, left, right, prime)


def chords(generator, order, step, prime):
    seen = set()
    pairs = []
    for index in range(order):
        left = pow(generator, index, prime)
        right = pow(generator, (index + step) % order, prime)
        key = frozenset((left, right))
        if left == right or key in seen:
            continue
        seen.add(key)
        pairs.append((left, right))
    return pairs


def maximum(prime, order, step, codim):
    pairs = chords(2, order, step, prime)
    clouds = []
    for left, right in pairs:
        left_moment = moment(left, codim, prime)
        right_moment = moment(right, codim, prime)
        clouds.append(
            [
                [(left_moment[index] + scale * right_moment[index]) % prime for index in range(codim)]
                for scale in range(1, prime)
            ]
        )
    best = 1
    for left_index in range(len(pairs)):
        for right_index in range(left_index + 1, len(pairs)):
            for start in clouds[left_index]:
                for direction in clouds[right_index]:
                    hits = 2
                    for other, (left, right) in enumerate(pairs):
                        if other in (left_index, right_index):
                            continue
                        if meets_interior(start, direction, left, right, prime):
                            hits += 1
                    if hits > best:
                        best = hits
    return best


def dyadic_cap():
    # mu_8 over F_17. Steps 1, 2, 3 are non-antipodal; step 4 is antipodal.
    expected = {
        1: {4: 4, 5: 3, 6: 2},
        2: {4: 4, 5: 3, 6: 2},
        3: {4: 4, 5: 3, 6: 2},
        4: {4: 4, 5: 4, 6: 2},
    }
    for step, row in expected.items():
        for codim, bound in row.items():
            assert maximum(17, 8, step, codim) == bound
    # The connector of an order-8 ratio meets no third parent chord.
    for codim in (6, 12):
        first, second = connector(17, 2, 1, 6 if codim == 6 else codim)
        extras = 0
        for left, right in chords(2, 8, 1, 17):
            if frozenset((left, right)) in (frozenset((1, 2)), frozenset((2, 4))):
                continue
            if meets_interior(first, second, left, right, 17):
                extras += 1
        assert extras == 0


def main():
    pole_ray()
    equilateral()
    dyadic_cap()
    print("o026zzzzh ok")
    print("from codimension 6 a 2-power ring contributes at most two chords")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
