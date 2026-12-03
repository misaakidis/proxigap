"""A locked spectrum is one dipole, and a small second difference leaves the first harmonic.

Weierstrass's uniqueness argument says that Fourier coefficients determine a
continuous function, because trigonometric polynomials are dense. On a finite
circle they are every function, so uniqueness is invertibility of the transform.
Read on the support of section 308, that is the converse of the sideband lock.

[P] If q divides n, q > 1, n is invertible, the transform vanishes off the
    classes 0 and 1 modulo q, and hat(qs) = -c hat(qs + 1), then the word is
    (x - c) times a function of x^q.
[P] The mode u(x) = x + x^{-1} on mu_n has second difference
    (zeta + zeta^{-1} - 2) u, and zeta + zeta^{-1} - 2 = zeta^{-1} (zeta - 1)^2.
    The complex size of the reciprocal is 1 / (4 sin^2(pi/n)). Under pi < 22/7
    and sin theta <= theta this exceeds 2^34 at order 2^20.
[T] Random locked spectra on mu_32, mu_64 and mu_128 invert to a dipole times a
    slow envelope. The second-difference identity holds on mu_64 in F_193.

Runtime under a second.
The prize is not proved.
"""

import random


def primitive(prime):
    factors = []
    rest = prime - 1
    divisor = 2
    while divisor * divisor <= rest:
        if rest % divisor == 0:
            factors.append(divisor)
            while rest % divisor == 0:
                rest //= divisor
        divisor += 1
    if rest > 1:
        factors.append(rest)
    for candidate in range(2, prime):
        if all(pow(candidate, (prime - 1) // factor, prime) != 1 for factor in factors):
            return candidate
    raise AssertionError(prime)


def root_of_order(prime, order):
    if (prime - 1) % order:
        raise AssertionError((prime, order))
    return pow(primitive(prime), (prime - 1) // order, prime)


def inverse(transform, zeta, order, prime):
    scale = pow(order, -1, prime)
    word = []
    for index in range(order):
        point = pow(zeta, index, prime)
        total = 0
        for frequency, value in enumerate(transform):
            total = (total + value * pow(point, frequency, prime)) % prime
        word.append(total * scale % prime)
    return word


def locked_word(prime, zeta, order, spacing, hole, seed):
    generator = random.Random(seed)
    coarse = [0] * order
    for step in range(order // spacing):
        coarse[spacing * step] = generator.randrange(prime)
    transform = [
        (coarse[(frequency - 1) % order] - hole * coarse[frequency]) % prime
        for frequency in range(order)
    ]
    word = inverse(transform, zeta, order, prime)
    group = [pow(zeta, index, prime) for index in range(order)]
    envelope = {}
    for point, value in zip(group, word):
        if point == hole:
            if value:
                raise AssertionError((order, spacing, hole, seed))
            continue
        slow = pow(point, spacing, prime)
        sample = value * pow((point - hole) % prime, -1, prime) % prime
        previous = envelope.setdefault(slow, sample)
        if previous != sample:
            raise AssertionError((order, spacing, hole, slow, previous, sample))
    return len(envelope)


def check_converse():
    cases = ((97, 32, 4), (193, 64, 8), (257, 128, 16))
    for prime, order, spacing in cases:
        zeta = root_of_order(prime, order)
        for hole in (0, 1, 2):
            for seed in range(4):
                count = locked_word(prime, zeta, order, spacing, hole, seed + 20 * hole + order)
                if count != order // spacing:
                    raise AssertionError((order, spacing, count))


def check_second_difference():
    prime = 193
    zeta = 11
    order = 64
    if pow(zeta, order, prime) != 1 or pow(zeta, order // 2, prime) == 1:
        raise AssertionError("zeta")
    lam = (zeta + pow(zeta, -1, prime) - 2) % prime
    closed = pow(zeta, -1, prime) * (zeta - 1) ** 2 % prime
    if lam != closed:
        raise AssertionError((lam, closed))
    for index in range(order):
        point = pow(zeta, index, prime)
        mode = (point + pow(point, -1, prime)) % prime
        forward = pow(zeta, index + 1, prime)
        backward = pow(zeta, index - 1, prime)
        neighbour = (forward + pow(forward, -1, prime) + backward + pow(backward, -1, prime)) % prime
        second = (neighbour - 2 * mode) % prime
        if second != lam * mode % prime:
            raise AssertionError((index, second, lam * mode % prime))
    # pi < 22/7 and sin theta <= theta give gain >= n^2 * 49/1936 > 2^34 at n = 2^20.
    if (1 << 40) * 49 <= (1 << 34) * 1936:
        raise AssertionError("gain")


def main():
    check_converse()
    check_second_difference()
    print("fourier uniqueness ok")


if __name__ == "__main__":
    main()
