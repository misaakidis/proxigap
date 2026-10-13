"""o026rh -- the octave induction from infinity: along the chain of a fixed integer exponent vector the depth in own units starts at the
Lucas order at the infinite level, is conserved or lost at every fold, and gains only at a tie between the Frobenius square and the defect,
by at most half a turn of the level entered; the gains form a geometric series over the seed levels, so the depth at any level is at most
the Lucas order plus one turn, uniformly in the number of points (framework section 223).

Setting.  Levels L = 256, 128, 64, 32 for exponent vectors k (chiral, read modulo 2L at level L); depth_L = v_L(G) - L in level-L units;
Psi = i G / 2 (N = 7); delta_L(S) = Psi(S^2) - Psi(S)^2 computed at level L; the fold L -> L/2 reads min(2 v(Psi), v(delta)) off the tie
2 v(Psi) = v(delta) (section 222), so in own units depth_(L/2) = depth_L (conserved) or < depth_L (capped) or, at a tie, > depth_L (gain).
j0 = the first odd coefficient of the series g_k (section 200), the depth at the infinite level.

A level is LIVE for k when its points are distinct and no pair is antipodal; a chain is followed from 256 down to its first non-live level
(an event: a coincidence or an antipodal pair, where the restriction and antipodal rules reduce N by two, sections 116, 204, XXIV; the jump in
depth there is the collision's, not an accident, and is handled by the induction on N).

Claims (sixteen lift patterns of the section-110 orbit and twelve random chiral 7-sets with representatives below 512, on live stretches).
  (1) [T] gains occur only at ties: whenever depth_(L/2) > depth_L the fold at L is a tie, and whenever the fold is not a tie
          depth_(L/2) <= depth_L.
  (2) [T] every gain is at most half a turn of the level entered: depth_(L/2) - depth_L <= L/4 = (L/2)/2.
  (3) [T] depth_256 <= j0 on every chain (the infinite-level value is an upper bound at the top level), and
          depth_L <= j0 + sum over the ties above L of (level entered)/2 <= j0 + 256/2 + 128/2 + 64/2 + 32/2 < j0 + 256 at every level.
  (4) [P] given the tie lemma (a gain at a tie is at most half a turn, section 222's (W*)), the assembly: depth(n) <= j0 + n for every
          configuration and level, with no dependence on N except through j0.
Runtime: about 4 min.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026nl_one_power_series import polygon, series  # noqa: E402

LEVELS = (256, 128, 64, 32)


def half(a):
    assert all(x % 2 == 0 for x in a)
    return [x // 2 for x in a]


class Level:
    def __init__(self, n):
        self.n, self.C = n, Cyc(n)

    def psi(self, ks):
        return half(self.C.mul(self.C.mono(self.n // 2), self.C.G([k % (2 * self.n) for k in ks])))

    def depth_and_tie(self, ks):
        p = self.psi(ks)
        vp = self.C.val(p)
        if vp is None:
            return None, None
        d = self.C.sub(self.psi([2 * k for k in ks]), self.C.mul(p, p))
        vd = self.C.val(d)
        return vp, (vd is not None and 2 * vp == vd)


def live(ks, L):
    """all points distinct at level L and no antipodal pair: the configuration is not at an event."""
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def chain(ks, levels):
    out = []
    for L in levels:
        if not live(ks, L):
            break
        out.append(Level(L).depth_and_tie(ks))
    return out


def run():
    base = [1, 5, 9, 17, 33, 37, 49]
    sets = [base[:3] + [k + 64 * b for k, b in zip(base[3:], lifts)] for lifts in itertools.product((0, 1), repeat=4)]
    rng = random.Random(223)
    while len(sets) < 28:
        ks = sorted(rng.sample(range(1, 512, 4), 7))
        if all((a - b) % 512 != 256 for a, b in itertools.combinations(ks, 2)):
            sets.append(ks)
    worst_gain, counts = 0, {"tie": 0, "gain": 0, "capped": 0, "conserved": 0, "dead": 0, "event": 0}
    for ks in sets:
        c = series(ks, 700)
        j0 = polygon(c)[1]
        assert j0 <= 600, (ks, j0)
        ch = chain(ks, LEVELS)
        counts["event"] += len(LEVELS) - len(ch)
        assert ch and ch[0][0] is not None and ch[0][0] <= j0, (ks, ch[0], j0)
        allowance = 0
        for (dL, tieL), (dl, _), L in zip(ch, ch[1:], LEVELS):
            if dl is None:
                counts["dead"] += 1
                break
            gain = dl - dL
            if gain > 0:
                assert tieL, (ks, L, dL, dl)
                assert gain <= L // 4, (ks, L, gain)
                worst_gain = max(worst_gain, gain * 4 // L)  # as a fraction of the half turn
                counts["gain"] += 1
            elif tieL:
                counts["tie"] += 1
            elif gain < 0:
                counts["capped"] += 1
            else:
                counts["conserved"] += 1
            if tieL:
                allowance += L // 4
            assert dl <= j0 + allowance, (ks, L, dl, j0, allowance)
        assert all(d is None or d <= j0 + 256 for d, _ in ch)
    return counts


if __name__ == "__main__":
    t0 = time.time()
    counts = run()
    print("(1)-(3) octave induction on 28 chains over levels 256 > 128 > 64 > 32: fold classes", counts, "; every gain at a tie and <= half a turn; depth <= j0 + geometric series of half turns")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
