"""Verify §346's two adjacent deletion pencils and the mixed/even bound.

Check their full monic kernels over F17, including a mixed involution
with two even pairs at that horizon. At BLS12-381 check the residual
above-energy patterns. Runtime a few seconds, standard library only.
"""

from collections import Counter
from itertools import product

from o026zzzzzl_reflection_tail_capacity import locator
from o026zzzzzn_mixed_record_involutions import PRIZE_PRIME, root_of_order
from o026zzzzzxd_arithmetic_mixed_barrier import candidates, collision_relations, energy


def kernel_fixture(constant, reflection, record, degree, shifts):
    prime = 17
    roots = constant | reflection | {record}
    weights = {}
    for label in roots:
        basis = locator(roots - {label}, prime)
        denominator = sum(coef * label**j for j, coef in enumerate(basis)) % prime
        weights[label] = basis[0] * pow(denominator, -1, prime) % prime
    for label in constant:
        weights[label] = 0
    moments = [sum(weight * label**j for label, weight in weights.items()) % prime
               for j in range(len(roots) + 1)]
    fits = {
        coefficients for coefficients in product(range(prime), repeat=degree)
        if all((moments[shift + degree] +
                sum(value * moments[shift + j] for j, value in enumerate(coefficients))) % prime == 0
               for shift in shifts)
    }
    a = locator(constant, prime)
    b = locator(reflection | {record}, prime)
    if len(constant) > len(reflection):
        base = a
        direction = [(y - x) % prime for x, y in zip(a, b)]
    else:
        base = b
        direction = [0] + a
    expected = {tuple((base[j] + t * direction[j]) % prime for j in range(degree))
                for t in range(prime)}
    assert fits == expected and len(fits) == prime
    return fits


def test_pencils():
    assert tuple(locator({8, 9}, 17)[:-1]) in kernel_fixture({2, 4}, {1}, 14, 2, (1,))
    kernel_fixture({2}, {4, 8}, 3, 3, (0, 1))


def test_even_pairs():
    # The first sector is independent of the pivot; the second is linear in it.
    terms = [
        [((1, 0, 1, 1), 1), ((0, 1, 1, 1), 1), ((1, 1, 1, 0), -1),
         ((1, 1, 0, 1), -1), ((0, 0, 1, 1), -1), ((1, 1, 0, 0), 1)],
        [((1, 1, 0, 0), 1), ((0, 0, 1, 1), -1), ((1, 0, 0, 0), -1),
         ((0, 1, 0, 0), -1), ((0, 0, 1, 0), 1), ((0, 0, 0, 1), 1)],
    ]
    relations = collision_relations(terms)

    def admissible(a, b, c, d):
        return 0 < a < b and a < c < d and b not in (c, d)

    order, prime = 128, PRIZE_PRIME
    assert 16**64 < 8 * prime
    root = root_of_order(order, prime)**2 % prime
    even = [pow(root, j, prime) for j in range(order)]
    counts = Counter()
    for coordinates in candidates(order, relations, admissible):
        score = energy(coordinates, order, relations)
        if score <= 16:
            continue
        counts[score] += 1
        a, b, c, d = (even[j] for j in coordinates)
        first = ((a + b - 1) * c * d - (c + d - 1) * a * b) % prime
        second = (a * b - c * d - a - b + c + d) % prime
        assert (pow(first, order, prime) + pow(second, order, prime)) % prime
    assert counts == {20: 30318, 24: 23188, 28: 124}
    print("BLS12-381: no mixed involution with two even pairs after 53,630 scalar checks")


if __name__ == "__main__":
    test_pencils()
    test_even_pairs()
