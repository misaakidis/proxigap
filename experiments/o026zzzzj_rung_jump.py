"""The series at the critical rung terminates. The tail is a second copy.

Removing one point from a clique replaces the binomial 1 - z^M by the partial
geometric sum (1 - z^M)/(1 - z). The infinite series 1/(1 - z) has the same
pole, and the remainder after M terms is z^M/(1 - z), a second copy of the
same series. At every other M-th root the partial sum is 0 and the tail holds
the whole value. Off-multiple power sums jump from 0 to one root of unity.

The truncated coefficients alpha^j for j < M and 0 afterwards have Hankel
rank 1 on every window that stays below degree M. The first minor that sees
degree M equals -alpha^(2M-2), a unit.

At the prize parameters the disagreement size is 63 * 8192 at rung 8192 and
one less at rung 8193. The binomial coefficient changes by the rational factor
516096/532481 across that step.

[P] The remainder identity, the vanishing of the partial sum on the clique,
    the power-sum jump, and the Hankel minor.
[T] The same identities over a prime field, the block ratios, and the prize
    arithmetic.

Runtime under a second.
The prize is not proved.
"""

from fractions import Fraction


def remainder_identity():
    modulus = 16
    for value in (Fraction(0), Fraction(2), Fraction(-3, 5), Fraction(7, 4)):
        partial = sum(value**j for j in range(modulus))
        assert partial == (1 - value**modulus) / (1 - value)
        tail = value**modulus / (1 - value)
        assert partial + tail == 1 / (1 - value)


def clique_sums():
    # F_97 contains mu_32. The partial sum is 0 at every nontrivial 32nd root
    # and equals 32 at 1.
    prime, modulus = 97, 32
    roots = [value for value in range(prime) if pow(value, modulus, prime) == 1]
    assert len(roots) == modulus
    for root in roots:
        partial = sum(pow(root, j, prime) for j in range(modulus)) % prime
        if root == 1:
            assert partial == modulus % prime
        else:
            assert partial == 0
            assert pow(root, modulus, prime) == 1


def power_sum_jump():
    prime, modulus = 97, 32
    clique = [value for value in range(1, prime) if pow(value, modulus, prime) == 1]
    hole = clique[0]
    for frequency in range(modulus):
        full = modulus % prime if frequency % modulus == 0 else 0
        punctured = sum(pow(point, frequency, prime) for point in clique if point != hole) % prime
        assert punctured == (full - pow(hole, frequency, prime)) % prime
        if frequency % modulus != 0:
            assert punctured == (-pow(hole, frequency, prime)) % prime
            assert punctured != 0


def hankel_minor():
    slope = Fraction(2, 1)
    modulus = 8
    coefficients = [slope**j for j in range(modulus)] + [Fraction(0), Fraction(0)]
    for index in range(modulus - 2):
        assert (
            coefficients[index] * coefficients[index + 2] - coefficients[index + 1] ** 2 == 0
        )
    assert coefficients[modulus - 2] * coefficients[modulus] - coefficients[modulus - 1] ** 2 == -(
        slope ** (2 * modulus - 2)
    )


def block_break():
    # f(W) = (1 - 2W)(1 - 3W) multiplies the geometric block of length 4.
    modulus = 4
    folded = (1, -5, 6)
    coefficients = [factor for factor in folded for _ in range(modulus)]
    for block, _factor in enumerate(folded):
        for offset in range(modulus - 1):
            assert coefficients[block * modulus + offset + 1] == coefficients[block * modulus + offset]
    assert coefficients[modulus] != coefficients[modulus - 1]
    assert Fraction(coefficients[modulus], coefficients[modulus - 1]) == Fraction(-5, 1)


def prize_arithmetic():
    period = 8192
    half = 1 << 19
    length = 1 << 20
    assert half - period == 63 * period
    assert half - (period + 1) == 63 * period - 1
    agreement = half + period
    ratio = Fraction(length - agreement, agreement + 1)
    assert ratio == Fraction(516096, 532481)
    assert Fraction(1, 2) < ratio < 1


def main():
    remainder_identity()
    clique_sums()
    power_sum_jump()
    hankel_minor()
    block_break()
    prize_arithmetic()
    print("o026zzzzj ok")
    print("the geometric series terminates at the clique, and the next coefficient breaks the ratio")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
