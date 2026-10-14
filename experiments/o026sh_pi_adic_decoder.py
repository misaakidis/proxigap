"""o026sh -- the pi-adic decoder: for a two-word pencil (x^a, x^b) over Z[zeta] and a set S of k + 1 + e points of the polygon, the piercing
precision M*(S) is the largest M such that some gamma makes every k-th divided difference of x^a + gamma x^b over S vanish modulo pi^M
(pi = zeta - 1, v(2) = n pi-units in Cyc(n) = Z[zeta_2n]); M* = infinity means S is pierced exactly.  Fibre unions of the KKH pencil are
pierced exactly, random sets only to a finite precision of one to four turns, and the lane's half-turn accidents are invisible to every
two-word pencil tried: the four structured seven-point readings with certificate depths 20, 28, 26, 24 have the same decoder precision for
all twelve pencils (places note section 11, framework section 246).

Setting.  Divided differences of x^j over a (k+1)-set are V(S') h_(j-k)(S'); for each (k+1)-subset S' = S minus e points the pair
(A, B) = (V h_(a-k), V h_(b-k)); with i0 the subset of minimal v(B), the precision is min over the other subsets of v(A_i B_0 - A_0 B_i) - v(B_0)
(exact arithmetic in Cyc, valuations by the Pascal transform), v(A_0) if v(A_0) < v(B_0), and infinity if all minors vanish.

Claims.
  (1) [T] KKH on antipodal pairs at n = 16 (mu_32, m = 2, r = 3, k = 4, words x^6, x^4, e = 1): all 560 unions of three pairs are pierced exactly;
          300 random 6-sets (seed 7) have precisions between 18 and 58 pi-units (one to 3.6 turns), none exact.
  (2) [T] KKH on four-point fibres (m = 4, r = 2, k = 4, words x^8, x^4, e = 3): all 28 fibre unions pierced exactly; 300 random 8-sets have
          precisions between 24 and 40, 107 of them exactly 24 (one and a half turns), none exact.
  (3) [T] level 64, k = 5, e = 1, the orbit, the two accidents (d = 28, 26) and the loss set (d = 24) of sections 237 and 244: for each of
          twelve pencils (x^a, x^b) and the same twelve with the Chebyshev words y^a, y^b at y = x + 1/x, the four readings have one and the same
          precision, although their certificate depths are 20, 28, 26, 24; on the six random sets no pencil has precision equal to 8 d plus a
          constant.  The lane's accident lives in the chirality sheets of its real-form alternant, not in any two-word pencil.
  (4) [D] the aliasing picture: the alias weight at the sampling point is the value of x^(2^k) there, 1 on the polygon, -1 at a primitive
          2n-th root, -2 u at the ramified point, Pascal's central coefficient; at 2 the frequency line wraps onto a spiral staircase with a
          factor 2 per wrap, a turn is one wrap, the Lucas order the first wrap with an odd coefficient, an accident the interference of two
          wraps through the single carry, the square.  Not proved.
Runtime: about 1 min.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026rn_octave_ring import pmul, ptilde  # noqa: E402
from o026sb_orbit_formula import d_tower, live  # noqa: E402


def hcomplete(C, vals, J):
    h = [C.mono(0)] + [[0] * C.n for _ in range(J)]
    for v in vals:
        for j in range(1, J + 1):
            h[j] = C.add(h[j], C.mul(v, h[j - 1]))
    return h


def vander_val(C, vals):
    return sum(C.val(C.sub(vals[j], vals[i])) for i in range(len(vals)) for j in range(i + 1, len(vals)))


def precision(C, pts, a, b, k):
    m = len(pts)
    e = m - k - 1
    assert e >= 1 and a > b >= k
    elems = []
    for drop in itertools.combinations(range(m), e):
        sub = [p for i, p in enumerate(pts) if i not in drop]
        h = hcomplete(C, sub, a - k)
        elems.append((h[a - k], h[b - k], vander_val(C, sub)))
    vBs = [None if C.val(hb) is None else vv + C.val(hb) for ha, hb, vv in elems]
    if all(v is None for v in vBs):
        vAs = [None if C.val(ha) is None else vv + C.val(ha) for ha, hb, vv in elems]
        return None if all(v is None for v in vAs) else min(v for v in vAs if v is not None)
    i0 = min((v, i) for i, v in enumerate(vBs) if v is not None)[1]
    ha0, hb0, vv0 = elems[i0]
    vA0 = None if C.val(ha0) is None else vv0 + C.val(ha0)
    if vA0 is not None and vA0 < vBs[i0]:
        return vA0
    Ms = []
    for i, (ha, hb, vv) in enumerate(elems):
        if i != i0:
            vd = C.val(C.sub(C.mul(ha, hb0), C.mul(ha0, hb)))
            Ms.append(None if vd is None else vv + vv0 + vd - vBs[i0])
    return None if all(v is None for v in Ms) else min(v for v in Ms if v is not None)


def run():
    t0 = time.time()
    C = Cyc(16)
    rng = random.Random(7)
    stats = []
    for m, r, k, a, b in ((2, 3, 4, 6, 4), (4, 2, 4, 8, 4)):
        fib = {}
        for u in range(32):
            fib.setdefault((m * u) % 32, []).append(u)
        cosets = list(fib.values())
        exact = sum(precision(C, [C.mono(u) for c in cs for u in c], a, b, k) is None for cs in itertools.combinations(cosets, r))
        hist = {}
        for _ in range(300):
            M = precision(C, [C.mono(u) for u in sorted(rng.sample(range(32), r * m))], a, b, k)
            hist[M] = hist.get(M, 0) + 1
        stats.append((exact, hist))
    assert stats[0][0] == 560 and None not in stats[0][1] and min(stats[0][1]) == 18 and max(stats[0][1]) == 58  # (1)
    assert stats[1][0] == 28 and None not in stats[1][1] and min(stats[1][1]) == 24 and max(stats[1][1]) == 40 and stats[1][1][24] == 107  # (2)
    C = Cyc(64)
    rng = random.Random(2026)
    sets = [[1, 5, 9, 17, 33, 37, 49], [1, 17, 49, 97, 5, 37, 9], [1, 17, 33, 113, 5, 37, 9], [5, 9, 17, 37, 65, 97, 113]]
    while len(sets) < 10:
        ks = sorted(rng.sample(range(1, 128, 4), 7))
        if live(ks, 64):
            sets.append(ks)
    depths = [d_tower(pmul([-2, 1], ptilde(ks)), 3) for ks in sets]
    assert depths[:4] == [20, 28, 26, 24]
    pencils = ((7, 6), (8, 6), (9, 7), (10, 6), (10, 8), (12, 8), (13, 9), (14, 10), (16, 8), (17, 13), (21, 13), (24, 16))
    offsets = 0
    for a, b in pencils:
        for real in (False, True):
            pts_of = (lambda ks: [C.add(C.mono(u), C.mono(-u)) for u in ks]) if real else (lambda ks: [C.mono(u) for u in ks])
            Ms = [precision(C, pts_of(ks), a, b, 5) for ks in sets]
            assert len(set(Ms[:4])) == 1 and Ms[0] is not None, (a, b, real, Ms[:4])  # (3): the four structured readings agree
            diffs = {M - 8 * d for M, d in zip(Ms[4:], depths[4:])}
            offsets += len(diffs) == 1
    assert offsets == 0  # (3): no pencil tracks the lane's depth with a constant offset on the random sets
    print(f"(1) pairs: {stats[0][0]} fibre unions exact, random precisions {min(stats[0][1])}..{max(stats[0][1])}; (2) m = 4: {stats[1][0]} exact, "
          f"random {min(stats[1][1])}..{max(stats[1][1])} with {stats[1][1][24]} at 24; (3) the four structured readings (depths {depths[:4]}) share one precision "
          f"for all {2 * len(pencils)} pencils, no constant offset on the random sets")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
