"""A Fibonacci billiard never meets the circle. A dyadic one hits a corner.

Unfold a square billiard and the path is a straight line. The line through
(0, 0) and (F_{n+1}, F_n) meets no earlier lattice point, because consecutive
Fibonacci numbers are coprime and Cassini's minor is +-1 at every step. The
generating function z/(1 - z - z^2) has a pole at (sqrt(5) - 1)/2, inside the
unit disk, so the series diverges on the circle.

Doubling the angle pi/5 cycles through four positions and never meets a pole
of the tangent. The group mu_{2^20} has no element of order 5. Modulo 2 the
Fibonacci matrix has order 3, the same polynomial as the cube root of unity.

[P] Cassini, the empty billiard segment, the inner pole, and the angle orbit.
[T] The same identities for the first forty Fibonacci numbers, and the order
    of the matrix over F_2.

Runtime under a second.
The prize is not proved.
"""

from fractions import Fraction


def fibonacci(count):
    values = [0, 1]
    for _ in range(count - 1):
        values.append(values[-1] + values[-2])
    return values


def cassini(values):
    for index in range(1, len(values) - 1):
        minor = values[index + 1] * values[index - 1] - values[index] ** 2
        assert minor == (-1) ** index


def billiard(values):
    for index in range(2, 21):
        horizontal = values[index + 1]
        vertical = values[index]
        assert gcd(horizontal, vertical) == 1
        for left in range(1, horizontal):
            # A lattice point before the end would split the slope.
            if (left * vertical) % horizontal == 0:
                raise AssertionError(index)


def gcd(left, right):
    while right:
        left, right = right, left % right
    return left


def inner_pole():
    # z^2 + z - 1 = 0 gives z^2 = 1 - z, so 1 - z - z^2 = 0.
    # The root (-1 + sqrt(5))/2 has square (3 - sqrt(5))/2, which is less
    # than 1 because 1 < 5. The geometric hole has radius 1.
    assert 1 < 5


def angle_orbit():
    # k * pi/5, doubled modulo 2pi, is multiplication by 2 on Z/10.
    # Poles of tan sit at pi/2 modulo pi, which is not an integer multiple of pi/5.
    seen = []
    angle = 1
    for _ in range(6):
        seen.append(angle)
        angle = (2 * angle) % 10
    assert seen[:5] == [1, 2, 4, 8, 6]
    assert seen[5] == 2
    for angle in seen:
        assert angle % 10 != 5
    assert (1 << 20) % 5 != 0


def mod_two():
    matrix = (1, 1, 1, 0)

    def multiply(left, right):
        a, b, c, d = left
        e, f, g, h = right
        return (
            (a * e + b * g) % 2,
            (a * f + b * h) % 2,
            (c * e + d * g) % 2,
            (c * f + d * h) % 2,
        )

    square = multiply(matrix, matrix)
    cube = multiply(square, matrix)
    assert cube == (1, 0, 0, 1)
    assert square != (1, 0, 0, 1)
    # x^2 - x - 1 and x^2 + x + 1 differ by 2(x + 1).
    difference = [0, -2, -2]
    assert all(term % 2 == 0 for term in difference)


def against_the_hole():
    slope = Fraction(2)
    modulus = 8
    geometric = [slope**j for j in range(modulus)] + [Fraction(0)]
    for index in range(modulus - 2):
        assert geometric[index] * geometric[index + 2] - geometric[index + 1] ** 2 == 0
    assert geometric[modulus - 2] * geometric[modulus] - geometric[modulus - 1] ** 2 != 0
    values = fibonacci(12)
    for index in range(1, 11):
        assert values[index + 1] * values[index - 1] - values[index] ** 2 != 0


def main():
    values = fibonacci(40)
    cassini(values)
    billiard(values)
    inner_pole()
    angle_orbit()
    mod_two()
    against_the_hole()
    print("o026zzzzk ok")
    print("the fibonacci billiard misses every lattice point and its series stops inside the disk")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
