"""The half-factorial is the margin between 130 blocks and 131.

(-1/2)! = Gamma(1/2) = sqrt(pi), by writing the square of the Gaussian
integral in polar coordinates. The same circle constant is the Wallis
constant of the central binomial:

    4^n / sqrt(pi (n + 1/2)) < C(2n, n) < 4^n / sqrt(pi n).

The quarter disk gives 8/3 < pi < 4. At n = 65 those cruder bounds are
already enough: C(130, 65) * 2^128 lies under the BLS12-381 scalar, and
C(131, 65) * 2^128 lies over it. The pure power 4^65 * 2^128 = 2^258 lies
over the scalar, so the square root is the whole margin.

[P] The sandwich and the two comparisons.
[T] The squared integer forms, and the same inequalities for n = 1..40.

Runtime under a second.
The prize is not proved.
"""

R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001


def central(n):
    result = 1
    for k in range(1, n + 1):
        result = result * (n + k) // k
    return result


def wallis_shape(limit):
    """The closed bounds with 8/3 < pi < 4, squared clear of roots."""
    for n in range(1, limit + 1):
        value = central(n)
        # C(2n, n) < 4^n / sqrt((8/3) n)
        assert value * value * 8 * n < 3 * (1 << (4 * n))
        # C(2n, n) > 4^n / sqrt(4 * (n + 1/2))
        assert value * value * (2 * n + 1) > (1 << (4 * n - 1))


def scalar_crossing():
    # 2^258 / sqrt((8/3) * 65) < R, squared:
    # 2^514 * 3 < 130 * R^2.
    assert (1 << 514) * 3 < 130 * R * R
    # 2^258 * 131 / (66 * sqrt(262)) > R, squared:
    # 2^516 * 131^2 > R^2 * 66^2 * 262.
    assert (1 << 516) * 131 * 131 > R * R * 66 * 66 * 262
    # The pure power has no square root, and it sits over the scalar.
    assert (1 << 258) > R
    # The same upper bound at n = 64: 3 * 2^503 < R^2.
    assert 3 * (1 << 503) < R * R


def main():
    wallis_shape(40)
    scalar_crossing()
    print("o026zzzzf ok")
    print("C(130, 65) * 2^128 is under the scalar and C(131, 65) * 2^128 is over it")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
