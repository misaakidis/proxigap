"""Verify §333's cyclic biharmonic Green function and defect identities.

Check the fundamental solution on every dyadic cycle through length 64.
Check a two-defect fixture and the exact energy and distance tests on
the 64 reflection indices. Runtime under a second, standard library only.
"""

from fractions import Fraction


def convolve(left, right):
    length = len(left)
    return [sum(left[j] * right[(k - j) % length] for j in range(length))
            for k in range(length)]


def laplacian(values, step=1):
    length = len(values)
    return [2 * values[k] - values[(k - step) % length] - values[(k + step) % length]
            for k in range(length)]


def average(values, step):
    length = len(values)
    return [Fraction(sum(values[j] for j in range(k % step, length, step)), length // step)
            for k in range(length)]


def green(length):
    origin = Fraction((length**2 - 1) * (length**2 + 11), 720 * length)
    return [origin - Fraction(k * (length - k) * (k * (length - k) + 2), 24 * length)
            for k in range(length)]


def test_greens():
    for order in (2, 4, 8, 16, 32, 64):
        solution = green(order)
        assert sum(solution) == 0
        assert laplacian(laplacian(solution)) == [
            int(j == 0) - Fraction(1, order) for j in range(order)
        ]
        assert sum(x**2 for x in laplacian(solution)) == solution[0]


def test_forcing():
    length, step = 64, 16
    first = [int(k % step < 8) for k in range(length)]
    second = [int(k % step >= 8) for k in range(length)]
    first[1] = 0
    second[26] = 0
    profile = convolve(first, second)
    fluctuation = [a - b for a, b in zip(profile, average(profile, step))]
    assert fluctuation == [
        int(k == 27) - Fraction(int(k % step == 11), 4) for k in range(length)
    ]

    forcing = convolve(laplacian(first, step), laplacian(second, step))
    assert forcing == laplacian(laplacian(profile, step), step)
    kernel = green(length // step)
    for start in range(step):
        strand = fluctuation[start::step]
        assert convolve(kernel, forcing[start::step]) == strand
        energy = sum(value**2 for value in laplacian(strand))
        assert all(value**2 <= kernel[0] * energy for value in strand)
        for i, left in enumerate(strand):
            for j, right in enumerate(strand):
                difference = kernel[0] - kernel[(i - j) % len(kernel)]
                assert (left - right)**2 <= 2 * difference * energy

    variances = [
        sum((a - b)**2 for a, b in zip(mask, average(mask, step)))
        for mask in (first, second)
    ]
    assert variances == [Fraction(3, 4)] * 2
    assert max(x**2 for x in fluctuation) == variances[0] * variances[1]
    print("64 reflection indices: two single defects leave one nonconstant coset")


if __name__ == "__main__":
    test_greens()
    test_forcing()
