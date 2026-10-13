"""o026rp -- the Euler characteristic on the polar fold plane: wrap the coefficients of the real certificate Q = Psi / y_2 around the polygon
of the level (period 2^k), so that each ray r carries the column polynomial Q_r(X) = sum_q Q_(q 2^k + r) X^q; since c_n^(2^k) = -2 (1 + eps)
with eps three halves of a turn deep (o026ro), the reading of the ray is to leading order its weighted Euler characteristic at the square,
chi_r = Q_r(-2), and the depth is the least action over the rays, d_n(Q) = min_r (r + 2^k v2(chi_r)), exact on every finite reading tested;
the readings where the certificate vanishes are those where the anomaly cancels the Euler characteristic completely (framework section 229).

Setting.  Level n = 8 2^k, c_n = 2 cos(4 pi / n), v(c_n) = 1, v(2) = 2^k = one turn; Q in Z[c] from o026rn; d_n(Q) exact by the octave
coordinates; the Lucas order j = ord_c (Q mod 2) and q0 = floor(j / 2^k) its turn count.

Claims.
  (1) [P] c^(q 2^k + r) = c^r (-2)^q (1 + eps)^q, so Q(c_n) = sum_r c_n^r [ Q_r(-2) + (-2) eps Q_r'(-2) + ... ]: the leading term of every ray
          is the Euler characteristic of its column with weight (-2)^q at turn q, the square octave; the corrections are the jets of the
          column at the square times powers of the anomaly, each at least three halves of a turn deeper.
  (2) [T] d_n(Q) = min_r (r + 2^k v2(Q_r(-2))) on every finite reading: the sixteen lifts of the orbit at 256, 128, 64, 32 and random
          chiral sets at five, seven and nine points at 256, 128, 64 (the count printed), ties included; on every reading where Q(c_n) = 0
          exactly (events: coincidences and antipodal pairs) the least action of the Euler characteristics is finite and the vanishing is
          the anomaly cancelling it completely.
  (3) [T] the weight must be a turn: with X = -1 (the classical Euler characteristic) the prediction fails on every reading; with X = +2 (the
          point instead of the square) it agrees on all but one reading, the random seven-set (141, 173, 213, 229, 269, 441, 505) at 64 where
          the sign decides between 26 and 27: the sign of the square is visible exactly at a tie, as section 228 says.
  (4) [P] given (2), turn conservation at a live level is: some ray has v2(Q_r(-2)) <= q0, i.e. the Euler characteristics of the columns
          are never all divisible by 2^(q0 + 1).  On the Lucas ray r0 = j mod 2^k the terms below q0 are even and the term at q0 is odd, so
          v2(chi_(r0)) = q0 unless a term at q0 - 1 that is 2 mod 4 ties with it, the two-coefficient tie of section 228 in these variables.
Runtime: about 5 min.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import coords, pmul, ptilde, v2  # noqa: E402


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def columns(Q, k, X):
    out = [0] * 2 ** k
    for e, q in enumerate(Q):
        if q:
            out[e % 2 ** k] += q * X ** (e >> k)
    return out


def pred(Q, k, X=-2):
    vals = [r + 2 ** k * v2(abs(x)) for r, x in enumerate(columns(Q, k, X)) if x]
    return min(vals) if vals else None


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def run():
    base = [1, 5, 9, 17, 33, 37, 49]
    rng = random.Random(229)
    sets = [(base[:3] + [kk + 64 * b for kk, b in zip(base[3:], bits)], (5, 4, 3, 2)) for bits in itertools.product((0, 1), repeat=4)]
    sets += [(sorted(rng.sample(range(1, 512, 4), 7)), (5, 4, 3)) for _ in range(16)]
    sets += [(sorted(rng.sample(range(1, 256, 4), 5)), (4, 3)) for _ in range(8)]
    sets += [(sorted(rng.sample(range(1, 256, 4), 9)), (4, 3)) for _ in range(6)]
    finite = dead = 0
    hit = {-2: 0, -1: 0, 2: 0}
    conserved, off = 0, []
    for ks, levels in sets:
        Q = pmul([-2, 1], ptilde(ks))
        j = next(e for e, q in enumerate(Q) if q % 2)
        for k in levels:
            d = d_tower(Q, k)
            p = pred(Q, k)
            if d is None:
                assert p is not None
                dead += 1
                continue
            finite += 1
            for X in hit:
                hit[X] += pred(Q, k, X) == d
            if pred(Q, k, 2) != d:
                off.append((ks, 8 * 2 ** k, pred(Q, k, 2), d))
            assert p == d, (ks, k, p, d)  # (2)
            ch = columns(Q, k, -2)
            q0 = j // 2 ** k
            if live(ks, 8 * 2 ** k):
                assert min(v2(abs(x)) for x in ch if x) <= q0  # (4) turn conservation in the Euler characteristics
                conserved += 1
    assert hit[-2] == finite and hit[-1] == 0 and hit[2] == finite - 1, (hit, finite)
    assert off == [([141, 173, 213, 229, 269, 441, 505], 64, 26, 27)], off
    return finite, dead, hit, conserved, off


if __name__ == "__main__":
    t0 = time.time()
    finite, dead, hit, conserved, off = run()
    print(f"(2) depth = least action of the column Euler characteristics at the square on all {finite} finite readings; {dead} dead readings have finite least action (the anomaly cancels it); (3) matches with weight -1: {hit[-1]}, with +2: {hit[2]}, the one reading where the sign of the square is visible: {off}; (4) turn conservation in the Euler characteristics on {conserved} live readings")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
