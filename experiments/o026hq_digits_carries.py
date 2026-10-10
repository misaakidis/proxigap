"""o026hq -- tangent and cotangent on digits: convergence, Kummer's carries, the squaring carry one turn down, and the excess as the agreement
depth of the two Pell angles (framework section 76).

Claims.
  (1) [P] classical / [T]: tan x = sum t_m x^(2m-1) and cot x = 1/x - sum c_m x^(2m-1) have v_2(t_m) = v_2(c_m) = v_2(C(2m, m)) - 1 = (number of carries
          in the binary addition m + m) - 1 (Kummer; m <= 20).  The coefficients at m = 2^j are units, so both series converge exactly for v(x) > 0
          and diverge at every unit: the chiral angles and slopes (units) are outside, the doubled fold-plane angle (depth >= n) is inside.
  (2) [P]/[T] the squaring carry: in K = Q_2(zeta_{n/2}) with e = n/4, for a unit a and u = 1 + pi^j a, u^2 = 1 + pi^(2j) a^2 + 2 pi^j a, so
          v_K(u^2 - 1) = min(2j, e + j): Frobenius doubles the digit position (a shift, no carry) and the cross term is the carry, displaced by exactly
          one turn; the two meet at j = e, the boundary of the square-class dichotomy (sections 65, 66, 71).  Checked at e = 8, 16.
  (3) [T] every Pell vector q = A + zeta_n B has equal channel depths, v(A) = v(B) (all 1792 five- and 1024 seven-point configurations at level 32,
          samples at 64), and cancels between its channels by c(q) = v(q) - v(A) = 2 throughout level 32 (> 0 at 64): the Pell vector sits on the
          diagonal of the fold plane, its own hole.  So u = q/sigma q - 1 = 2 zeta_n B / sigma q has depth n - 2 < n, the log's leading term is u^2/2,
          and the doubled angle Theta(q) = log(eps q/sigma q) has depth 2(n - 2) - n = n - 4 at level 32.
  (4) [P]/[T] angle subtraction: Z/sigma Z = -(q~2/sigma q~2)(sigma q_1/q_1), so Theta(Z) = Theta(q~2) - Theta(q_1) exactly (2-adic logs add, torsion
          has log 0), and with o026hp
              n + excess = v(Theta(q~2) - Theta(q_1)):
          the excess over the tie is the number of digits beyond the first turn in which the two Pell angles agree.  The digit operation of the
          certificate is the subtraction of two 2-adic angles, and the carry is their cancellation.  Exact logs at level 32, five and seven points.
Runtime: about 30 s.
"""
import itertools
import math
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords, sigma  # noqa: E402
from o026gy_parity_law import divide  # noqa: E402
from o026hp_doubled_angle import mulf, val_frac  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def bernoulli(N):
    B = [Fraction(0)] * (N + 1)
    B[0] = Fraction(1)
    for m in range(1, N + 1):
        B[m] = -sum(Fraction(math.comb(m + 1, j)) * B[j] for j in range(m)) / (m + 1)
    return B


def claim_1():
    B = bernoulli(42)
    for m in range(1, 21):
        t = (-1) ** (m - 1) * Fraction(4 ** m * (4 ** m - 1)) * B[2 * m] / math.factorial(2 * m)
        c = t / (1 - 4 ** m)
        carries = v2(math.comb(2 * m, m))
        assert v2(t.numerator) - v2(t.denominator) == v2(c.numerator) - v2(c.denominator) == carries - 1 == bin(m).count("1") - 1
    assert [m for m in range(1, 21) if v2(math.comb(2 * m, m)) == 1] == [1, 2, 4, 8, 16]


def power(C, a, k):
    r = C.mono(0)
    for _ in range(k):
        r = C.mul(r, a)
    return r


def claim_2():
    for e in (8, 16):
        CK = Cyc(e)
        pi = CK.sub(CK.mono(1), CK.mono(0))
        a = CK.add(CK.add(CK.mono(0), CK.mono(1)), CK.mono(3))     # 1 + zeta + zeta^3, a unit
        assert CK.val(a) == 0
        for j in range(1, 2 * e + 2):
            u = CK.add(CK.mono(0), CK.mul(power(CK, pi, j), a))
            v = CK.val(CK.sub(CK.mul(u, u), CK.mono(0)))
            if j != e:
                assert v == min(2 * j, e + j), (e, j, v)
            else:
                assert v >= 2 * e, (e, j, v)


def theta(C, q):
    r = divide(C, q, sigma(C, q))
    one = [Fraction(1)] + [Fraction(0)] * (C.n - 1)
    vp = val_frac(C, [a - b for a, b in zip(r, one)])
    vm = val_frac(C, [a + b for a, b in zip(r, one)])
    eps = 1 if (vp or 0) >= (vm or 0) else -1
    u = [eps * a - b for a, b in zip(r, one)]
    out = [Fraction(0)] * C.n
    uk = one[:]
    for k in range(1, 15):
        uk = mulf(C, uk, u)
        out = [l + Fraction((-1) ** (k + 1), k) * c for l, c in zip(out, uk)]
    return eps, out


def claims_34():
    n = 32
    C = Cyc(n)
    d = C.mono(4)
    rng = random.Random(76)
    logged = 0
    for N in (5, 7):
        allc = [ks for ks in itertools.combinations(range(1, 64, 4), N) if len({k % n for k in ks}) == N]
        for ks in allc:
            q1, q2 = pell_coords(C, ks)
            q2t = C.add(q2, C.scal(N - 1, q1))
            for q in (q1, q2t):
                A, Bc = channels(C, q)
                assert C.val(A) == C.val(Bc) and C.val(q) - C.val(A) == 2, ("claim 3", ks)
        for ks in rng.sample(allc, 3):
            q1, q2 = pell_coords(C, ks)
            q2t = C.add(q2, C.scal(N - 1, q1))
            A1, B1 = channels(C, q1)
            A2, B2 = channels(C, q2t)
            T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
            D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
            w = C.val(q1) + C.val(q2t)
            exc = (C.val(T) - w) + (C.val(D) - w)
            e1, L1 = theta(C, q1)
            e2, L2 = theta(C, q2t)
            assert val_frac(C, L1) == n - 4 and val_frac(C, L2) == n - 4, ks
            assert val_frac(C, [a - b for a, b in zip(L2, L1)]) == n + exc, ("claim 4", ks)
            logged += 1
    C64 = Cyc(64)
    for N in (5, 7):
        for _ in range(10):
            while True:
                ks = sorted(rng.sample(range(1, 128, 4), N))
                if len({k % 64 for k in ks}) == N:
                    break
            q1, q2 = pell_coords(C64, ks)
            q2t = C64.add(q2, C64.scal(N - 1, q1))
            for q in (q1, q2t):
                A, Bc = channels(C64, q)
                assert C64.val(A) == C64.val(Bc) and C64.val(q) > C64.val(A), ("claim 3 level 64", ks)
    return logged


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) v_2(t_m) = v_2(c_m) = carries(m + m) - 1; unit coefficients at m = 2^j; convergence exactly for v(x) > 0")
    claim_2()
    print("(2) squaring carry: v_K(u^2 - 1) = min(2j, e + j), the carry one turn below the shifted digit, meeting at j = e (e = 8, 16)")
    print(f"(3)-(4) Pell vectors have equal channel depths and cancel by 2 at level 32 (angle depth n - 4); Theta(Z) = Theta(q~2) - Theta(q1) with v = n + excess on {claims_34()} configurations")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
