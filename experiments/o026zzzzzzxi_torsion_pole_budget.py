"""Verify §341's torsion-fiber inequalities at finite-field horizons.

Exhaust monic degree-two to degree-four polynomials on eight roots
over F17. Check quotient multiplicities and the ramification bounds,
including rational examples with projective pole values.
Runtime under a second, standard library only.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

from o026zzzzzn_mixed_record_involutions import root_of_order


def evaluate(coefficients, x, prime):
    value = 0
    for coefficient in reversed(coefficients):
        value = (value * x + coefficient) % prime
    return value


def check_map(numerator, denominator, degree, at_zero, at_infinity, domain, prime):
    values = []
    for x in domain:
        above = evaluate(numerator, x, prime)
        below = evaluate(denominator, x, prime)
        assert above or below
        values.append(above * pow(below, -1, prime) % prime if below else None)
    label_count = len(values)
    coincidence_cap = 2 * degree - at_zero - at_infinity
    shifts = [
        sum(value == values[(i + shift) % label_count] for i, value in enumerate(values))
        for shift in range(label_count)
    ]
    stabilizer = shifts.count(label_count)
    assert degree % stabilizer == 0
    assert at_zero % stabilizer == at_infinity % stabilizer == 0
    for shift, count in enumerate(shifts):
        if count != label_count:
            resonant = int(shift * at_zero % label_count == 0)
            resonant += int(shift * at_infinity % label_count == 0)
            assert count <= coincidence_cap - stabilizer * resonant
    fibers = Counter(values)
    assert sum(shifts) == sum(count**2 for count in fibers.values())
    assert max(fibers.values()) <= degree
    assert all(count % stabilizer == 0 for count in fibers.values())
    full_coverage = degree * sum(count == degree for count in fibers.values())
    if degree > stabilizer:
        resonance = gcd(label_count, at_zero) + gcd(label_count, at_infinity) - 2 * stabilizer
        assert full_coverage * (degree - stabilizer) <= (
            (label_count - stabilizer) * coincidence_cap - stabilizer * resonance
        )
    if full_coverage == label_count and at_zero + at_infinity > degree:
        assert stabilizer == degree
    return full_coverage, stabilizer


def test_horizons():
    prime, length = 17, 8
    generator = root_of_order(length // 2, prime)
    domain = [pow(generator, j, prime) for j in range(length)]
    fully_covered = []
    for degree in range(2, 5):
        for middle in product(range(prime), repeat=degree - 1):
            polynomial = (0, *middle, 1)
            order = next(i for i, coefficient in enumerate(polynomial) if coefficient)
            coverage, _ = check_map(polynomial, (1,), degree, order, degree, domain, prime)
            if coverage == length:
                fully_covered.append(polynomial)
    assert fully_covered == [(0, 0, 1), (0, 0, 0, 0, 1)]

    # x+c/x covers the torsion orbit by full reflection pairs without a
    # nontrivial rotation stabilizer. The two endpoint orders sum to degree.
    assert check_map((generator, 0, 1), (0, 1), 2, 1, 1, domain, prime) == (8, 1)

    # A postcomposition of x^4 sends one full fiber to the projective pole.
    assert check_map((1, 0, 0, 0, 1), (-1, 0, 0, 0, 1),
                     4, 4, 4, domain, prime) == (8, 4)
    print("Eight roots: exhaustive polynomial fibers and two rational pole geometries agree")


def test_complex_pole():
    pole = Fraction(3, 4)
    chords = [(x - pole, y) for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1))]
    denominators = [x**2 + y**2 for x, y in chords]
    assert sum(1 / denominator for denominator in denominators) == (
        4 * sum(pole**(2 * j) for j in range(4)) / (1 - pole**4)**2
    )
    transformed = [(x / denominator, -y / denominator)
                   for (x, y), denominator in zip(chords, denominators)]
    energy = sum((x - u)**2 + (y - v)**2
                 for i, (x, y) in enumerate(transformed) for u, v in transformed[:i])
    assert energy == 16 * sum(pole**(2 * j) for j in range(3)) / (1 - pole**4)**2


if __name__ == "__main__":
    test_horizons()
    test_complex_pole()
