"""Exact-order shells are gratings. A codeword hears only the Bragg peaks.

On the circle of order 2^v the elements of order exactly 2^m form one coset,
the odd half of the subgroup of order 2^m. Summing a wave around that coset
cancels unless the frequency is a multiple of the number of points. Those
frequencies are an octave comb, and the odd half contributes a minus sign
at every other tooth. A polynomial therefore sums over the shell as the
alternating sum of its octave coefficients. The same comb, scaled, is the
shell itself.

At rate 1/2 the generator shell meets the code in the constant wave alone.

[P] The shell, the comb, and the alternating sum.
[T] Every shell and every monomial through order 128, in F_17, F_97, F_257,
    F_641 and F_65537.

Runtime under a second.
The prize is not proved.
"""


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


def check(prime, order):
    root = element_of_order(prime, order)
    levels = order.bit_length() - 1
    domain = [pow(root, index, prime) for index in range(order)]
    inverse_order = pow(order, prime - 2, prime)
    for level in range(1, levels + 1):
        shell, step = shell_of_order(root, order, level, prime)
        assert len(set(shell)) == step
        subgroup = {pow(pow(root, order // (1 << level), prime), index, prime) for index in range(1 << level)}
        smaller = {pow(pow(root, order // step, prime), index, prime) for index in range(step)}
        assert set(shell) == subgroup - smaller
        for point in shell:
            assert pow(point, 1 << level, prime) == 1
            assert pow(point, step, prime) != 1
        for frequency in range(order):
            heard = sum(pow(point, frequency, prime) for point in shell) % prime
            if frequency % step == 0:
                sign = 1 if (frequency // step) % 2 == 0 else prime - 1
                assert heard == step * sign % prime
            else:
                assert heard == 0
        for point in domain:
            reconstructed = 0
            tooth = 1
            rotation = pow(point, (-step) % order, prime)
            for index in range(order // step):
                sign = 1 if index % 2 == 0 else prime - 1
                reconstructed = (reconstructed + sign * tooth) % prime
                tooth = tooth * rotation % prime
            reconstructed = reconstructed * step * inverse_order % prime
            assert reconstructed == (1 if point in set(shell) else 0)
        if level == levels:
            for frequency in range(order // 2):
                heard = sum(pow(point, frequency, prime) for point in shell) % prime
                assert heard == (step if frequency == 0 else 0)


def main():
    cells = (
        (17, 8),
        (17, 16),
        (97, 32),
        (257, 32),
        (257, 64),
        (641, 64),
        (641, 128),
        (65537, 64),
        (65537, 128),
    )
    for prime, order in cells:
        check(prime, order)


if __name__ == "__main__":
    main()
