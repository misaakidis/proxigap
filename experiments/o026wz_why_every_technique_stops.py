"""o026wz: the unproved window and the stopping exponent of every technique (notes/CONDITIONAL_THEOREM_20261022.md 9.21).

Let beta = m b / d be the constraint bits per spin in the odd sector (kappa = beta / log2 3).  Claims [P]:
  1. Heights decide B at a level iff beta > (1/2) log2 d (N(T) <= d^(d/2) against p^m); the Fourier/LLT methods decide the count iff
     beta < log2 3 (easy phase); so the unproved window is log2 3 < beta < (1/2) log2 d, of width (1/2) log2(d/9) bits per spin, empty iff
     d <= 9 * 2^(2 beta) ... and the two edges coincide with the prize's beta = 254.857/64 = 3.982 exactly at d = 2^(2 beta) = 250 = p^(1/32).
  2. kappa_heights(d) = log2(d)/(2 log2 3) is 2.52, 2.84, 3.15, 6.31, 9.78 at d = 256, 512, 1024, 2^20, 2^31 against the prize kappa 2.513:
     ratios 1.00 (knife edge), 1.13, 1.26, 2.51, 3.89 (the top-level factor 3.9 of 9.2).
  3. The second moment over directions bounds #bad by 3^(d/2) and never by 0 (half the margin), for every m in the hard phase for B'.

Runtime: under 1 s.
"""
import math

LOG2R = 254.857
L3 = math.log2(3)


def main():
    beta = LOG2R / 64
    assert abs(beta - 3.982) < 1e-3 and abs(beta / L3 - 2.513) < 1e-3
    assert abs(2 ** (2 * beta) - 250.0) < 0.5 and abs(2 ** (LOG2R / 32) - 249.7) < 0.1
    for d, kh, ratio in ((256, 2.52, 1.00), (512, 2.84, 1.13), (1024, 3.15, 1.26), (2 ** 20, 6.31, 2.51), (2 ** 31, 9.78, 3.89)):
        k = math.log2(d) / (2 * L3)
        assert abs(k - kh) < 0.01 and abs(k / 2.513 - ratio) < 0.01, (d, k)
    # heights decide iff beta > (1/2) log2 d: at d = 128 yes, at d = 256 not quite (the 9.2 residue), at d >= 512 no
    assert beta > 0.5 * math.log2(128) and beta < 0.5 * math.log2(256) and beta < 0.5 * math.log2(512)
    # the Fourier edge: beta > log2 3 at every level (hard phase everywhere)
    assert beta > L3
    # width of the window in bits per spin
    for d in (512, 1024, 2 ** 31):
        assert abs((0.5 * math.log2(d) - L3) - 0.5 * math.log2(d / 9)) < 1e-9
    # second moment: Cauchy-Schwarz bound 3^(d/2), independent of m
    d = 512
    assert math.log2(math.sqrt(3 ** d)) == 0.5 * d * L3
    print("beta(prize) = %.3f bits/spin; window (log2 3, log2(d)/2) = (%.3f, %.2f) at d = 512, width (1/2) log2(d/9) = %.2f" % (beta, L3, 0.5 * math.log2(512), 0.5 * math.log2(512 / 9)))
    print("kappa_heights/kappa_prize:", {d: round(math.log2(d) / (2 * L3) / 2.513, 2) for d in (256, 512, 1024, 2 ** 20, 2 ** 31)})
    print("o026wz: the unproved window and the stopping exponents verified")


if __name__ == "__main__":
    main()
