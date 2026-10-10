"""o026hv -- periodicities of digit, sign and carry: octaves, depth, and wrapping (framework section 81).

Claims (levels 32, 64, 128 unless stated).
  (1) [P]/[T] the digit helix: u = zeta - 1 satisfies u^n = -2 * (unit), i.e. v(u^n) = n = v(2) and v(u^n + 2) > n: n digits deeper is one turn,
          the digit axis wraps with period n and pitch one factor of 2 (section 22).
  (2) [P]/[T] period times depth is the circle: the 2^a-th turn zeta_{2^a} (period 2^a, 1 <= a <= M + 1) has shift zeta_{2^a} - 1 of depth 2n / 2^a
          (v(zeta_{2^a} - 1) = 2^{v_2(2n/2^a)}): sign (period 2) at a turn, quarter turn at a click, eighth turn at a quarter click, ..., the
          generator zeta_{2n} (period 2n) at one tick.  period * depth = 2n for every a.
  (3) [P]/[T] carry costs follow the ruler: in the sign's carry matrix C_S[j][m] = (-1)^j C(j,m) 2^(j-m-1) the adjacent carry j -> j-1 has
          coefficient +-j, hence costs v_2(j) turns (0 at odd positions, a turns at j = 2^a times odd); a chain of adjacent carries from digit j
          down to 0 costs v_2(j!) = j - s_2(j) turns, the depth of 1/j! (why exp diverges, toolkit section 42), while the direct carry j -> 0 costs
          j - 1 turns.  Also S^2 = I forces C_S^2 = -(D C_S + C_S D)/2 with D = diag((-1)^j).
  (4) [P]/[T] the fold's period on the family: every chiral point satisfies x^(2^M) = -1 (the pole) and x^(2^(M+1)) = 1 (n = 2^M): the fold has
          period log_2(2n) = M + 1 on the family, reaching the pole one step before the end; every odd point visits a hole (an eighth root of
          unity) exactly once, at fold M - 2, and chirality decides which antipodal pair: k = 1 mod 4 lands on +-zeta_8, k = 3 mod 4 on +-zeta_8^3.
Runtime: seconds.
"""
import math
import sys

import sympy as sp

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def power(C, a, k):
    r = C.mono(0)
    for _ in range(k):
        r = C.mul(r, a)
    return r


def claims_12(n):
    C = Cyc(n)
    u = C.sub(C.mono(1), C.mono(0))
    un = power(C, u, n)
    assert C.val(un) == n and C.val(C.add(un, C.scal(2, C.mono(0)))) > n, "digit helix"
    M = n.bit_length() - 1
    for a in range(1, M + 2):
        period = 2 ** a
        z = C.mono(2 * n // period)
        depth = C.val(C.sub(z, C.mono(0)))
        assert depth == 2 * n // period and period * depth == 2 * n, (n, a, depth)
        assert power(C, z, period) == C.mono(0) and (period == 1 or power(C, z, period // 2) != C.mono(0))


def claim_3(D):
    S = sp.Matrix(D, D, lambda j, m: (-1) ** j * sp.binomial(j, m) * 2 ** (j - m) if m <= j else 0)
    Dg = sp.diag(*[(-1) ** j for j in range(D)])
    C = (S - Dg) / 2
    for j in range(1, D):
        assert C[j, j - 1] == (-1) ** j * j
        chain = math.prod(range(1, j + 1))
        assert v2(chain) == j - bin(j).count("1") == v2(math.factorial(j))
        if j >= 1:
            assert C[j, 0] == (-1) ** j * 2 ** (j - 1)
    assert C * C == -(Dg * C + C * Dg) / 2


def claim_4(n):
    C = Cyc(n)
    M = n.bit_length() - 1
    for k in range(1, 2 * n, 2):
        x = C.mono(k)
        assert power(C, x, 2 ** M) == C.scal(-1, C.mono(0)) and power(C, x, 2 ** (M + 1)) == C.mono(0)
        hole_times = [j for j in range(M + 1) if (2 ** j * k) % (n // 2) == n // 4]
        assert hole_times == [M - 2], (n, k, hole_times)
        hole = (2 ** (M - 2) * k) % (2 * n) // (n // 4)      # which eighth root: exponent of zeta_8
        assert (hole % 4 == 1) == (k % 4 == 1), (n, k, hole)


if __name__ == "__main__":
    import time

    t0 = time.time()
    for n in (32, 64, 128):
        claims_12(n)
        claim_4(n)
    claim_3(16)
    print("(1) u^n = -2 * unit: the digit axis wraps with period n and pitch one turn (32, 64, 128)")
    print("(2) the 2^a-th turn has period 2^a and shift depth 2n/2^a: period * depth = 2n for every turn")
    print("(3) adjacent carries cost v_2(j) turns (the ruler), the full chain costs v_2(j!) = j - s_2(j), the direct carry j - 1; C_S^2 = -(D C_S + C_S D)/2")
    print("(4) every odd point reaches the pole after M folds and 1 after M + 1, visiting a hole exactly once at fold M - 2; chirality decides the antipodal pair of holes")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
