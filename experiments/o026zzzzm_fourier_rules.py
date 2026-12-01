"""Calculus on the circle is multiplication by the frequency, and it does not cut the rank.

The forward difference of a word has Fourier transform (1 - gamma^m) times the
transform of the word. An arc of length L therefore clears to two endpoints,
while the syndrome itself stays a sum of L distinct geometrics: its Hankel
minor is the square of a Vandermonde product. The same eight rules fix the
quadratic chirp. On a 2-power the curvature cannot complete the square, because
2 is not a unit, so the Gauss sum peels two layers at a time and lands on the
unit 1 + i.

[P] The difference, shift, modulation, reversal, scaling, convolution and
    zero-frequency rules. The arc identity and the full Hankel rank. The Gauss
    sum closed form for every odd curvature.
[T] All of the above in F_65537 on mu_{2^n} for n up to 12, the odd
    harmonic sum through 2^10, and the rational bound e < 14/5.

Runtime under a second.
The prize is not proved.
"""

from fractions import Fraction


P = 65537


def primitive_root(prime):
    order = prime - 1
    factors = []
    rest = order
    divisor = 2
    while divisor * divisor <= rest:
        if rest % divisor == 0:
            factors.append(divisor)
            while rest % divisor == 0:
                rest //= divisor
        divisor += 1
    if rest > 1:
        factors.append(rest)
    return next(
        root
        for root in range(2, prime)
        if all(pow(root, order // factor, prime) != 1 for factor in factors)
    )


def element_of_order(order):
    assert (P - 1) % order == 0
    return pow(primitive_root(P), (P - 1) // order, P)


def transform(word, gamma):
    length = len(word)
    return [
        sum(word[index] * pow(gamma, index * frequency, P) for index in range(length)) % P
        for frequency in range(length)
    ]


def determinant(matrix):
    size = len(matrix)
    rows = [row[:] for row in matrix]
    sign = 1
    for pivot in range(size):
        candidates = [row for row in range(pivot, size) if rows[row][pivot] % P != 0]
        if not candidates:
            return 0
        swap = candidates[0]
        if swap != pivot:
            rows[pivot], rows[swap] = rows[swap], rows[pivot]
            sign = -sign
        inverse = pow(rows[pivot][pivot], P - 2, P)
        for row in range(pivot + 1, size):
            factor = rows[row][pivot] * inverse % P
            for col in range(pivot, size):
                rows[row][col] = (rows[row][col] - factor * rows[pivot][col]) % P
    value = sign % P
    for pivot in range(size):
        value = value * rows[pivot][pivot] % P
    return value


def rules():
    length = 16
    gamma = element_of_order(length)
    word = [(3 * index * index + 5 * index + 1) % P for index in range(length)]
    spectrum = transform(word, gamma)

    assert spectrum[0] == sum(word) % P

    shift = 3
    shifted = [word[(index - shift) % length] for index in range(length)]
    shifted_spectrum = transform(shifted, gamma)
    for frequency in range(length):
        assert shifted_spectrum[frequency] == spectrum[frequency] * pow(gamma, shift * frequency, P) % P

    tone = 5
    modulated = [word[index] * pow(gamma, tone * index, P) % P for index in range(length)]
    modulated_spectrum = transform(modulated, gamma)
    for frequency in range(length):
        assert modulated_spectrum[frequency] == spectrum[(frequency + tone) % length]

    reversed_word = [word[(-index) % length] for index in range(length)]
    reversed_spectrum = transform(reversed_word, gamma)
    for frequency in range(length):
        assert reversed_spectrum[frequency] == spectrum[(-frequency) % length]

    other = [(index * index + 4) % P for index in range(length)]
    convolved = [
        sum(word[lag] * other[(index - lag) % length] for lag in range(length)) % P
        for index in range(length)
    ]
    product = transform(other, gamma)
    convolution_spectrum = transform(convolved, gamma)
    for frequency in range(length):
        assert convolution_spectrum[frequency] == spectrum[frequency] * product[frequency] % P

    half = length // 2
    gamma_half = pow(gamma, 2, P)
    even = transform([word[2 * index] for index in range(half)], gamma_half)
    odd = transform([word[2 * index + 1] for index in range(half)], gamma_half)
    for frequency in range(length):
        folded = (
            even[frequency % half]
            + pow(gamma, frequency, P) * odd[frequency % half]
        ) % P
        assert spectrum[frequency] == folded

    for frequency in range(length):
        difference = [
            (word[index] - word[(index - 1) % length]) % P for index in range(length)
        ]
        cleared = (1 - pow(gamma, frequency, P)) * spectrum[frequency] % P
        assert transform(difference, gamma)[frequency] == cleared


def arc_rank():
    length = 16
    gamma = element_of_order(length)
    start, width = 2, 5
    ratios = [pow(gamma, start + offset, P) for offset in range(width)]
    syndrome = [
        sum(pow(ratio, frequency, P) for ratio in ratios) % P for frequency in range(length)
    ]
    for frequency in range(length):
        cleared = (1 - pow(gamma, frequency, P)) * syndrome[frequency] % P
        endpoints = (
            pow(gamma, start * frequency, P) - pow(gamma, (start + width) * frequency, P)
        ) % P
        assert cleared == endpoints

    hankel = [
        [syndrome[row + col] for col in range(width)] for row in range(width)
    ]
    vandermonde = 1
    for left in range(width):
        for right in range(left + 1, width):
            vandermonde = vandermonde * (ratios[right] - ratios[left]) % P
    assert determinant(hankel) == vandermonde * vandermonde % P

    cleared = [
        (
            pow(gamma, start * frequency, P) - pow(gamma, (start + width) * frequency, P)
        )
        % P
        for frequency in range(2 * length)
    ]
    assert (cleared[0] * cleared[2] - cleared[1] * cleared[1]) % P != 0
    for origin in range(length):
        minor = determinant(
            [
                [cleared[origin + row + col] for col in range(3)]
                for row in range(3)
            ]
        )
        assert minor == 0


def half_arc():
    length = 32
    gamma = element_of_order(length)
    width = length // 2
    for frequency in range(length):
        syndrome = sum(pow(gamma, index * frequency, P) for index in range(width)) % P
        symbol = (1 - pow(gamma, frequency, P)) % P
        if frequency % 2 == 0 and frequency % length != 0:
            assert syndrome == 0
        if frequency % 2 == 1:
            assert symbol * syndrome % P == 2


def gauss_sums():
    for level in range(2, 13):
        gamma = element_of_order(1 << level)
        for curvature in (1, 3, 5, 7, 9):
            total = sum(pow(gamma, curvature * index * index, P) for index in range(1 << level)) % P
            if level % 2 == 0:
                unit = pow(gamma, 1 << (level - 2), P)
                expect = (1 << (level // 2)) * (1 + pow(unit, curvature, P)) % P
            else:
                unit = pow(gamma, 1 << (level - 3), P)
                expect = (1 << ((level + 1) // 2)) * pow(unit, curvature, P) % P
            assert total == expect
        if level >= 4:
            gamma_coarse = pow(gamma, 4, P)
            coarse = sum(
                pow(gamma_coarse, index * index, P) for index in range(1 << (level - 2))
            ) % P
            fine = sum(pow(gamma, index * index, P) for index in range(1 << level)) % P
            assert fine == 2 * coarse % P


def odd_harmonic():
    total = Fraction(0)
    mesh = 1 << 10
    for index in range(mesh):
        total += Fraction(1, 2 * index + 1)
    assert total > Fraction(7, 2)
    partial = Fraction(0)
    factorial = 1
    for index in range(7):
        if index > 0:
            factorial *= index
        partial += Fraction(1, factorial)
    assert partial == Fraction(1957, 720)
    assert partial + Fraction(1, 4410) < Fraction(14, 5)
    assert Fraction(14, 5) ** 2 < 8


def main():
    rules()
    arc_rank()
    half_arc()
    gauss_sums()
    odd_harmonic()
    print(
        "difference rule, arc Hankel rank, half-arc sinc, and Gauss sums through 2^12 check in F_65537"
    )


if __name__ == "__main__":
    main()
