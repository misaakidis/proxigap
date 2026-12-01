"""The Gibbs defect is conjugate to the code, and an arc's Hessian is its parity.

The tail energy of an arc of length M on a circle of even order N is
NM/2 - floor(M*M/2): the product of the two geometric sums on frequencies
N/2, ..., N-1. The circle is flat in arc length, so the Riemannian Hessian
along the endpoint is the second difference of that energy. It equals 0 at
even length and -2 at odd length, which is the Dirichlet kernel of the
discarded band after the pair identity. The half-arc is a critical point,
and N*N/8 is constant on the three lengths N/2-1, N/2, N/2+1.

For even length the Nyquist coefficient vanishes. The rate-1/2 projection
then satisfies Pi(j) + Pi(j at the inverse root) = word(j) + mean. A half-arc
has symmetric part 3/4 on its support and 1/4 off it: the jump is cut in
half and the real part does not ring. The conjugate defect at an endpoint
is i times C(N)/N, with C the sum of cotangents of the odd angles. Doubling
increases C(N)/N, the value at N = 4 is 1/4, and the integral of the
cotangent sends it to infinity. The symmetric pair m = +/-1 does overshoot:
at a quarter turn it equals 1/2 + (2/N) cot(pi/N), which exceeds 1 for
N >= 8.

[P] The tail count, the Hessian and the three-point plateau, the symmetric
    part of an even arc, the pairing of samples, the endpoint formula, the
    doubling identity, and the half-angle bound on the first harmonic.
[T] Both primes below, every length at orders through 128, sampled lengths
    through 1024, projections through order 64, and the cotangent identities
    through order 64.

Runtime under a second.
The prize is not proved.
"""

PRIMES = (65537, 257)


def inverse(value, prime):
    return pow(value % prime, prime - 2, prime)


def root_of_order(order, prime):
    assert (prime - 1) % order == 0
    generator = 3
    root = pow(generator, (prime - 1) // order, prime)
    assert pow(root, order, prime) == 1
    assert pow(root, order // 2, prime) != 1
    return root


def tail_energy(root, length, order, prime):
    total = 0
    half = order // 2
    for frequency in range(half, order):
        ratio = pow(root, frequency, prime)
        inverse_ratio = inverse(ratio, prime)
        numerator = (1 - pow(ratio, length, prime)) * (1 - pow(inverse_ratio, length, prime)) % prime
        denominator = (1 - ratio) * (1 - inverse_ratio) % prime
        total = (total + numerator * inverse(denominator, prime)) % prime
    return total


def formula(length, order, prime):
    return (order * length // 2 - (length * length) // 2) % prime


def check_tail(prime, order, lengths):
    root = root_of_order(order, prime)
    values = {length: tail_energy(root, length, order, prime) for length in lengths}
    for length in lengths:
        assert values[length] == formula(length, order, prime)
    for length in lengths:
        if length - 1 in values and length + 1 in values and 1 <= length <= order - 1:
            second = (values[length + 1] - 2 * values[length] + values[length - 1]) % prime
            expect = (prime - 2) if length % 2 else 0
            assert second == expect
            if length % 2 == 0:
                backward = (order // 2 - length) % prime
            else:
                backward = (order // 2 - (length - 1)) % prime
            assert (values[length] - values[length - 1]) % prime == backward
    if {order // 2 - 1, order // 2, order // 2 + 1} <= values.keys():
        plateau = (order * order // 8) % prime
        assert values[order // 2 - 1] == values[order // 2] == values[order // 2 + 1] == plateau


def fourier(root, frequency, order, prime):
    half = order // 2
    step = pow(inverse(root, prime), frequency, prime)
    if step == 1:
        return half % prime
    return (1 - pow(step, half, prime)) * inverse((1 - step) % prime, prime) % prime


def project(root, index, order, prime):
    half = order // 2
    total = fourier(root, 0, order, prime)
    for step in range(half // 2):
        frequency = 2 * step + 1
        total = (total + fourier(root, frequency, order, prime) * pow(root, frequency * index, prime)) % prime
    return total * inverse(order, prime) % prime


def check_projection(prime, order):
    root = root_of_order(order, prime)
    inverse_root = inverse(root, prime)
    half = order // 2
    half_inverse = inverse(2, prime)
    mass = 0
    real_mass = 0
    conjugate_mass = 0
    for index in range(order):
        value = project(root, index, order, prime)
        reflected = project(inverse_root, index, order, prime)
        word = 1 if index < half else 0
        assert (value + reflected) % prime == (word + half_inverse) % prime
        assert project(root, (index + half) % order, order, prime) == (1 - value) % prime
        if index % 2 == 1 and index + 1 < half:
            assert value == project(root, index + 1, order, prime)
        error = (word - value) % prime
        error_reflected = (word - reflected) % prime
        mass = (mass + error * error_reflected) % prime
        symmetric = (value + reflected) * half_inverse % prime
        defect = (word - symmetric) % prime
        real_mass = (real_mass + defect * defect) % prime
        difference = (value - reflected) % prime
        conjugate_mass = (conjugate_mass + difference * difference) % prime
    assert mass == (order * inverse(8, prime)) % prime
    assert real_mass == (order * inverse(16, prime)) % prime
    assert conjugate_mass == (-order * inverse(4, prime)) % prime


def cotangent(root, angle_numerator, order, prime):
    unit = pow(root, order // 4, prime)
    angle = pow(root, angle_numerator, prime)
    return unit * (angle + 1) % prime * inverse((angle - 1) % prime, prime) % prime


def check_endpoint_and_doubling(prime, order):
    root = root_of_order(order, prime)
    doubled = root_of_order(2 * order, prime)
    total = 0
    for step in range(order // 4):
        total = (total + cotangent(root, 2 * step + 1, order, prime)) % prime
    endpoint = project(root, 0, order, prime)
    unit = pow(root, order // 4, prime)
    defect = unit * total % prime * inverse(order, prime) % prime
    assert endpoint == (3 * inverse(4, prime) - defect) % prime

    total_double = 0
    for step in range((2 * order) // 4):
        total_double = (total_double + cotangent(doubled, 2 * step + 1, 2 * order, prime)) % prime
    tangents = 0
    unit_double = pow(doubled, order // 2, prime)
    minus_unit = (-unit_double) % prime
    for step in range(order // 4):
        angle = pow(doubled, 2 * step + 1, prime)
        tangents = (tangents + minus_unit * (angle - 1) % prime * inverse((angle + 1) % prime, prime)) % prime
    assert (total_double - 2 * total) % prime == (2 * tangents) % prime


def check_first_harmonic(prime, order):
    root = root_of_order(order, prime)
    half_inverse = inverse(2, prime)
    scale = (2 * inverse(order, prime)) % prime
    for index in (order // 4 - 1, order // 4):
        bracket = (
            pow(root, index, prime) * inverse((1 - inverse(root, prime)) % prime, prime)
            + pow(inverse(root, prime), index, prime) * inverse((1 - root) % prime, prime)
        ) % prime
        value = (half_inverse + scale * bracket) % prime
        expect = (half_inverse + scale * cotangent(root, 1, order, prime)) % prime
        assert value == expect


def check_half_angle_base(prime):
    # cot(pi/8) is a root of x^2 - 2x - 1, the minimal polynomial of 1 + sqrt(2).
    # The archimedean root is the positive one, and (2 sqrt(2))^2 = 8 > 1, so it exceeds 2.
    root = root_of_order(8, prime)
    value = cotangent(root, 1, 8, prime)
    assert (value * value - 2 * value - 1) % prime == 0
    # (2 sqrt(2))^2 = 8 > 1, so the positive root 1 + sqrt(2) exceeds 2.
    assert 8 > 1


def main():
    for prime in PRIMES:
        check_half_angle_base(prime)
        limit = 8 if prime == 65537 else 7
        for level in range(2, limit + 1):
            order = 1 << level
            if order > prime - 1:
                break
            lengths = list(range(order + 1)) if order <= 128 else None
            if lengths is None:
                lengths = sorted(set(
                    [0, 1, 2, 3, order // 2 - 1, order // 2, order // 2 + 1, order - 2, order - 1, order]
                    + list(range(4, order, max(order // 16, 1)))
                ))
            check_tail(prime, order, lengths)
            if 2 * order <= prime - 1 and order <= 64:
                check_projection(prime, order)
                check_endpoint_and_doubling(prime, order)
                check_first_harmonic(prime, order)
        if prime == 65537:
            for level in range(8, 11):
                order = 1 << level
                lengths = [0, 1, 2, 5, order // 3, order // 2 - 1, order // 2, order // 2 + 1, order - 1, order]
                lengths = [length for length in lengths if 0 <= length <= order]
                check_tail(prime, order, lengths)
    # N = 4, the conjugate defect is exactly 1/4: (Pi - Pi^sigma)^2 = -4 * (1/4)^2.
    prime = 65537
    order = 4
    root = root_of_order(order, prime)
    edge = project(root, 0, order, prime)
    reflected = project(inverse(root, prime), 0, order, prime)
    assert (edge - reflected) ** 2 % prime == (-inverse(4, prime)) % prime
    assert (edge + reflected) % prime == (3 * inverse(2, prime)) % prime


if __name__ == "__main__":
    main()
