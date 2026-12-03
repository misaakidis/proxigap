"""Verify §335's two-measurement least-action bound and cross term.

Use exact arithmetic on an actual two-defect profile with 128 labels.
Check the quadratic interference term for two translated Green responses.
Runtime under a second, standard library only.
"""

from fractions import Fraction

from o026zzzzzxa_michell_reflection_green import average, convolve, green, laplacian


def inner(left, right):
    return sum(a * b for a, b in zip(left, right))


def shifted(values, shift):
    return [values[(j - shift) % len(values)] for j in range(len(values))]


def test_interference():
    kernel = green(8)
    first = laplacian(kernel)
    for separation, expected in ((1, Fraction(63, 128)), (4, Fraction(-87, 128))):
        second = shifted(first, separation)
        superposed = [a + b for a, b in zip(first, second)]
        assert inner(first, second) == expected
        assert inner(superposed, superposed) == 2 * kernel[0] + 2 * expected


def test_conditioned_bound():
    length, step = 64, 4
    first = [int(j % step in (1, 2) or j in (3, 23)) for j in range(length)]
    second = [int(j % step in (0, 1) or j in (2, 3)) for j in range(length)]
    assert sum(first) == sum(second) == 34 and first[0] == 0
    raw = convolve(first, second)
    mean = average(raw, step)
    start = 5
    cycle = [(start + step * j) % length for j in range(length // step)]
    profile = [raw[k] - mean[k] for k in cycle]
    assert sum(profile) == 0 and mean[start] == Fraction(137, 8)
    kernel = green(len(cycle))
    separation = 5
    diagonal, cross = kernel[0], kernel[separation]
    determinant = diagonal**2 - cross**2
    assert determinant > 0

    def coefficients(first_value, second_value):
        return ((diagonal * first_value - cross * second_value) / determinant,
                (diagonal * second_value - cross * first_value) / determinant)

    data = profile[0], profile[separation]
    weights = coefficients(*data)
    other_kernel = shifted(kernel, separation)
    optimum = [weights[0] * a + weights[1] * b for a, b in zip(kernel, other_kernel)]
    assert (optimum[0], optimum[separation]) == data
    residual = [a - b for a, b in zip(profile, optimum)]
    energy = inner(laplacian(profile), laplacian(profile))
    assert energy == 12
    minimum = inner(data, weights)
    assert inner(laplacian(optimum), laplacian(optimum)) == minimum
    assert inner(laplacian(residual), laplacian(residual)) == energy - minimum
    assert inner(laplacian(residual), laplacian(optimum)) == 0

    for target, value in enumerate(profile):
        evaluation = kernel[target], other_kernel[target]
        radius_squared = (
            (diagonal - inner(evaluation, coefficients(*evaluation))) * (energy - minimum)
        )
        assert (value - optimum[target])**2 <= radius_squared

    target = 1
    selected = cycle[target]
    holes_a = sum(j * bit for j, bit in enumerate(first))
    holes_b = sum(j * bit for j, bit in enumerate(second))
    assert (41 + 2 * holes_a + 2 * holes_b + sum(second)) % length == selected == 9
    center = mean[selected] + optimum[target]
    evaluation = kernel[target], other_kernel[target]
    radius_squared = (
        (diagonal - inner(evaluation, coefficients(*evaluation))) * (energy - minimum)
    )
    assert center < 22 and radius_squared < (22 - center)**2
    assert diagonal * energy > (25 - mean[selected])**2
    assert raw[selected] == 17
    print("128 labels: two observations certify z < 22 at the selected record")


if __name__ == "__main__":
    test_interference()
    test_conditioned_bound()
