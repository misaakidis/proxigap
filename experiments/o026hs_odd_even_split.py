"""o026hs -- tangent and cotangent split under the quarter turn into the fold and the reciprocal spectator weight; chiral points on the fold
trigonometry and the energy as a collision time (framework section 78).

Claims.
  (1) [P] classical / [T] exact in Z[zeta]: cot theta = cot 2theta + csc 2theta and tan theta = csc 2theta - cot 2theta.  Since the quarter turn
          theta -> theta + pi/2 multiplies the harmonic sin 2k theta by (-1)^k, the quarter-turn-even part of cot (frequencies 0 mod 4) is cot 2theta,
          the fold, and the quarter-turn-odd part (frequencies 2 mod 4, the certificate's class) is csc 2theta = 1/sin 2theta, the reciprocal of the
          spectator weight: (cot theta - cot(theta + pi/2))/2 = csc 2theta and (cot theta + cot(theta + pi/2))/2 = cot 2theta.
  (2) [T] 2-adically, for a chiral point: v(2 sin 2theta_k) = 4, so csc 2theta_k = 2/(2 sin 2theta_k) has depth n - 4 and
          cot theta_k = cot 2theta_k + (one turn minus four ticks): the cotangent of a chiral point is the cotangent of its fold plus a term one turn
          minus the spectator weight deep (levels 32, 64, 128, all chiral k, as cross-multiplied identities of depths).
  (3) [T] on the plot (level 16): the glued wave takes the values +-tan(pi/16), +-tan(3 pi/16) on the chiral orbit, the apotomes of the next
          rung, each value twice, the two points of a value differing by a quarter turn (W(theta + pi/2) = -W(theta)).
  (4) [P]/[T] the energy as a collision time: a pair with frequency difference Delta at level n (points zeta_{2n}^k) becomes a quarter-turn
          couple exactly at the level n' = 2E, E = 2^{v_2(Delta)} its energy, after log_2(n / 2E) folds; so the energy is half the level at which the
          pair collides, and the cheapest committee is the five points that stay apart the longest.  All pairs of chiral points at levels 32, 64.
Runtime: seconds.
"""
import itertools
import math
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hk_fold_wave import W  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def claim_1():
    for t in [i * math.pi / 997 + 1e-6 for i in range(-500, 500)]:
        c2, s2 = 1 / math.tan(2 * t), 1 / math.sin(2 * t)
        assert abs(1 / math.tan(t) - (c2 + s2)) < 1e-7 and abs(math.tan(t) - (s2 - c2)) < 1e-7, t
        assert abs((1 / math.tan(t) - 1 / math.tan(t + math.pi / 2)) / 2 - s2) < 1e-7 and abs((1 / math.tan(t) + 1 / math.tan(t + math.pi / 2)) / 2 - c2) < 1e-7
    # exact: with S = 2 sin t, C = 2 cos t, S2 = 2 sin 2t = S C, C2 = 2 cos 2t = C^2 - 2: cot t = C/S, cot 2t + csc 2t = (C2 + 2)/S2 = C^2/(S C) = C/S
    for n in (32, 64):
        Cy = Cyc(n)
        I = Cy.mono(n // 2)
        for k in range(1, 2 * n, 4):
            S = Cy.mul(Cy.scal(-1, I), Cy.sub(Cy.mono(k), Cy.mono(-k)))
            C = Cy.add(Cy.mono(k), Cy.mono(-k))
            S2 = Cy.mul(S, C)
            C2 = Cy.sub(Cy.mul(C, C), Cy.scal(2, Cy.mono(0)))
            assert S2 == Cy.mul(Cy.scal(-1, I), Cy.sub(Cy.mono(2 * k), Cy.mono(-2 * k))) and C2 == Cy.add(Cy.mono(2 * k), Cy.mono(-2 * k))
            # cot t * S2 == C2 + 2  (times S): C * S2 == (C2 + 2) * S ; tan t * S2 == 2 - C2 (times C): S * S2 == (2 - C2) * C
            assert Cy.mul(C, S2) == Cy.mul(Cy.add(C2, Cy.scal(2, Cy.mono(0))), S) and Cy.mul(S, S2) == Cy.mul(Cy.sub(Cy.scal(2, Cy.mono(0)), C2), C)


def claim_2():
    for n in (32, 64, 128):
        Cy = Cyc(n)
        I = Cy.mono(n // 2)
        for k in range(1, 2 * n, 4):
            S2 = Cy.mul(Cy.scal(-1, I), Cy.sub(Cy.mono(2 * k), Cy.mono(-2 * k)))
            assert Cy.val(S2) == 4, (n, k)
            # csc 2t = 2/S2 has depth n - 4; cot t - cot 2t = csc 2t: as elements (cot t - cot 2t) * S2 = 2
            # cot t = C/S, cot 2t = C2/S2: (C S2 - C2 S) / (S S2) = 2 / S2  <=>  C S2 - C2 S = 2 S
            S = Cy.mul(Cy.scal(-1, I), Cy.sub(Cy.mono(k), Cy.mono(-k)))
            C = Cy.add(Cy.mono(k), Cy.mono(-k))
            C2 = Cy.add(Cy.mono(2 * k), Cy.mono(-2 * k))
            assert Cy.sub(Cy.mul(C, S2), Cy.mul(C2, S)) == Cy.scal(2, S), (n, k)


def claim_3():
    n = 16
    vals = sorted(round(W(k * math.pi / n), 9) for k in range(1, 2 * n, 4))
    target = sorted(round(s * math.tan(j * math.pi / 16), 9) for s in (1, -1) for j in (1, 3) for _ in (0, 1))
    assert vals == target, vals
    for k in range(1, 2 * n, 4):
        assert abs(W(k * math.pi / n + math.pi / 2) + W(k * math.pi / n)) < 1e-9


def claim_4():
    for n in (32, 64):
        for k, k2 in itertools.combinations(range(1, 2 * n, 4), 2):
            if (k - k2) % n == 0:
                continue
            E = 2 ** v2((k - k2) % (2 * n))
            # fold j times: level n/2^j, frequencies k mod (n/2^(j-1))...: couple at level m iff k - k2 = m/2 mod m
            lvl = n
            folds = 0
            while (k - k2) % lvl != lvl // 2:
                assert (k - k2) % (lvl // 1) != 0 or lvl == n
                lvl //= 2
                folds += 1
            assert lvl == 2 * E and folds == int(math.log2(n // (2 * E))), (n, k, k2, E, lvl, folds)


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) cot = cot 2theta + csc 2theta, tan = csc 2theta - cot 2theta; quarter-turn even/odd parts of cot are the fold and the reciprocal spectator weight (exact at 32, 64)")
    claim_2()
    print("(2) chiral points: v(2 sin 2theta) = 4, so cot theta - cot 2theta = csc 2theta is one turn minus four ticks deep (32, 64, 128)")
    claim_3()
    print("(3) level 16: W on the chiral orbit = +-tan(pi/16), +-tan(3pi/16), antipodal in the quarter turn")
    claim_4()
    print("(4) a pair of energy E becomes a quarter-turn couple exactly at level 2E, after log_2(n/2E) folds (all pairs, levels 32, 64)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
