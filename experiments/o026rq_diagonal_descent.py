"""o026rq -- the core as a diagonal argument with infinite descent: write the coefficients of the real certificate Q = Psi / y_2 as the
matrix M[q][r] = Q_(q 2^k + r) of the level (rows = turns, columns = rays), with the Lucas entry (q0, r0) the first odd entry in reading
order.  At every live level the rows below the Lucas row are divisible by two to the number of turns separating them from it, so every ray
carries two bits, d(r) = parity of the Lucas row and e(r) = whether the lower rows reach exactly the Lucas turn, and the ray's Euler
characteristic (o026rp) has exactly q0 turns iff the two bits disagree; the depth is the first disagreeing ray, a loss is a disagreement
before the Lucas ray, a tie at the Lucas ray is e(r0) = 1, and turn conservation is the diagonal statement that the lower rows never predict
the Lucas row on every ray at once.  The descent between levels is exact: the Euler characteristics of the level below are the column
polynomials of the level at the square of the square, paired antipodally with weight -2 (framework section 230).

Setting.  As in o026rp: level n = 8 2^k, chi_r = Q_r(-2) with Q_r(X) = sum_q M[q][r] X^q, j = Lucas order of Q, q0 = floor(j / 2^k),
r0 = j mod 2^k; a level is live when the configuration has no coincidence and no antipodal pair there.

Claims.
  (1) [P] descent: chi_(r')^(k-1) = Q_(r')(4) - 2 Q_(r' + 2^(k-1))(4) with the level-k column polynomials, since the index q' 2^(k-1) + r' is
          q 2^k + r' + 2^(k-1) (q' mod 2) and (-2)^(q') = 4^q (-2)^(q' mod 2).  [T] exact on every level pair of thirty-two sets.
  (2) [T] at every live level, v2(M[q][r]) >= q0 - q for every entry below the Lucas row (q < q0): the Newton polygon lies above the staircase
          of slope -1/2^k through the Lucas point.  On the thirty-two sets this holds at every live level (counts printed) and fails only
          at dead levels.  Hence no ray is early: the lower rows of every ray have at least q0 turns.
  (3) [P] given (2): v2(chi_r) = q0 iff d(r) != e(r), where d(r) = M[q0][r] mod 2 and e(r) = [ v2(sum_(q < q0) M[q][r] (-2)^q) = q0 ]
          (the rows above q0 contribute multiples of 2^(q0 + 1)).  [T] on every live reading below the Lucas order (42 readings: 26 with
          q0 = 1, 8 with q0 = 2, 8 with q0 = 3; 42 further readings are classical, q0 = 0): the number of disagreeing rays is between 1 and
          11, never 0; the depth is r* + 2^k q0 with r* the first disagreeing ray; a loss is r* < r0; a tie at the Lucas ray is e(r0) = 1,
          which happens on the four accident lifts and on two of the four loss lifts at 64.
  (4) [D] the diagonal: turn conservation at a live level is "the bit function e computed from the rows below the Lucas row differs from
          the Lucas row's parity d on some ray"; its failure would be a configuration whose early coefficients predict its own Lucas row
          column by column.  Not proved.
Runtime: about 4 min.
"""
import itertools
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import coords, pmul, ptilde, v2  # noqa: E402


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def colpoly(Q, k, r, X):
    return sum(q * X ** (e >> k) for e, q in enumerate(Q) if q and e % 2 ** k == r)


def vv(x):
    return None if x == 0 else v2(abs(x))


def run():
    base = [1, 5, 9, 17, 33, 37, 49]
    rng = random.Random(230)
    sets = [(base[:3] + [kk + 64 * b for kk, b in zip(base[3:], bits)], (5, 4, 3)) for bits in itertools.product((0, 1), repeat=4)]
    sets += [(sorted(rng.sample(range(1, 512, 4), 7)), (5, 4, 3)) for _ in range(16)]
    sets += [(sorted(rng.sample(range(1, 256, 4), 5)), (4, 3)) for _ in range(8)]
    stat, deep, descent, dis_range, ties, losses = Counter(), Counter(), 0, [], 0, 0
    for ks, levels in sets:
        Q = pmul([-2, 1], ptilde(ks))
        j = next(e for e, q in enumerate(Q) if q % 2)
        for k in range(2, 7):  # (1) descent and (2) staircase at every scale
            for rp in range(2 ** (k - 1)):
                assert colpoly(Q, k - 1, rp, -2) == colpoly(Q, k, rp, 4) - 2 * colpoly(Q, k, rp + 2 ** (k - 1), 4)
            descent += 1
            q0 = j // 2 ** k
            ok = all(v2(abs(Q[e])) >= q0 - (e >> k) for e in range(j) if Q[e])
            lv = live(ks, 8 * 2 ** k)
            deep[(lv, ok)] += 1
            if lv:
                assert ok, (ks, k)
        for k in levels:  # (3) the diagonal bits
            n = 8 * 2 ** k
            if not live(ks, n):
                continue
            d = d_tower(Q, k)
            if d is None:
                continue
            q0, r0 = divmod(j, 2 ** k)
            if q0 == 0:
                stat["classical"] += 1
                assert d == j
                continue
            stat[("q0", q0)] += 1
            R = 2 ** k
            M = lambda q, r: Q[q * R + r] if q * R + r < len(Q) else 0  # noqa: E731
            dd = [M(q0, r) % 2 for r in range(R)]
            low = [vv(sum(M(q, r) * (-2) ** q for q in range(q0))) for r in range(R)]
            assert all(x is None or x >= q0 for x in low)  # no early ray
            e = [1 if x == q0 else 0 for x in low]
            chi = [colpoly(Q, k, r, -2) for r in range(R)]
            for r in range(R):
                assert (vv(chi[r]) == q0) == (dd[r] != e[r]), (ks, k, r)
            dis = [r for r in range(R) if dd[r] != e[r]]
            assert dis and d == dis[0] + R * q0, (ks, k, dis, d)
            dis_range.append(len(dis))
            ties += e[r0]
            losses += dis[0] < r0
    assert dict(stat) == {"classical": 42, ("q0", 1): 26, ("q0", 2): 8, ("q0", 3): 8}, dict(stat)
    assert min(dis_range) == 1 and max(dis_range) == 11 and ties == 6 and losses == 4, (min(dis_range), max(dis_range), ties, losses)
    return descent, dict(deep), (min(dis_range), max(dis_range)), ties, losses


if __name__ == "__main__":
    t0 = time.time()
    descent, deep, dr, ties, losses = run()
    print(f"(1) descent relation exact on {descent} level pairs; (2) staircase (live, holds): {deep}; (3) disagreeing rays per live reading below the Lucas order: {dr[0]} to {dr[1]}, ties at the Lucas ray {ties}, losses {losses}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
