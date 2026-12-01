"""The allowance sits between four and eight clique layers.

The logarithm of the chord product on the circle is the Abel sum of
-sum e^{2 pi i k x}/k. Stirling's series then reads the clique binomial
through sqrt(2 pi n) (n/e)^n. The powers of e cancel, because 63 + 65 = 128,
and one factor of sqrt(2 pi) remains. With 8/3 < pi < 4 the resulting
integer inequalities place the BLS12-381 allowance strictly between
4 * C(128, 63) and 8 * C(128, 63). The ternary count 3^82 lies above
the allowance.

[P] Stirling's bounds from the monotone sequences s_n and t_n, and the
    two squared comparisons.
[T] The exact binomial lies in the same window, and 3^82 * 2^128 > r.

Runtime under a second.
The prize is not proved.
"""

R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001


def binomial(n, k):
    result = 1
    for i in range(k):
        result = result * (n - i) // (i + 1)
    return result


def stirling_integers():
    # 2^2058 * exp(1/768) < r^2 * 63^126 * 65^130 * pi * 4095,
    # with exp(1/768) < 590593/589824 and pi > 8/3.
    left = (1 << 2058) * 590593 * 3
    right = R * R * pow(63, 126) * pow(65, 130) * 8 * 4095 * 589824
    assert left < right
    # 2^2060 * exp(-64/12285) > r^2 * 63^126 * 65^130 * pi * 4095,
    # with exp(-64/12285) > 12221/12285 and pi < 4.
    left = (1 << 2060) * 12221
    right = R * R * pow(63, 126) * pow(65, 130) * 4 * 4095 * 12285
    assert left > right


def exact_window():
    clique = binomial(128, 63)
    assert (4 * clique) << 128 < R < (8 * clique) << 128
    assert (3**82) << 128 > R


def polynomial_identity():
    # 120 n^5 (n+1) times the upper Taylor gap equals n^2 - 21n - 12.
    # 24 n^4 times the lower Taylor gap equals 2n^2 - 2n - 3.
    from fractions import Fraction

    for n in (2, 22, 63, 65, 128):
        step = Fraction(1, n)
        upper = step - step**2 / 2 + step**3 / 3 - step**4 / 4 + step**5 / 5
        upper_gap = 1 + Fraction(1, 12 * n * (n + 1)) - (2 * n + 1) * upper / 2
        assert 120 * n**5 * (n + 1) * upper_gap == n * n - 21 * n - 12
        lower = step - step**2 / 2 + step**3 / 3 - step**4 / 4
        lower_gap = (2 * n + 1) * lower / 2 - 1
        assert 24 * n**4 * lower_gap == 2 * n * n - 2 * n - 3
        assert 2 * n * n - 2 * n - 3 > 0


def main():
    polynomial_identity()
    stirling_integers()
    exact_window()
    print("o026zzzzg ok")
    print("the allowance is strictly between 4 and 8 times C(128, 63)")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
