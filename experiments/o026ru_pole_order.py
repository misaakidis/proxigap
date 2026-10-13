"""o026ru -- the order of the Landau pole: at level n = 8 2^k the torsion point c_n is a root of the real certificate Q = Psi / y_2 of
multiplicity exactly (number of antipodal pairs at level n) - 1, so one antipodal pair does not kill the certificate, two give a simple zero,
three a double zero; the pole is glued with the hole by dividing by the level's minimal polynomial phi^k(c) that many times, and the quotient
at c_n is the certificate of the restricted configuration (framework section 234).

Setting.  Chiral seven-sets with distinct classes modulo 128 read at level 64 (k = 3); an antipodal pair is {a, a + 64} modulo 128; the
multiplicity of c_64 as a root of Q is the first m with Q^[m](c_64) != 0 (Hasse derivative), computed by the octave coordinates of o026rn.

Claims.
  (1) [T] on 36 constructed sets (12 with exactly one antipodal pair, 12 with two, 12 with three; the remaining points random, seed 64):
          the multiplicity is 0, 1, 2 respectively, with no exception.  Together with o026rs (one pair never kills, two always kill on
          150 random sets): order of the pole = antipodal pairs - 1.
  (2) [D] the order is the number of independent collisions: the first antipodal pair only collapses a factor of the Pell product (the
          hole collapse of section 205), each further pair contributes one zero of the whole certificate at c_n; the residue at the pole is
          the certificate with the pairs merged, which is the restriction rule of section 223 and the step in N of section XXIV.  Not proved.
Runtime: about 2 min.
"""
import random
import sys
import time
from collections import Counter
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import coords, pmul, ptilde, v2  # noqa: E402


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def hasse(Q, m):
    return [comb(e, m) * q for e, q in enumerate(Q)][m:] or [0]


def run():
    rng = random.Random(64)
    k = 3
    stat = Counter()
    classes = list(range(1, 64, 4))
    for p in (1, 2, 3):
        for _ in range(12):
            pa = rng.sample(classes, p)
            pts = pa + [a + 64 for a in pa]
            rest = rng.sample([c for c in classes if c not in pa], 7 - 2 * p)
            ks = sorted(pts + [c + 64 * rng.randint(0, 1) for c in rest])
            Q = pmul([-2, 1], ptilde(ks))
            tay = [d_tower(hasse(Q, m), k) for m in range(0, 6)]
            mult = next(m for m, t in enumerate(tay) if t is not None)
            stat[(p, mult)] += 1
    assert dict(stat) == {(1, 0): 12, (2, 1): 12, (3, 2): 12}, dict(stat)
    return dict(stat)


if __name__ == "__main__":
    t0 = time.time()
    s = run()
    print(f"(1) (antipodal pairs, order of the pole) -> count: {s}: order = pairs - 1")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
