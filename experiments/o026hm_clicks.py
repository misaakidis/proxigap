"""o026hm -- ticks, clicks, turns and octaves: the chiral slope is one click from the holes at every octave, the eighth roots collapse within a
click, and the prize budget is one turn (framework section 72).

Units (level n, v(zeta_{2n} - 1) = 1): tick = 1 = the fundamental angle pi/n = one bit of the budget; click = v(1 + i) = n/2 = the uniformiser of
Q_2(i); turn = v(2) = n = the fold's unit of time (one e-folding, toolkit section 42); octave = one fold x -> x^2, which halves the level.
Claims.
  (1) [P]/[T] for every chiral k and every fold j <= M - 3 (n = 2^M), the slope t_j = tan(2^j k pi / n) satisfies v(t_j - 1) = v(t_j + 1) = n/2 exactly,
          one click of level n: tan(2^j theta) - 1 = -(1 + i) zeta^-p (zeta^2p - i)/(2 cos), p = 2^j k, with v(1 + i) = n/2 and v(zeta^2p - i) = v(2 cos) = 2^(j+1)
          while 2p is 2 mod 4 and n/2 is 0 mod 4.  At the fold j = M - 2 the slope is exactly +-1 (the hole), at j = M - 1 it is the pole.  All chiral k
          at levels 32, 64, 128.  In the units of its own level a folded point is again one click from the holes: "one click from the hole" is an
          octave invariant.
  (2) [P]/[T] the eighth roots collapse within a click: v(1 - i) = n/2, v(1 - zeta_8) = n/4, v(1 - (-1)) = n: modulo one click the four points
          +-1, +-i of the slope sphere are one point (the hole of the tangent chart and the pole of the arctangent chart coincide), and the sign -1
          separates from 1 only at one full turn, the prize budget.
  (3) [P] the subtraction law tan(theta - pi/4) = (t - 1)/(1 + t), exact in Z[zeta]; so the angle from the hole has a unit slope and the 2-adic
          arctangent (convergent on 2 Z_2 only, term depths 2k + 1 at x = 2) does not apply to chiral points: 2-adically the chiral points are all at the
          hole, and their angles are read from the Galois coordinate (section 56), not from the slope.
  (4) [P] classical / [T]: Euler's accelerated arctangent series arctan x = sum_k 4^k k!^2/(2k+1)! * x^(2k+1)/(1 + x^2)^(k+1) has coefficient depths
          2k - s_2(k), Kummer's carries again (k <= 29).
Runtime: seconds.
"""
import math
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def claims_123(n):
    C = Cyc(n)
    M = n.bit_length() - 1
    I = C.mono(n // 2)
    for k in range(1, 2 * n, 4):
        for j in range(M):
            p = (2 ** j * k) % (2 * n)
            s = C.mul(C.scal(-1, I), C.sub(C.mono(p), C.mono(-p)))
            c = C.add(C.mono(p), C.mono(-p))
            if j == M - 1:
                assert C.val(c) is None, "pole"
                continue
            vc = C.val(c)
            d1, d2 = C.val(C.sub(s, c)), C.val(C.add(s, c))
            if j <= M - 3:
                assert vc == 2 ** (j + 1) and d1 - vc == n // 2 and d2 - vc == n // 2, (n, k, j)
            else:
                assert (d1 is None and d2 - vc == n) or (d2 is None and d1 - vc == n), (n, k, j)
    assert C.val(C.sub(C.mono(0), I)) == n // 2 and C.val(C.sub(C.mono(0), C.mono(n // 4))) == n // 4 and C.val(C.scal(2, C.mono(0))) == n
    for k in (1, 5, 13):
        p = k - n // 4
        s = C.mul(C.scal(-1, I), C.sub(C.mono(k), C.mono(-k)))
        c = C.add(C.mono(k), C.mono(-k))
        s2 = C.mul(C.scal(-1, I), C.sub(C.mono(p), C.mono(-p)))
        c2 = C.add(C.mono(p), C.mono(-p))
        assert C.mul(s2, C.add(s, c)) == C.mul(c2, C.sub(s, c)), (n, k)


def claim_4():
    for k in range(30):
        assert v2(4 ** k * math.factorial(k) ** 2) - v2(math.factorial(2 * k + 1)) == 2 * k - bin(k).count("1"), k
    terms = [Fraction((-1) ** k * 2 ** (2 * k + 1), 2 * k + 1) for k in range(12)]
    assert [v2(t.numerator) - v2(t.denominator) for t in terms] == [2 * k + 1 for k in range(12)]


if __name__ == "__main__":
    import time

    t0 = time.time()
    for n in (32, 64, 128):
        claims_123(n)
    print("(1)-(3) one click from the holes at every octave until the penultimate (hole) and the last (pole); eighth roots collapse within a click; subtraction law exact; levels 32, 64, 128")
    claim_4()
    print("(4) Euler's arctangent coefficients have depth 2k - s_2(k); the 2-adic arctangent converges on 2 Z_2 with term depths 2k + 1")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
