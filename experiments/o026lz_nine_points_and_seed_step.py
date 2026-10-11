"""o026lz -- nine points exhaustively at level 64, and the seed step of the induction: a seed is either dominated by the one-pair value of one
of its pairs (then it is nonzero by the induction on N) or its one-pair values cancel (the accidents) (framework note section 173).

Conventions of o026gi.  For a seed X and a quarter-turn pair (a, a') of X, the one-pair value is h0 = G(X with a' moved to the antipode of a)
= -(2 - eta_a^2)^2 G_(N-2)(X minus the pair) (section 116), nonzero by the induction on N when X minus the pair is admissible.

Claims.
  (1) [T] Nine points at level 64, exhaustively (scratch run census64_9.py: all 715 free Galois orbits = 11,440 class sets x 512 lifts =
          5,857,280 certificates): no certificate vanishes; the maximal excess is 72 = 9n/8 (below the seven-point 112 = 2n - 16), attained on
          four-pair seeds made of two full octagons plus one single point, where the skeleton is 72 too (a 16-gon configuration, an 8-ball,
          has 64); no nine-point class set depends on its lifts at all; u = excess - skeleton is 0 except on three-pair seeds without an
          octagon (at most 12).  So at 64 the nine-point birth bound is smaller than the seven-point one.
  (2) [T] The seed dichotomy at 64 (seven points, all 315 seed orbits x 128 lifts, scratch run seeddom.py).  Either some pair's one-pair value
          strictly dominates, v(G - h0) > v(h0) (then G != 0 with v(G) = v(h0) = 8 + v(G_(N-2)), explicit), on 26,624 of 35,840 two-pair and
          2,752 of 4,480 three-pair configurations; or the one-pair values cancel: on every remaining two-pair configuration G is strictly
          deeper than both one-pair values (3,096 of 3,096 sampled non-dominant cases, every third lift), and on the remaining three-pair ones
          deeper than at least two of the three (556 + 23).  The cancelling seeds are the accidents; seed nonvanishing is the induction on N
          everywhere else.
  (3) [D] With section 166 this makes the open part of the prize's core statement: the octave rule's nonvanishing direction (O), and the
          nonvanishing (with a depth bound) of the cancelling seeds at their birth level.
  (4) [T] Which seeds cancel (scratch runs cancel_struct.py, cancel128.py): at 64 the two-pair seeds with W = 36 are always dominated,
          W = 40 cancel exactly when the skeleton is W - 4 = 36, octagons (W = 48) always cancel; at 128 W = 68 always dominated, W = 72 cancel
          exactly at the equality skeleton 68, W = 80 cancel at equality and on part of the rest, octagons (W = 96) always cancel.  Named rows.
Runtime: about 10 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def excess(C, ks):
    n = C.n
    E = min(sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(ks, 5))
    g = C.G([k % (2 * n) for k in ks])
    return None if not any(g) else C.val(g) - (4 * len(ks) + n + E)


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    for cs, ex, lifts in (([1, 5, 17, 21, 25, 33, 37, 49, 53], 72, range(0, 512, 37)), ([1, 5, 9, 17, 25, 33, 41, 49, 57], 64, range(0, 512, 37))):
        vals = {excess(C, [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]) for L in lifts}
        assert vals == {ex}, (cs, vals)
    print(f"(1) nine points: two octagons + a single at excess 72 and the 8-ball configuration at 64, lift-independent [{time.time() - t0:.0f} s]")

    def one_pair(cs):
        S = set(cs)
        pr = [(cs.index(c), cs.index(c + n // 2)) for c in cs if c < n // 2 and c + n // 2 in S]
        G = C.G(cs)
        out = []
        for a, b in pr:
            k2 = list(cs)
            k2[b] = (cs[a] + n) % (2 * n)
            h0 = C.G(k2)
            out.append((C.val(h0), C.val(C.sub(G, h0))))
        return C.val(G), out
    vG, out = one_pair([1, 5, 25, 33, 37, 49, 61])
    assert vG == 172 and out[0] == (172, 204)                       # dominated: G != 0 from the five-point remainder
    vG, out = one_pair([1, 5, 9, 25, 33, 41, 49])
    assert vG == 212 and all(v0 < vG and vr == v0 for v0, vr in out)  # cancelling: G deeper than both one-pair values
    print(f"(2) dominated seed (1,5,25,33,37,49,61): v(G) = v(h0) = 172 < v(G - h0) = 204; cancelling seed (1,5,9,25,33,41,49): v(G) = 212 > v(h0) = 196 [{time.time() - t0:.0f} s]")
    def dominated(cs):
        vG, out = one_pair(cs)
        return any(vr is None or vr > v0 for v0, vr in out)
    assert dominated([1, 5, 25, 33, 37, 49, 61]) and not dominated([1, 5, 9, 25, 33, 41, 49]) and not dominated([1, 5, 17, 25, 33, 49, 61])
    print(f"(4) dominated (W = 36), cancelling at W - 4 (W = 40) and on the octagon (W = 48) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
