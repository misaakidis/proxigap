"""The geodesic equation is an arc on the circle and the fold on the disk.

On the circle in arc length the Christoffel symbol vanishes, so the geodesic
equation is a zero second difference. Its solutions are constant-speed arcs.
On the Poincare disk the radial Christoffel symbol is 2 rho over 1 - rho^2.
The unit-speed solution is the coordinate tanh(t/2) inside the pole 1 + tanh(w/2),
and the time-2 map of that flow is the fold T(p) = p^2 / (p^2 - 2p + 2).
The curvature is -1, so a Jacobi field along the ray is sinh and has no
later zero.

[P] The disk ODE, the unit-speed identity, the time-2 map, and curvature -1.
    The circle equation is a zero second difference.
[T] The rational identities at the sample radii and slopes, the sinh series
    through order 13, and the second differences of an arc and of a broken path.

Runtime under a second.
The prize is not proved.
"""

from fractions import Fraction


RADII = (0, Fraction(1, 2), Fraction(1, 3), Fraction(3, 5), Fraction(2, 3), Fraction(4, 5), Fraction(-1, 2))
SLOPES = (Fraction(1, 2), Fraction(1, 3), Fraction(2, 5), Fraction(3, 4), Fraction(-1, 2))


def disk_geodesic(radius):
    radius = Fraction(radius)
    assert radius * radius != 1
    gap = 1 - radius * radius
    speed = gap / 2
    acceleration = -radius * speed
    christoffel = Fraction(2 * radius, gap)
    assert acceleration + christoffel * speed * speed == 0
    assert 2 * speed / gap == 1
    doubled = Fraction(2 * radius, 1 + radius * radius)
    pole = 1 + radius
    image = pole * pole / (pole * pole - 2 * pole + 2)
    assert image == 1 + doubled


def curvature(radius):
    radius = Fraction(radius)
    gap = 1 - radius * radius
    # lambda_r = 2r / (1-r^2), lambda_rr = (2 + 2 r^2) / (1-r^2)^2,
    # and (1/r) lambda_r = 2 / (1-r^2) for the radial Laplacian.
    radial = Fraction(2 + 2 * radius * radius, gap * gap)
    angular = Fraction(2, gap)
    laplacian = radial + angular
    assert laplacian == Fraction(4, gap * gap)
    assert -gap * gap * laplacian / 4 == -1


def tangent_fold(slope):
    slope = Fraction(slope)
    assert slope * slope != 1
    real = Fraction(1)
    imag = slope
    square = (real * real - imag * imag, 2 * real * imag)
    # p^2 - 2p + 2
    shifted = (square[0] - 2 * real + 2, square[1] - 2 * imag)
    denominator = shifted[0] * shifted[0] + shifted[1] * shifted[1]
    numerator = (square[0] * shifted[0] + square[1] * shifted[1],
                 square[1] * shifted[0] - square[0] * shifted[1])
    image = (numerator[0] / denominator, numerator[1] / denominator)
    doubled = Fraction(2 * slope, 1 - slope * slope)
    assert image == (Fraction(1), doubled)


def fixed_points():
    for pole in (0, 1, 2):
        assert pole * pole == pole * (pole * pole - 2 * pole + 2)


def jacobi_series():
    order = 13
    factorial = 1
    coefficients = []
    for power in range(order + 1):
        if power > 0:
            factorial *= power
        if power % 2 == 1:
            coefficients.append(Fraction(1, factorial))
        else:
            coefficients.append(Fraction(0))
    # Second derivative shifts the series by two powers.
    for power in range(order - 1):
        second = coefficients[power + 2] * (power + 2) * (power + 1)
        assert second - coefficients[power] == 0
    assert all(coefficients[power] > 0 for power in range(1, order + 1, 2))


def circle_samples():
    arc = [Fraction(index) for index in range(6)]
    broken = [Fraction(0), Fraction(1), Fraction(3), Fraction(6), Fraction(10)]

    def second_difference(samples):
        return [
            samples[index + 2] - 2 * samples[index + 1] + samples[index]
            for index in range(len(samples) - 2)
        ]

    assert second_difference(arc) == [Fraction(0)] * 4
    assert second_difference(broken) == [Fraction(1), Fraction(1), Fraction(1)]


def main():
    for radius in RADII:
        disk_geodesic(radius)
        curvature(radius)
    for slope in SLOPES:
        tangent_fold(slope)
    fixed_points()
    jacobi_series()
    circle_samples()
    print(
        "disk geodesic, curvature -1, tangent fold, Jacobi series, and circle second differences check"
    )


if __name__ == "__main__":
    main()
