"""The logarithm of an exact-order shell is one harmonic comb.

The elements of order 2^m multiply to the polynomial 1 + X^{2^{m-1}}.
Its formal logarithm is the octave comb of section 301 with amplitudes 1/k
and no constant term. At the prize the allowance is the logarithm of the
scalar minus 128, and the distance from capacity is the reciprocal of the
block count next to that allowance.

[P] The product and the series.
[T] The product through order 64, the series through degree 24, and the
    integer margin of C(128, 62) against the BLS12-381 scalar.

Runtime under a second.
The prize is not proved.
"""

from fractions import Fraction
import cmath


def element_of_order(prime, order):
    for base in range(2, prime):
        root = pow(base, (prime - 1) // order, prime)
        if pow(root, order, prime) == 1 and pow(root, order // 2, prime) != 1:
            return root
    raise RuntimeError("no element of the requested order")


def shell_of_order(root, order, level, prime):
    step = 1 << (level - 1)
    generator = pow(root, order // (1 << level), prime)
    return [pow(generator, 2 * index + 1, prime) for index in range(step)], step


def check_product(prime, order):
    root = element_of_order(prime, order)
    levels = order.bit_length() - 1
    samples = [0, 1, 2, 3, root, pow(root, 3, prime)]
    for level in range(1, levels + 1):
        shell, step = shell_of_order(root, order, level, prime)
        for sample in samples:
            product = 1
            for point in shell:
                product = product * (1 - point * sample) % prime
            assert product == (1 + pow(sample, step, prime)) % prime


def check_series(degree):
    logarithm = [Fraction(0)] * (degree + 1)
    for index in range(1, degree + 1):
        sign = 1 if index % 2 == 1 else -1
        logarithm[index] = Fraction(sign, index)
    negative = [-term for term in logarithm]
    exponential = [Fraction(0)] * (degree + 1)
    exponential[0] = Fraction(1)
    term = [Fraction(0)] * (degree + 1)
    term[0] = Fraction(1)
    for index in range(1, degree + 1):
        folded = [Fraction(0)] * (degree + 1)
        for left in range(degree + 1):
            if term[left] == 0:
                continue
            for right in range(degree + 1 - left):
                folded[left + right] += term[left] * negative[right]
        term = [value / index for value in folded]
        for power in range(degree + 1):
            exponential[power] += term[power]
    product = [Fraction(0)] * (degree + 1)
    for power in range(degree + 1):
        product[power] += exponential[power]
        if power >= 1:
            product[power] += exponential[power - 1]
    assert product[0] == 1
    assert all(value == 0 for value in product[1:])


def check_branch():
    for level in range(1, 7):
        step = 1 << (level - 1)
        root = cmath.exp(2j * cmath.pi / (1 << level))
        shell = [root ** (2 * index + 1) for index in range(step)]
        sample = 0.3 + 0.1j
        heard = sum(cmath.log(1 - point * sample) for point in shell)
        series = cmath.log(1 + sample ** step)
        assert abs(heard - series) < 1e-9


def bls_scalar():
    base = -0xD201000000010000
    return base ** 4 - base ** 2 + 1


def binomial(length, choose):
    choose = min(choose, length - choose)
    value = 1
    for index in range(choose):
        value = value * (length - index) // (index + 1)
    return value


def check_allowance():
    prime = bls_scalar()
    assert prime.bit_length() == 255
    safe = binomial(128, 62)
    assert 4 * safe << 128 < prime < 8 * safe << 128
    attack = binomial(256, 126)
    assert attack.bit_length() - 1 >= 251
    assert 127 * 8193 < (1 << 20) < 128 * 8193


def main():
    for prime, order in (
        (17, 8),
        (17, 16),
        (97, 32),
        (257, 64),
        (641, 64),
        (65537, 64),
    ):
        check_product(prime, order)
    check_series(24)
    check_branch()
    check_allowance()


if __name__ == "__main__":
    main()
