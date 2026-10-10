"""o026hh -- apotome, binomial and the tangent numbers: the 2-adic depth of the tangent's coefficients is Kummer's carry count, so modulo 2 the
tangent is the fold sum (framework section 68).

Claims.
  (1) [P] classical / [T]: Euclid's apotome sqrt2 - 1 is tan(pi/8) and the binomial sqrt2 + 1 = cot(pi/8) is the Pell unit of Z[sqrt2]; exact in
          Z[zeta_16] with sqrt2 = zeta_8 + zeta_8^-1.  The second-order binomial cot(pi/16) = 1 + sqrt2 + sqrt(4 + 2 sqrt2) is the first nested radical of
          the fold tower (numerically to 50 digits).
  (2) [P] classical (von Staudt-Clausen, Kummer) / [T]: with tan x = sum_m t_m x^(2m-1), t_m = (-1)^(m-1) 4^m (4^m - 1) B_2m / (2m)!, the 2-adic valuation is
          v_2(t_m) = s_2(m) - 1, the binary digit sum of m minus one (m <= 24); the cotangent coefficients c_m = t_m/(1 - 4^m) have the same valuations.
          Hence t_m is a 2-adic unit iff m is a power of two, and
              tan x = x + x^3 + x^7 + x^15 + ...  (mod 2),   x tan x = F(x^2) with F(y) = y + y^2 + y^4 + ... the fold sum, F(y^2) = F(y) - y,
          and x cot x = 1 + F(x^2) (mod 2), so cot x - tan x = 1/x (mod 2), consistent with the exact rung identity cot x - tan x = 2 cot 2x.
  (3) [P] classical (Lambert) / [T]: tan x = x/(1 - x^2/(3 - x^2/(5 - ...))) has odd partial denominators, so every convergent is a 2-adically integral
          rational function; the 12-level convergent reproduces the series to x^15.
Runtime: seconds.
"""
import math
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def bernoulli(N):
    B = [Fraction(0)] * (N + 1)
    B[0] = Fraction(1)
    for m in range(1, N + 1):
        B[m] = -sum(Fraction(math.comb(m + 1, j)) * B[j] for j in range(m)) / (m + 1)
    return B


def claim_1():
    C = Cyc(8)                      # Z[zeta_16]
    z8 = C.mono(2)                  # zeta_8
    I = C.mono(4)
    sqrt2 = C.add(z8, C.mono(-2))
    assert C.mul(sqrt2, sqrt2) == C.scal(2, C.mono(0))
    # tan(pi/8) = -i (zeta_16 - zeta_16^-1)/(zeta_16 + zeta_16^-1): check tan * (2cos) = 2 sin with tan = sqrt2 - 1
    s, c = C.mul(C.scal(-1, I), C.sub(C.mono(1), C.mono(-1))), C.add(C.mono(1), C.mono(-1))
    assert C.mul(C.sub(sqrt2, C.mono(0)), c) == s and C.mul(C.add(sqrt2, C.mono(0)), s) == c
    import sympy as sp
    assert abs(sp.N(sp.cot(sp.pi / 16) - (1 + sp.sqrt(2) + sp.sqrt(4 + 2 * sp.sqrt(2))), 60)) < sp.Float("1e-50")


def claim_2():
    B = bernoulli(50)
    val = lambda q: v2(q.numerator) - v2(q.denominator)
    for m in range(1, 25):
        t = (-1) ** (m - 1) * Fraction(4 ** m * (4 ** m - 1)) * B[2 * m] / math.factorial(2 * m)
        c = t / (1 - 4 ** m)
        assert val(t) == val(c) == bin(m).count("1") - 1, m
        assert (val(t) == 0) == (m & (m - 1) == 0)


def claim_3():
    import sympy as sp
    x = sp.symbols("x")
    cf = sp.Integer(0)
    for k in range(12, 0, -1):
        cf = x ** 2 / (2 * k + 1 - cf)
    cf = sp.cancel(x / (1 - cf))
    num, den = sp.fraction(cf)
    assert all(int(sp.Poly(den, x).LC()) % 2 and all(abs(c.q) % 2 == 1 for c in sp.Poly(num, x).all_coeffs() + sp.Poly(den, x).all_coeffs()) for _ in (0,))
    ser = sp.series(cf, x, 0, 16).removeO()
    assert sp.expand(ser - sp.series(sp.tan(x), x, 0, 16).removeO()) == 0


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) tan(pi/8) = sqrt2 - 1 (apotome), cot(pi/8) = sqrt2 + 1 (binomial, Pell unit); cot(pi/16) = 1 + sqrt2 + sqrt(4 + 2 sqrt2)")
    claim_2()
    print("(2) v_2(t_m) = v_2(c_m) = s_2(m) - 1 for m <= 24: tan x = x + x^3 + x^7 + x^15 + ... mod 2, the fold sum")
    claim_3()
    print("(3) Lambert's continued fraction: odd partial denominators, convergents 2-integral, matches the series to x^15")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
