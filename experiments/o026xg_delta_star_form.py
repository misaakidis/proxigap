"""o026xg: the safety statement in the prize's variable delta* (notes/STARK_SAFETY_20261024.md 9).

With beta = (1 - rho - delta) b, every threshold of the chain becomes a bound on delta.  At BLS12-381 (b = 254.857), lambda = 128, rho = 1/2:
  Johnson (known, any field)                         delta <= 1 - sqrt(rho)                        = 0.2929
  proved at every level by heights                   delta <= 1 - rho - log2(N/2)/(2b)             = 0.4392 (N = 2^32), 0.4549 (2^24), 0.4627 (2^20), 0.4706 (2^16)
  proved or 2^128-protected, classical               delta <= 1 - rho - 4.5/b                      = 0.4823
  proved or 2^128-protected, quantum                 delta <= 1 - rho - 5/b                        = 0.4804
  conjectured frontier (Conjecture B / Assumption SR) delta* = 1 - rho - c*(rho)/(2(b - lambda))     = 0.4844, c*(1/2) = 3.96
  unconditional attack [P]                           delta* <= 1 - rho - H(rho)/(b - lambda)       = 0.4921
The unprotected sliver at BLS12-381 is delta in (0.4823, 0.4844), width 0.002.  The protection threshold at the first open level does not
depend on beta inside one level (the lightest accident 2^(2 beta) and the determinant 2^beta scale together), so the classical threshold is the
level step at beta = 4.5 and the quantum one the step at beta = 5.

Runtime: under 1 s.
"""
import math

B = 254.857
LAM = 128
CSTAR = 3.96


def H(r):
    return -r * math.log2(r) - (1 - r) * math.log2(1 - r)


def main():
    rho = 0.5
    assert abs((1 - math.sqrt(rho)) - 0.2929) < 1e-4
    for N, val in ((2 ** 32, 0.4392), (2 ** 24, 0.4549), (2 ** 20, 0.4627), (2 ** 16, 0.4706)):
        assert abs((1 - rho - math.log2(N / 2) / (2 * B)) - val) < 1e-4, N
    assert abs((1 - rho - 4.5 / B) - 0.4823) < 1e-4 and abs((1 - rho - 5 / B) - 0.4804) < 1e-4
    assert abs((1 - rho - CSTAR / (2 * (B - LAM))) - 0.4844) < 1e-4
    assert abs((1 - rho - H(rho) / (B - LAM)) - 0.4921) < 1e-4
    assert 0.4392 < 0.4823 < 0.4844 < 0.4921
    # beta-invariance of the first-open-level cost inside a level: both sides scale by 2^beta
    assert abs(math.sqrt(2 ** (2 * 4.6)) / 2 ** 4.6 - 1) < 1e-12
    print("delta at rho = 1/2, BLS12-381: Johnson 0.2929 < proved 0.4392 (N = 2^32) < protected 0.4823 (classical) / 0.4804 (quantum) < conjectured 0.4844 < attack 0.4921")
    print("o026xg: delta-star form verified")


if __name__ == "__main__":
    main()
