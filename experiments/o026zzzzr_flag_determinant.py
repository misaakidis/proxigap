"""The odd flag of a half-arc has determinant a power of two.

The half-turn splits the functions on a circle of order N, divisible by 4,
into the plus and minus eigenspaces. The minus space is the odd frequencies,
one point of the partial flag of signature (N/2, N). The rate-1/2 window
meets it in the odd frequencies below N/2. In that character frame the
half-arc is diagonal. The product of the diagonal entries on every odd
frequency is 2^(N-2), and the product on the window is 2^(N/2-1). The
multivariate Gaussian integral of that diagonal precision is therefore
(2*pi)^(N/4) * 2^(1-N/2). On the same frame the algebraic cotangents of
the complementary angles N/2-m are reciprocals, so their product over the
odd angles below a right angle is 1.

[P] The eigenvalue, the two products, the sum of the reciprocals, the
    Gaussian integral, and the cotangent reciprocity.
[T] Both primes below, every odd frequency through order 256, the products
    through order 4096 in the larger field, and the archimedean product of
    cosecants through order 128.

Runtime under a second.
The prize is not proved.
"""

import math

PRIMES = (65537, 257)


def inverse(value, prime):
    return pow(value % prime, prime - 2, prime)


def root_of_order(order, prime):
    assert (prime - 1) % order == 0
    root = pow(3, (prime - 1) // order, prime)
    assert pow(root, order, prime) == 1
    assert pow(root, order // 2, prime) != 1
    return root


def eigenvalue(root, frequency, order, prime):
    angle = pow(root, frequency, prime)
    if angle == 1:
        return (order // 2) ** 2 % prime
    inverse_angle = inverse(angle, prime)
    geometric = (1 - pow(inverse_angle, order // 2, prime)) * inverse((1 - inverse_angle) % prime, prime) % prime
    reflected = (1 - pow(angle, order // 2, prime)) * inverse((1 - angle) % prime, prime) % prime
    closed = 4 * inverse((1 - angle) * (1 - inverse_angle) % prime, prime) % prime
    if frequency % 2 == 0:
        assert geometric == 0
        return 0
    assert geometric * reflected % prime == closed
    return closed


def check_field(prime, order):
    root = root_of_order(order, prime)
    unit = pow(root, order // 4, prime)
    odd_product = 1
    window_product = 1
    reciprocal_sum = 0
    eigenvalue_sum = 0
    one_sided = 1
    for frequency in range(order):
        value = eigenvalue(root, frequency, order, prime)
        if frequency % 2 == 0:
            expect = (order // 2) ** 2 % prime if frequency == 0 else 0
            assert value == expect
            continue
        odd_product = odd_product * value % prime
        eigenvalue_sum = (eigenvalue_sum + value) % prime
        reciprocal_sum = (reciprocal_sum + inverse(value, prime)) % prime
        one_sided = one_sided * (1 - pow(root, frequency, prime)) % prime
        if frequency < order // 2:
            window_product = window_product * value % prime
            partner = order // 2 - frequency
            angle = pow(root, frequency, prime)
            cotangent = unit * (angle + 1) % prime * inverse((angle - 1) % prime, prime) % prime
            partner_angle = pow(root, partner, prime)
            partner_cotangent = unit * (partner_angle + 1) % prime * inverse((partner_angle - 1) % prime, prime) % prime
            assert cotangent * partner_cotangent % prime == 1
    assert odd_product == pow(2, order - 2, prime)
    assert window_product == pow(2, order // 2 - 1, prime)
    assert eigenvalue_sum == (order * order // 4) % prime
    assert reciprocal_sum == (order * inverse(4, prime)) % prime
    assert one_sided == 2


def check_archimedean(order):
    log_product = 0.0
    for frequency in range(1, order, 2):
        log_product -= 2.0 * math.log(math.sin(math.pi * frequency / order))
    assert abs(log_product - (order - 2) * math.log(2.0)) < 1e-8


def main():
    for prime in PRIMES:
        limit = 12 if prime == 65537 else 8
        for level in range(2, limit + 1):
            order = 1 << level
            if order > prime - 1:
                break
            if order <= 256:
                check_field(prime, order)
            else:
                # The product identities do not need the geometric sum at every frequency.
                root = root_of_order(order, prime)
                odd_product = 1
                window_product = 1
                for frequency in range(1, order, 2):
                    angle = pow(root, frequency, prime)
                    value = 4 * inverse((1 - angle) * (1 - inverse(angle, prime)) % prime, prime) % prime
                    odd_product = odd_product * value % prime
                    if frequency < order // 2:
                        window_product = window_product * value % prime
                assert odd_product == pow(2, order - 2, prime)
                assert window_product == pow(2, order // 2 - 1, prime)
        for level in range(2, 8):
            check_archimedean(1 << level)


if __name__ == "__main__":
    main()
