"""o026rw -- the chirality of the half-octagon: the orbit's accident rule (an accident or a loss iff an odd number of the arc points 17, 33,
49 is lifted) is the chirality of the signed resultant of the half-octagon.  With the anchor fixed and signs eps on the other three vertices,
the resultant 1 + eps_1 z + eps_2 z^2 + eps_3 z^3 (z = zeta_8) has angle 3 pi/8 modulo a quarter turn for an even number of flips and pi/8 for
an odd number, because cos(3 pi/8) = sin(pi/8) makes the two pair-sums equal in modulus whenever exactly one of them is imaginary, so their
sum is (1 +- i) times a common length: the half-turn chord of the square enters, and the Lucas order of the lift jumps by half a turn.
The slope 1 + sqrt 2 = cot(pi/8) is the even direction, sqrt 2 - 1 = tan(pi/8) the odd one; the arc's unsigned sum is csc(pi/8), the
hypotenuse over the legs 1 and cot(pi/8) (framework section 236).

Setting.  Level 64: lifting a point by 64 multiplies it by zeta_128^64 = -1, a sign flip of both Pell coordinates (section 217); the orbit's
half-octagon is {1, 17, 33, 49} = zeta {1, z, z^2, z^3}; the Lucas orders of the sixteen lifts are those of o026rm.

Claims.
  (1) [P] for all eight sign patterns on the three non-anchor vertices, the resultant's angle modulo 90 degrees is 67.5 for even and 22.5 for
          odd flip parity; its length is csc(pi/8) on four patterns and sec(pi/8) on the other four.  Proof: 1 + eps_3 z^3 = z^(3/2) A and
          eps_1 z + eps_2 z^2 = z^(3/2) B with A in {2 cos(3 pi/8), -2 i sin(3 pi/8)} and B in {+-2 cos(pi/8), -+2 i sin(pi/8)}; even parity
          makes A and B both real or both imaginary, odd parity makes one real and one imaginary with |A| = |B| by cos(3 pi/8) = sin(pi/8),
          so A + B = (1 +- i) |A|, a rotation by 45 degrees.
  (2) [T] the sixteen lifts of the orbit (o026rm): the Lucas order of Q (in Psi units) is 164 on all eight lifts with even flip parity on
          {17, 33, 49} and 196, 212, 220 or 228 on all eight with odd parity: the odd chirality raises the Lucas order by at least half a
          turn (32 at level 64), which is the factor (1 + i) of the resultant, v(1 + i) = n/2.
  (3) [P] csc(pi/8)^2 = 1 + cot(pi/8)^2 with cot(pi/8) = 1 + sqrt 2: the slope 1 + sqrt 2 is the direction of the plain arc and its
          Pythagorean partner is the arc's length.
  (4) [T] the rule does not extend verbatim to the half-16-gon: with seven free signs, 32 of the 64 even patterns have resultant angle 33.75
          modulo 45 degrees and 32 of the 64 odd ones 11.25, the other half scatter -- the octagon is special because its two pair-sums
          exhaust the arc.
Runtime: about 10 s.
"""
import cmath
import itertools
import math
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import pmul, ptilde  # noqa: E402


def claim_1():
    z = cmath.exp(1j * math.pi / 4)
    lengths = []
    for eps in itertools.product((1, -1), repeat=3):
        s = 1 + eps[0] * z + eps[1] * z ** 2 + eps[2] * z ** 3
        ang = math.degrees(cmath.phase(s)) % 90
        par = sum(e < 0 for e in eps) % 2
        assert abs(ang - (22.5 if par else 67.5)) < 1e-9, (eps, ang)
        lengths.append(abs(s))
    csc, sec = 1 / math.sin(math.pi / 8), 1 / math.cos(math.pi / 8)
    assert sum(abs(L - csc) < 1e-9 for L in lengths) == 4 and sum(abs(L - sec) < 1e-9 for L in lengths) == 4
    return True


def claim_2():
    base = [1, 5, 9, 17, 33, 37, 49]
    out = {0: Counter(), 1: Counter()}
    for bits in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [kk + 64 * b for kk, b in zip(base[3:], bits)]
        Q = pmul([-2, 1], ptilde(ks))
        jq = next(e for e, q in enumerate(Q) if q % 2)
        j0 = 4 + 8 * jq  # Lucas order of Psi = 4 + 8 j_Q
        par = (bits[0] + bits[1] + bits[3]) % 2  # lifts of 17, 33, 49
        out[par][j0] += 1
    assert dict(out[0]) == {164: 8} and dict(out[1]) == {196: 4, 212: 2, 220: 1, 228: 1}, out
    return {p: dict(c) for p, c in out.items()}


def claim_3():
    c = 1 / math.tan(math.pi / 8)
    assert abs(c - (1 + 2 ** 0.5)) < 1e-12 and abs((1 / math.sin(math.pi / 8)) ** 2 - (1 + c * c)) < 1e-9
    return True


def claim_4():
    z = cmath.exp(1j * math.pi / 8)
    cl = Counter()
    for eps in itertools.product((1, -1), repeat=7):
        s = 1 + sum(e * z ** (i + 1) for i, e in enumerate(eps))
        cl[(sum(e < 0 for e in eps) % 2, round(math.degrees(cmath.phase(s)) % 45, 2))] += 1
    assert cl[(0, 33.75)] == 32 and cl[(1, 11.25)] == 32 and sum(cl.values()) == 128
    return cl[(0, 33.75)], cl[(1, 11.25)]


if __name__ == "__main__":
    t0 = time.time()
    claim_1()
    j = claim_2()
    claim_3()
    g = claim_4()
    print(f"(1) resultant angle mod 90: 67.5 even / 22.5 odd, all eight patterns; (2) Lucas orders by flip parity: {j}; (3) csc^2 = 1 + cot^2 with cot(pi/8) = 1 + sqrt2; (4) half-16-gon: only {g} of 64 patterns per parity follow the analogue")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
