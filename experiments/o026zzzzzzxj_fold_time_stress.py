"""Verify §342's dyadic tensor balance and fold-resolved energy bound.

Check the pushforward of the convolution and biharmonic source, the
two-channel energy tensors, and the antiperiodic Green functions.
Runtime under a second, standard library only.
"""

from fractions import Fraction

from o026zzzzzxa_michell_reflection_green import convolve, green, laplacian


def fold(values, sign=1):
    half = len(values) // 2
    return [Fraction(values[j] + sign * values[j + half], 2) for j in range(half)]


def normalized_convolution(left, right):
    return [Fraction(value, len(left)) for value in convolve(left, right)]


def antiperiodic_laplacian(values):
    return laplacian(values + [-a for a in values])[:len(values)]


def tensor(first, second, operator=laplacian):
    vectors = (operator(first), operator(second))
    return tuple(tuple(Fraction(sum(x * y for x, y in zip(left, right)), len(first))
                       for right in vectors) for left in vectors)


def test_transport():
    first = [int(j % 4 in (1, 2) or j in (3, 23)) for j in range(64)]
    second = [int(j % 4 in (0, 1) or j in (2, 3)) for j in range(64)]
    profile = normalized_convolution(first, second)
    while len(first) > 1:
        coarse_a, coarse_b = fold(first), fold(second)
        assert normalized_convolution(coarse_a, coarse_b) == fold(profile)
        assert laplacian(fold(profile)) == fold(laplacian(profile))
        assert normalized_convolution(laplacian(coarse_a), laplacian(coarse_b)) == (
            fold(normalized_convolution(laplacian(first), laplacian(second)))
        )
        full = tensor(profile, laplacian(profile))
        coarse = tensor(fold(profile), fold(laplacian(profile)))
        detail = tensor(fold(profile, -1), fold(laplacian(profile), -1),
                        antiperiodic_laplacian)
        assert full == tuple(tuple(a + b for a, b in zip(left, right))
                             for left, right in zip(coarse, detail))
        first, second, profile = coarse_a, coarse_b, fold(profile)


def test_flux():
    profile = [0, 3, 4, 1, 2, 5, 3, 1]
    stress = laplacian(profile)
    flux = [stress[(j + 1) % 8] - stress[j] for j in range(8)]
    source = laplacian(stress)
    for start in range(8):
        for size in range(1, 9):
            assert sum(source[(start + j) % 8] for j in range(size)) == (
                flux[(start - 1) % 8] - flux[(start + size - 1) % 8]
            )


def test_green_and_energy():
    for half in (1, 2, 4, 8, 16, 32):
        cycle = green(2 * half)
        kernel = [cycle[j] - cycle[j + half] for j in range(half)]
        assert antiperiodic_laplacian(antiperiodic_laplacian(kernel)) == (
            [1] + [0] * (half - 1)
        )
        assert kernel[0] == Fraction(half * (half**2 + 2), 48)

    profile = [int(j in (0, 5)) - Fraction(1, 8) for j in range(16)]
    energy = tensor(profile, profile)[0][0]
    assert 16 * green(16)[0] * energy > Fraction(84, 10)**2
    radii = [Fraction(575, 100), Fraction(137, 100), Fraction(18, 100), Fraction(0)]
    losses = []
    for radius in radii:
        half = len(profile) // 2
        coarse, detail = fold(profile), fold(profile, -1)
        detail_energy = tensor(detail, detail, antiperiodic_laplacian)[0][0]
        assert detail_energy == tensor(profile, profile)[0][0] - tensor(coarse, coarse)[0][0]
        bound_squared = half * Fraction(half * (half**2 + 2), 48) * detail_energy
        assert max(x**2 for x in detail) <= bound_squared <= radius**2
        losses.append(detail_energy)
        profile = coarse
    assert losses == [Fraction(3, 8), Fraction(5, 16), Fraction(1, 16), 0]
    assert sum(radii) == Fraction(73, 10)
    print("16-point profile: fold-resolved radius <= 7.3, single-cycle radius > 8.4")


if __name__ == "__main__":
    test_transport()
    test_flux()
    test_green_and_energy()
