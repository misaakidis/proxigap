"""o026rs -- harmonic forms on the fold plane: on the Berkovich line over Q_2 the valuation of the real certificate Q = Psi / y_2 is harmonic
away from the zeros of Q (Poincare-Lelong), the least action of section 228 is its value at the Gauss point of the disk of radius |c_n| (the
harmonic mean value), the depth at the torsion point c_n exceeds the mean value by the mass of the zeros of Q inside the residue disk of c_n,
and the number of those zeros is the first index at which the Taylor expansion at c_n attains the mean value; on the orbit's accident lifts
at 64 exactly 2^k zeros enter the residue disk, a full orbit, with total excess 2, 2, 3, 4, and on the loss lifts none enter: a loss sits in
the mean value, a gain is residue-disk mass (framework section 232).

Setting.  Level n = 8 2^k, c-units (v(c_n) = 1, v(2) = 2^k); Q from o026rn; depth d_n(Q) by octave coordinates; Hasse derivatives
Q^[m] = sum_e C(e, m) Q_e c^(e - m); residue disk D = { x : v(x - c_n) > 1 }, which contains the whole Galois orbit of c_n since
v(c_n - T_u(c_n)) = 2^(v2(t) + 1) + 1 for u = 1 + 4t.

Claims.
  (1) [P] mean value: the sup norm of Q on the disk of radius |c_n| is min_e (e + 2^k v2(Q_e)) (expansion at 0) and also
          min_m (m + v(Q^[m](c_n))) (expansion at c_n); the two agree, and the depth is the mean value plus the mass
          sum_(rho in D) (v(c_n - rho) - 1) over the zeros of Q in D; the number of zeros in D is the least m attaining the second minimum
          (Weierstrass).  [T] mean value by the two expansions equal on all 32 readings of the sixteen lifts at 128 and 64.
  (2) [T] residue-disk mass: zero on 28 readings; on the four accident lifts at 64 the count is 8 = 2^k and the mass is 2, 2, 3, 4
          (the gains of section 226); on the four loss lifts at 64 the count is 0 and the mean value itself is 24 < Lucas order.
  (3) [T] the Galois orbit of c_n lies in D: v(c_n - T_u(c_n)) = 3, 5, 3, 9, 3, 5, 3, 17 for u = 5, 9, ..., 33 at level 128.
  (4) [T] what kills: at level 64, 150 random chiral seven-sets with distinct classes modulo 128 (seed 99): 68 have no antipodal pair and 65
          have exactly one, all 133 finite; 17 have two antipodal pairs and all 17 vanish exactly.  One antipodal pair does not kill the
          certificate, two do; "live" in sections 229-231 (no coincidence, no antipodal pair) is therefore safe but stricter than needed.
  (5) [C] the half-turn law of section 231 in harmonic form: the mass of the zeros of the Pell product in the residue disk of the torsion
          point is at most half a turn, i.e. the average approach of a horizon zero beyond the radius is at most one half of a c-unit.
Runtime: about 2 min.
"""
import itertools
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import cheb, coords, padd, pmul, ptilde, v2  # noqa: E402


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def hasse(Q, m):
    return [comb(e, m) * q for e, q in enumerate(Q)][m:] or [0]


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def claim_3():
    k = 4
    out = []
    for t in range(1, 9):
        u = 1 + 4 * t
        P = padd([0, 1], [-x for x in cheb(u)])
        out.append(d_tower(P, k))
    assert out == [2 ** ((t & -t).bit_length()) + 1 for t in range(1, 9)] == [3, 5, 3, 9, 3, 5, 3, 17], out
    return out


def claims_1_2():
    base = [1, 5, 9, 17, 33, 37, 49]
    masses = []
    readings = 0
    for bits in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [kk + 64 * b for kk, b in zip(base[3:], bits)]
        Q = pmul([-2, 1], ptilde(ks))
        j = next(e for e, q in enumerate(Q) if q % 2)
        for k in (4, 3):
            assert live(ks, 8 * 2 ** k)
            d = d_tower(Q, k)
            S = min(e + 2 ** k * v2(abs(q)) for e, q in enumerate(Q) if q)
            taylor = []
            for m in range(0, 13):
                dm = d_tower(hasse(Q, m), k)
                taylor.append(None if dm is None else m + dm)
            G = min(t for t in taylor if t is not None)
            assert G == S  # (1) mean value by both expansions
            mstar = next(m for m, t in enumerate(taylor) if t == G)
            readings += 1
            if d > S:
                assert k == 3 and j == 24 and mstar == 8, (ks, k, mstar)
                masses.append(d - S)
            else:
                assert mstar == 0 and d == S
                if S < j:
                    assert k == 3 and S == 24 and j in (26, 27, 28)
    assert readings == 32 and sorted(masses) == [2, 2, 3, 4], masses
    return readings, sorted(masses)


def claim_4():
    import random
    from collections import Counter
    rng = random.Random(99)
    stat = Counter()
    for _ in range(150):
        ks = sorted(rng.sample(range(1, 128, 4), 7))
        an = sum(1 for a, b in itertools.combinations(ks, 2) if (a - b) % 128 == 64)
        d = d_tower(pmul([-2, 1], ptilde(ks)), 3)
        stat[(min(an, 2), d is None)] += 1
    assert dict(stat) == {(0, False): 68, (1, False): 65, (2, True): 17}, dict(stat)
    return dict(stat)


if __name__ == "__main__":
    t0 = time.time()
    r, m = claims_1_2()
    g = claim_3()
    w = claim_4()
    print(f"(1) mean value = least action on {r} readings; (2) residue-disk zeros: 8 on the four accident lifts at 64 with mass {m}, 0 elsewhere; (3) Galois orbit of c_n inside the residue disk at distances {g}; (4) (antipodal pairs, dead) census at 64: {w}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
