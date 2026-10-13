"""o026rt -- the accident is a regular orbit: the 2^k zeros of the real certificate Q = Psi / y_2 that enter the residue disk of the torsion
point c_n at an accident all sit at the same distance 1 + a from c_n, one per Galois conjugate, so the mass is 2^k a and the half-turn law
is a per-zero statement, a <= 1/2: no zero of the Pell product approaches a 2-power torsion point by more than half a side beyond its
radius; turn conservation is a < 1, and a >= 2 is impossible since the orbit would weigh two turns (framework section 233).

Setting.  Level n = 8 2^k in c-units; the conjugates T_u(c_n), u = 1 + 4t, sit at distance 2^(v2(t) + 1) + 1 from c_n (o026rs); the residue
disk is D = {v(x - c_n) > 1}; the Taylor expansion at c_n is Q(c_n + x) = sum_m Q^[m](c_n) x^m with Hasse derivatives; its Newton polygon
in x has the zeros of Q in D as the segments of slope below -1, and the number of zeros in D is the abscissa where the polygon reaches the
mean value (o026rs).

Claims.
  (1) [P] the tree: a zero rho with v(rho - c_n) = 1 + a and a < 2 is at distance 1 + a from every conjugate of c_n, since the nearest
          conjugate is at distance 3; if the 2^k zeros in D form one orbit with one zero attached to each conjugate at the common distance
          1 + a, every zero is at distance 1 + a from c_n and the mass is 2^k a; a >= 2 would attach zeros inside the Krasner radius and
          the mass would be at least 2^(k+1), two turns, contradicting turn conservation; hence a < 1 is turn conservation and a <= 1/2 is
          the half-turn law, per zero.
  (2) [T] on the four accident lifts of the orbit at 64 the Taylor Newton polygon at c_n is one segment from (0, depth) to (8, mean value):
          every point (m, v(Q^[m](c_n))) for 0 < m < 8 lies on or above the line of slope -(1 + a), a = mass / 8, and the endpoints lie on
          it; the eight zeros are at the common distance 1 + a with a = 1/4, 1/4, 1/2, 3/8 -- the orbit is regular.  On the twelve other
          lifts at 64 and all sixteen at 128 the residue disk is empty (o026rs) and the polygon starts at the mean value.
  (3) [T] the derivative: v(Q'(c_n)) - v(Q(c_n)) on the accident lifts is +2, 0, 0, -1, never below -(1 + a): the derivative is at most one
          side shallower than the certificate, which is the Rolle form of the regular orbit.
  (4) [C] per-zero half-turn law: for every live configuration and level, every zero rho of the Pell product satisfies
          v(rho - c_n) <= v(c_n) + 1/2 in c-units, i.e. v2(rho - c_n) <= 3 / 2^(k+1) in absolute terms, uniformly in the configuration.
Runtime: about 20 s.
"""
import itertools
import sys
import time
from fractions import Fraction
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import coords, pmul, ptilde, v2  # noqa: E402


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def hasse(Q, m):
    return [comb(e, m) * q for e, q in enumerate(Q)][m:] or [0]


def run():
    base = [1, 5, 9, 17, 33, 37, 49]
    out, deriv = [], []
    for bits in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [kk + 64 * b for kk, b in zip(base[3:], bits)]
        Q = pmul([-2, 1], ptilde(ks))
        for k in (4, 3):
            tay = [d_tower(hasse(Q, m), k) for m in range(0, 2 ** k + 2)]
            S = min(e + 2 ** k * v2(abs(q)) for e, q in enumerate(Q) if q)
            d = tay[0]
            if d == S:
                assert min(m + t for m, t in enumerate(tay) if t is not None) == S
                continue
            assert k == 3
            mass = d - S
            a = Fraction(mass, 2 ** k)
            assert tay[2 ** k] == S - 2 ** k  # the mean value is attained at m = 2^k
            for m in range(1, 2 ** k):
                assert tay[m] is None or Fraction(tay[m]) >= d - m * (1 + a), (ks, m)
            assert Fraction(tay[2 ** k]) == d - 2 ** k * (1 + a)
            out.append(a)
            deriv.append(tay[1] - d)
    assert sorted(out) == [Fraction(1, 4), Fraction(1, 4), Fraction(3, 8), Fraction(1, 2)], out
    assert sorted(deriv) == [-1, 0, 0, 2], deriv
    return out, deriv


if __name__ == "__main__":
    t0 = time.time()
    a, dv = run()
    print(f"(2) regular orbits on the four accident lifts at 64: common approach a = {[str(x) for x in a]} beyond the radius, mass = 8 a; (3) v(Q') - v(Q) = {dv}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
