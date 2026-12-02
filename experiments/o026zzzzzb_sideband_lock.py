"""The hole locks the two sidebands of a slow envelope.

A word (x - c) f(x^q) radiates only into the residue classes 0 and 1
modulo q, and the two classes carry the same coarse transform:

    hat(q s) = -c * hat(q s + 1).

The four-term kernel therefore cancels every complete pair when c = 1.
On mu_64 the rate-1/2 window keeps two taps, and a pure coarse tone
advances by that tone.

[P] hat(qs) = -c hat(qs + 1), with both sides zero off those two classes.
[P] For c = 1 the length-9 window at the top of the syndrome retains only
    the taps four apart, and a delta at a coarse label chi satisfies
    u_{i+2} = chi u_i.
[T] The lock on mu_64, mu_32 and mu_128, for several holes and spacings,
    and the register on all eight coarse tones of mu_64.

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


def lock(prime, zeta, order, spacing, hole, samples):
    if pow(zeta, order, prime) != 1 or pow(zeta, order // 2, prime) == 1:
        raise AssertionError(order)
    group = [pow(zeta, index, prime) for index in range(order)]
    labels = sorted({pow(point, spacing, prime) for point in group})
    for sample in range(samples):
        generator = random.Random(sample + 10 * spacing + hole)
        envelope = {label: generator.randrange(prime) for label in labels}
        word = {
            point: ((point - hole) % prime) * envelope[pow(point, spacing, prime)] % prime
            for point in group
        }
        transform = [
            sum(word[pow(zeta, index, prime)] * pow(zeta, (-index * frequency) % order, prime) for index in range(order))
            % prime
            for frequency in range(order)
        ]
        for frequency, value in enumerate(transform):
            if value and frequency % spacing not in (0, 1):
                raise AssertionError((order, spacing, hole, frequency))
        for step in range(order // spacing):
            base = transform[(spacing * step) % order]
            side = transform[(spacing * step + 1) % order]
            if base != (-hole * side) % prime:
                raise AssertionError((order, spacing, hole, step, base, side))


def model_register():
    prime = 193
    zeta = 11
    order = 64
    spacing = 8
    half = order // 2
    kernel = 4
    window = 9
    start = 23
    degree = 6
    group = [pow(zeta, index, prime) for index in range(order)]
    labels = sorted({pow(point, spacing, prime) for point in group})
    if labels != [1, 9, 43, 81, 112, 150, 184, 192]:
        raise AssertionError(labels)

    def taps(envelope):
        word = {
            point: ((point - 1) % prime) * envelope[pow(point, spacing, prime)] % prime
            for point in group
        }
        syndrome = []
        for index in range(half):
            shift = half + index
            syndrome.append(
                sum(word[point] * pow(point, (-shift) % order, prime) for point in group) % prime
            )
        geometric = [1] * kernel
        columns = []
        for step in range(degree):
            locator = [0] * (kernel * step) + geometric
            column = []
            for pos in range(start, start + window):
                column.append(
                    sum(
                        coeff * syndrome[pos - index]
                        for index, coeff in enumerate(locator)
                        if 0 <= pos - index < len(syndrome)
                    )
                    % prime
                )
            columns.append(column)
        return columns

    def alive(columns):
        rows = []
        for row in range(window):
            if any(column[row] for column in columns):
                rows.append(row)
        return rows

    generator = random.Random(0)
    for _sample in range(8):
        envelope = {label: generator.randrange(prime) for label in labels}
        columns = taps(envelope)
        if alive(columns) not in ([], [1, 5]):
            raise AssertionError(alive(columns))
        if alive(columns) == [1, 5]:
            for index in range(1, degree):
                if columns[index][5] != columns[index - 1][1]:
                    raise AssertionError(index)

    for label in labels:
        envelope = {other: int(other == label) for other in labels}
        columns = taps(envelope)
        if alive(columns) != [1, 5]:
            raise AssertionError(label)
        sequence = [columns[0][5]] + [column[1] for column in columns]
        for index in range(len(sequence) - 2):
            if sequence[index + 2] != (label * sequence[index]) % prime:
                raise AssertionError((label, sequence))

    constant = taps({label: 1 for label in labels})
    if any(any(column) for column in constant):
        raise AssertionError(constant)


def main():
    cases = [
        (193, 11, 64, (4, 8, 16)),
        (257, root_of_order(257, 128), 128, (8, 16)),
        (97, root_of_order(97, 32), 32, (4, 8)),
    ]
    for prime, zeta, order, spacings in cases:
        group = [pow(zeta, index, prime) for index in range(order)]
        for spacing in spacings:
            for hole in (0, 1, group[3], group[order // 3]):
                lock(prime, zeta, order, spacing, hole % prime, 4)
    model_register()
    print("sideband lock ok")


if __name__ == "__main__":
    main()
