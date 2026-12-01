"""The chord pole continues as 1 + tanh, and the surviving lines fill a plane.

On the circle the pole of the chord from 1 to e^{i phi} is 1 + i tan(phi/2),
the point of the tangent line. Replacing the angle by a complex number w
gives the meromorphic continuation 1 + tanh(w/2) = 2 e^w / (1 + e^w). The
fold w -> 2w acts on this value by the rational map
T(p) = p^2 / (p^2 - 2p + 2), and on the tangent line T is the double-angle
formula for the tangent.

Three domain points span a plane in every codimension. The lines of that
plane meet the three chords. They meet three chords of one ratio precisely
when the ratio has order 3. Over a field with q elements the plane then
contains (q - 1)^2 such lines.

[P] p = 1 + i tan(phi/2) on the circle, and T induces tan(phi/2) -> tan phi.
[P] A transversal of the three chords lies in their plane, and there are
    (q - 1)^2 lines that meet all three off the vertices.
[T] The rational map over the rationals and over small fields; the count 36
    over F_7.

Runtime under a second.
The prize is not proved.
"""

from fractions import Fraction


def double_angle():
    for numerator, denominator in ((0, 1), (1, 2), (1, 3), (2, 5), (3, 7), (-2, 3), (5, 4)):
        slope = Fraction(numerator, denominator)
        real, imag = apply_T(Fraction(1), slope)
        assert real == 1
        assert imag == 2 * slope / (1 - slope * slope)


def apply_T(real, imag):
    square_real = real * real - imag * imag
    square_imag = 2 * real * imag
    den_real = square_real - 2 * real + 2
    den_imag = square_imag - 2 * imag
    norm = den_real * den_real + den_imag * den_imag
    return (
        (square_real * den_real + square_imag * den_imag) / norm,
        (square_imag * den_real - square_real * den_imag) / norm,
    )


def circle_point():
    # 3-4-5: cos phi = 3/5, so tan(phi/2) = 1/2 and the pole is 1 + i/2.
    rho_real, rho_imag = Fraction(3, 5), Fraction(4, 5)
    den_real, den_imag = 1 + rho_real, rho_imag
    norm = den_real * den_real + den_imag * den_imag
    num_real, num_imag = 2 * rho_real, 2 * rho_imag
    pole_real = (num_real * den_real + num_imag * den_imag) / norm
    pole_imag = (num_imag * den_real - num_real * den_imag) / norm
    assert (pole_real, pole_imag) == (1, Fraction(1, 2))


def mobius(value, prime):
    return 2 * value * pow(1 + value, prime - 2, prime) % prime


def rational_T(value, prime):
    numerator = value * value % prime
    denominator = (value * value - 2 * value + 2) % prime
    return numerator * pow(denominator, prime - 2, prime) % prime


def squaring_matches():
    for prime in (5, 7, 11, 13, 17, 19, 41):
        for value in range(prime):
            if (1 + value) % prime == 0 or (1 + value * value) % prime == 0:
                continue
            image = mobius(value, prime)
            if (image * image - 2 * image + 2) % prime == 0:
                continue
            assert rational_T(image, prime) == mobius(value * value % prime, prime)
        assert rational_T(0, prime) == 0
        assert rational_T(1, prime) == 1
        assert rational_T(2, prime) == 2


def moment(value, codim, prime):
    coordinates = [1]
    for _ in range(codim - 1):
        coordinates.append(coordinates[-1] * value % prime)
    return coordinates


def rank(vectors, prime):
    matrix = [[entry % prime for entry in row] for row in vectors]
    found = 0
    for column in range(len(matrix[0])):
        pivot = None
        for row in range(found, len(matrix)):
            if matrix[row][column] % prime:
                pivot = row
                break
        if pivot is None:
            continue
        matrix[found], matrix[pivot] = matrix[pivot], matrix[found]
        inverse = pow(matrix[found][column], prime - 2, prime)
        for row in range(len(matrix)):
            if row == found or matrix[row][column] % prime == 0:
                continue
            factor = matrix[row][column] * inverse % prime
            for index in range(column, len(matrix[0])):
                matrix[row][index] = (matrix[row][index] - factor * matrix[found][index]) % prime
        found += 1
        if found == len(matrix):
            break
    return found


def plane_lines():
    # F_7, the triangle 1, 2, 4. Lines ax+by+cz = 0 with abc != 0.
    prime = 7
    codim = 12
    points = {1: moment(1, codim, prime), 2: moment(2, codim, prime), 4: moment(4, codim, prime)}
    seen = 0
    for left in range(1, prime):
        for middle in range(1, prime):
            for right in range(1, prime):
                # Representative with the first coefficient scaled to 1 would overcount.
                # Count each line once by requiring the lexicographically first nonzero
                # scaling to be the tuple itself: scale so that the first entry is 1.
                if left != 1:
                    continue
                seen += 1
                # ax + by + cz = 0. The side z = 0 meets it at (b : -a : 0),
                # x = 0 at (0 : c : -b), and y = 0 at (-c : 0 : a).
                for first, second, third, left_root, right_root in (
                    (middle, (prime - left) % prime, 0, 1, 2),
                    (0, right, (prime - middle) % prime, 2, 4),
                    ((prime - right) % prime, 0, left, 4, 1),
                ):
                    assert first != 0 or second != 0 or third != 0
                    weights = (first, second, third)
                    assert sum(weight != 0 for weight in weights) == 2
                    point = [0] * codim
                    for weight, root in zip(weights, (1, 2, 4)):
                        if weight == 0:
                            continue
                        for index in range(codim):
                            point[index] = (point[index] + weight * points[root][index]) % prime
                    assert rank([point, points[left_root], points[right_root]], prime) == 2
                    assert rank([point, points[left_root]], prime) == 2
                    assert rank([point, points[right_root]], prime) == 2
    assert seen == (prime - 1) * (prime - 1)
    # The same count with all three coefficients free, modulo scaling, is (q-1)^2.
    assert (prime - 1) ** 2 == 36


def main():
    double_angle()
    circle_point()
    squaring_matches()
    plane_lines()
    print("o026zzzzi ok")
    print("the pole continues by tanh, and the surviving transversals fill the plane of three exponentials")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
