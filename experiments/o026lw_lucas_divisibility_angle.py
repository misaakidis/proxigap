"""o026lw -- the general binary rule for the skeleton of every accident: write each chord as (divisibility part) x (angle part),
eta_a - eta_b = x_b (x^(k_a - k_b) - 1)(x^-(k_a + k_b) - 1) up to sign, expand every x^m - 1 = (1 + pi)^m - 1 over the sub-bitmasks of m (Lucas),
multiply out over each five-point committee and add over committees: the skeleton is the first power of pi hit an odd number of times
(mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M16).

Conventions of o026kj (skeleton = v(S1) - 20 - E_min, S1 = sum over committees of Vand(eta_S)).  pi = x - 1, x = zeta_2n.  Bit arithmetic only:
polynomials over F_2 are Python integers, products are carry-less.  Each committee contributes pi^(E(S) - E_min) times the product of its ten
chord units, the unit of x^m - 1 being sum over nonzero sub-bitmasks j of m of pi^(j - 2^v2(m)) (Lucas: C(m, j) is odd iff j is a sub-bitmask of m).

Claims.
  (1) [T] Exhaustively at level 64 (scratch lucasrule.py, all 11,440 seven-class sets) the rule gives the skeleton of every configuration.
          At level 128 it agrees on 100 of 100 sets (60 random, 20 interlaced two-pair seeds, 20 octagon sets; scratch lucas128.py), including
          skeleton 92 = 3n/4 - 4, the deepest seven-point family.  It is the characteristic-2 model of the peer lane (sections 154, 164) written as
          a digit rule; the window of validity is the one stated there (3n/4 above the floor).
  (2) [P] Its leading coefficient is the parity law: at pi^0 every committee of least energy contributes 1 (all units are 1 mod pi), so the
          coefficient is the number of cheapest committees mod 2 (section M11's root bit).  The tree accidents of section M12 are the cases where
          the first odd coefficient sits at an energy tier, with no unit digit involved; the top-quad skeletons (32, 36, 44 at level 64) are the
          cases where unit digits (sub-bitmasks beyond the lowest bit of a difference or a sum) produce the first odd coefficient between tiers.
  (3) [D] The lift part u = excess - skeleton is the second binary layer: binomials mod 4 (Granville / Davis-Webb, section 129) in place of mod 2,
          equivalently the second digit of the Walsh coefficients (section M14).  At level 64 its instances are the bitmask and cascade rules of
          sections M13 and M15; a general mod-4 digit rule is not derived here.
Runtime: about 15 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import skeleton  # noqa: E402

v2 = lambda x: 99 if x == 0 else (x & -x).bit_length() - 1


def clmul(a, b, top):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a = (a << 1) & ((1 << top) - 1)
    return r


def one_plus_pi(m, N2, top):
    """(1 + pi)^m over F_2, as a bitmask: Lucas, the submasks of m."""
    m %= N2
    r = 1
    for b in range(N2.bit_length()):
        if (m >> b) & 1:
            r = clmul(r, 1 | (1 << (1 << b)), top)
    return r


def lucas_skeleton(cs, n, window):
    N2, top, big = 2 * n, window + 1, 4 * n
    energies = [sum(2 ** v2((b - a) % N2) for a, b in itertools.combinations(S, 2)) for S in itertools.combinations(cs, 5)]
    Emin, total = min(energies), 0
    for S, E in zip(itertools.combinations(cs, 5), energies):
        if E - Emin >= window:
            continue
        u = 1
        for a, b in itertools.combinations(S, 2):
            d, s = (a - b) % N2, (-a - b) % N2
            dif = (one_plus_pi(d, N2, big) ^ 1) >> (2 ** v2(d))        # divisibility: unit of x^(k_a - k_b) - 1
            ang = (one_plus_pi(s, N2, big) ^ 1) >> (2 ** v2(s))        # angle: unit of x^-(k_a + k_b) - 1
            u = clmul(u, clmul(clmul(one_plus_pi(b, N2, top), dif, top), ang, top), top)
        total ^= (u << (E - Emin)) & ((1 << top) - 1)
    return (total & -total).bit_length() - 1 if total else None


if __name__ == "__main__":
    t0 = time.time()
    C64, C128 = Cyc(64), Cyc(128)
    rng = random.Random(16)
    sets = [sorted(rng.sample(range(1, 64, 4), 7)) for _ in range(60)] + [
        [1, 5, 9, 17, 25, 49, 57], [1, 5, 9, 17, 29, 33, 49], [5, 9, 21, 29, 37, 41, 53], [1, 5, 9, 13, 25, 41, 57], [1, 5, 17, 25, 33, 49, 61]]
    for cs in sets:
        assert lucas_skeleton(cs, 64, 64) == skeleton(C64, cs), cs
    print(f"(1) level 64: Lucas divisibility-and-angle rule = skeleton on 65 sets (incl. skeletons 36, 44 of the top quads) [{time.time() - t0:.0f} s]")
    for cs, sk in (([9, 17, 41, 57, 73, 81, 105], 92), ([1, 9, 17, 33, 65, 73, 97], 92), ([1, 9, 33, 49, 65, 97, 121], 92),
                   ([1, 5, 9, 17, 33, 37, 49], None), ([1, 13, 41, 57, 85, 101, 117], None)):
        got = skeleton(C128, cs)
        assert lucas_skeleton(cs, 128, 128) == got and (sk is None or got == sk), (cs, got)
    print(f"(1) level 128: agreement on named sets, including skeleton 92 = 3n/4 - 4 on three dilated rows [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
