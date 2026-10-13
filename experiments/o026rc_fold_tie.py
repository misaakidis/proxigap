"""o026rc -- the fold reads min(2 v(Psi), v(delta)) and the lift accident is the tie: with delta(S) = Psi(S^2) - Psi(S)^2 the Frobenius defect,
the two unfoldings of one fold satisfy Psi(S)^2 - Psi(S^A)^2 = delta(S^A) - delta(S); at level 128 the defect's depth is the same, 392, on all
sixteen lift patterns of the section-110 orbit, the fold to 64 reads min(2 v(Psi), 392) off ties, and the accident patterns are exactly the tie
2 v(Psi) = 392, where the square and the defect cancel by 32, 64, 48 level-128 units, at most n/2 (framework section 222).

Setting.  Psi = i G / 2 (G = 2 i^N Psi, N = 7) in Z[zeta_2n], valuations in level units (v(2) = n).  Psi(S^2) is the certificate of the squared
points, the fold, read in the same ring; in the fold's own units its depth is v(Psi(S^2))/2.

Claims.
  (1) [P] the two-unfoldings identity, checked on all 128 sign patterns of the orbit at 64.  At 64 the orbit's fold dies (three antipodal
          pairs), so there delta = -Psi^2 and the identity is empty: the accident lives in the fold from 128 to 64.
  (2) [T] level 128, the sixteen lift patterns of (17, 33, 37, 49): v(delta) = 392 = 3n + 8 on every pattern (lift-invariant); the level-128
          depth is 164 (plain, eight patterns), 196 (accident, four) or 228, 220, 212, 212 (loss, four); the fold reading v(Psi(S^2)) is
          328 = 2 x 164 (plain), 392 = v(delta) (loss, capped by the defect), and 424, 456, 440, 424 at the tie 2 x 196 = 392 (accident), i.e.
          the level-64 depths 164, 196 and 212, 228, 220, 212 of sections 200 and 212.  The cancellation at the tie is 32, 64, 48, 32 <= n/2 = 64.
  (3) [T] random chiral 7-sets at 128 without antipodal pairs (12 sets): never at the tie; the fold reading is min(2 v(Psi), v(delta)) and the
          level-64 depth is half of it.  Random sets are all conserved (2v < v(delta), ten of twelve) or have a dying fold (two quarter-turn
          pairs, two of twelve, where delta = -Psi^2 exactly); the capped class v(delta) < 2v occurs only on the orbit's loss patterns, whose
          level-128 depth is the lifted carry-free order above the defect.
  (4) [T] dyadic clusters are generic: every one of 12 random sets at 64 has a cluster of >= 16 zeros at level 4 (seven chiral points collapse
          onto the two chiral vertices of the octagon), so a cluster at a dyadic radius is the chain's depth profile, not an event; the
          retracted conjecture H has no dyadic-only repair.
Runtime: about 15 s.
"""
import itertools
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026nl_one_power_series import polygon, series  # noqa: E402


def half(a):
    assert all(x % 2 == 0 for x in a)
    return [x // 2 for x in a]


class Level:
    def __init__(self, n):
        self.n, self.C = n, Cyc(n)

    def psi(self, ks):
        return half(self.C.mul(self.C.mono(self.n // 2), self.C.G(ks)))

    def delta(self, ks):
        p = self.psi(ks)
        return self.C.sub(self.psi([2 * k for k in ks]), self.C.mul(p, p))

    def v(self, a):
        return self.C.val(a)


def claim_1(base, n=64):
    L = Level(n)
    p0, d0 = L.psi(base), L.delta(base)
    assert L.v(d0) == 2 * L.v(p0)  # the fold dies: delta = -Psi^2
    for bits in itertools.product((0, 1), repeat=7):
        ks = [k + n * b for k, b in zip(base, bits)]
        pA, dA = L.psi(ks), L.delta(ks)
        assert L.C.sub(L.C.mul(p0, p0), L.C.mul(pA, pA)) == L.C.sub(dA, d0)
    return True


def claim_2(base, n=128):
    L, L64 = Level(n), Level(64)
    out = {}
    for lifts in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [k + 64 * b for k, b in zip(base[3:], lifts)]
        vp, vd, vf = L.v(L.psi(ks)), L.v(L.delta(ks)), L.v(L.psi([2 * k for k in ks]))
        d64 = L64.v(L64.C.G([k % 128 for k in ks])) - 64
        assert vd == 392 and vf == 2 * d64, (lifts, vd, vf, d64)
        if 2 * vp != vd:
            assert vf == min(2 * vp, vd), (lifts, vp, vd, vf)
        else:
            assert vf > vd and vf - vd <= n // 2, (lifts, vf)
        out[lifts] = (vp, vf, d64)
    assert Counter(v[0] for v in out.values()) == {164: 8, 196: 4, 228: 1, 220: 1, 212: 2}
    assert sorted(v[1] - 392 for v in out.values() if v[0] == 196) == [32, 32, 48, 64]
    return out


def claim_3(n=128, count=12):
    L, L64 = Level(n), Level(64)
    rng = random.Random(222)
    classes = Counter()
    done = 0
    while done < count:
        ks = sorted(rng.sample(range(1, 2 * n, 4), 7))
        if any((x - y) % (2 * n) == n for x, y in itertools.combinations(ks, 2)):
            continue
        vp, vd, vf = L.v(L.psi(ks)), L.v(L.delta(ks)), L.v(L.psi([2 * k for k in ks]))
        g64 = L64.v(L64.C.G([k % 128 for k in ks]))
        if g64 is None:  # the fold dies (two quarter-turn pairs at 128): delta = -Psi^2 exactly
            assert vf is None and vd == 2 * vp, (ks, vp, vd)
            classes["fold dies"] += 1
        else:
            assert 2 * vp != vd and vf == min(2 * vp, vd) == 2 * (g64 - 64), (ks, vp, vd, vf, g64)
            classes["conserved" if 2 * vp < vd else "capped by the defect"] += 1
        done += 1
    assert classes["conserved"] >= 8 and classes["capped by the defect"] == 0, classes
    return dict(classes)


def claim_4(n=64, count=12):
    rng = random.Random(7)
    for _ in range(count):
        ks = sorted(rng.sample(range(1, 2 * n, 4), 7))
        jmin, j0, segs = polygon(series(ks, 360))
        assert any(L >= 16 and s * 4 == 1 for L, s in segs if s), ks
    return True


if __name__ == "__main__":
    t0 = time.time()
    base = [1, 5, 9, 17, 33, 37, 49]
    claim_1(base)
    out = claim_2(base)
    print("(1) two-unfoldings identity on 128 patterns at 64 (fold dead there)")
    print("(2) level 128: v(delta) = 392 on all sixteen lifts; (v(Psi), fold reading, level-64 depth):", out)
    print("(3) random sets at 128, fold = min(2v, v(delta)), no ties:", claim_3())
    print("(4) dyadic clusters generic at level 4:", claim_4())
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
