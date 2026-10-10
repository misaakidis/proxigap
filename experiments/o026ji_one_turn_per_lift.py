"""o026ji -- a single lift moves the depth by at most one turn, and the four orientations of two quarter-turn pairs are the signed sums
of four explicit parts (framework section 119).

Claims.
  (1) [T] one turn per lift: over the exhaustive level-64 tail of o026ij (194,560 seven-point configurations, 1,361,920 ordered adjacent
          lift pairs, scratch run 2026-10-10) |v(G(l)) - v(G(l xor e_a))| takes the values 0 (1,132,032), 8 (49,664), 16 (98,304),
          24 (73,728), 32 (4,096), 48 (2,048), 56 (1,024), 64 (1,024), never more; the 1,024 changes of exactly one turn are the orbit of
          section 110 (228 <-> 292).  Re-checked here on the orbit class set and on 12 random class sets with all 128 lifts.
  (2) [T] the four orientation combinations of two quarter-turn pairs with partners x', y' are G(l) = G_0 +- G_x' +- G_y' +- G_x'y' with
          G_T the part odd exactly in T (Walsh transform over the two bits).  Orbit class set (1, 5, 9, 17, 33, 37, 49), same-class partners
          33, 49: v(G_0) = v(G_x'y') = 188, v(G_x') = v(G_y') = 164, orientations 228, 276, 292, 228; different-class partners 33, 37: all four
          parts at 132, orientations 228, 228, 292, 284.  Deep tail (1, 9, 17, 49, 69, 97, 101), partners 49, 97: parts 188, 164, 164, 188,
          orientations 292, 228, 228, 276.
  (3) [D] with (1), the content bound at level 64 is the statement that the content can rise by at most one turn through the whole lift
          cube from the untied lifts, which the affine law of section 111 restricts to half the cube; a proof of (1) would give the seed
          bound up to one turn at the native level.
Runtime: about 5 s.
"""
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

n = 64
C = Cyc(n)


def lift_cube(cs):
    return [C.val(C.G([c + n * ((l >> i) & 1) for i, c in enumerate(cs)])) for l in range(1 << len(cs))]


def parts(ks, i1, i2):
    Gs = {}
    for s1 in (0, 1):
        for s2 in (0, 1):
            kk = list(ks)
            kk[i1] = (kk[i1] + n * s1) % (2 * n)
            kk[i2] = (kk[i2] + n * s2) % (2 * n)
            Gs[(s1, s2)] = C.G(kk)
    P = {}
    for T in ((0, 0), (1, 0), (0, 1), (1, 1)):
        acc = [0] * n
        for (s1, s2), G in Gs.items():
            acc = C.add(acc, C.scal((-1) ** (s1 * T[0] + s2 * T[1]), G))
        P[T] = C.val(acc) - 2 * n          # divide by 4
    return [C.val(G) for G in (Gs[(0, 0)], Gs[(0, 1)], Gs[(1, 0)], Gs[(1, 1)])], P


if __name__ == "__main__":
    t0 = time.time()
    random.seed(17)
    sets = [[1, 5, 9, 17, 33, 37, 49]] + [sorted(random.sample(list(range(1, n, 4)), 7)) for _ in range(12)]
    deltas = Counter()
    for cs in sets:
        vals = lift_cube(cs)
        for l in range(128):
            for a in range(7):
                deltas[abs(vals[l] - vals[l ^ (1 << a)])] += 1
    assert max(deltas) == 64 and deltas[64] > 0, deltas
    assert all(d % 8 == 0 for d in deltas)
    print(f"(1) adjacent-lift changes on 13 class sets x 128 lifts: {dict(sorted(deltas.items()))}, max 64 [{time.time() - t0:.0f} s]")
    ori, P = parts([1, 5, 9, 17, 33, 37, 49], 4, 6)
    assert ori == [228, 276, 292, 228] and P == {(0, 0): 188, (1, 0): 164, (0, 1): 164, (1, 1): 188}, (ori, P)
    ori, P = parts([1, 5, 9, 17, 33, 37, 49], 4, 5)
    assert ori == [228, 228, 292, 284] and set(P.values()) == {132}, (ori, P)
    ori, P = parts([1, 9, 17, 49, 69, 97, 101], 3, 5)
    assert ori == [292, 228, 228, 276] and P == {(0, 0): 188, (1, 0): 164, (0, 1): 164, (1, 1): 188}, (ori, P)
    print(f"(2) four-orientation parts: same-class partners (188, 164, 164, 188) -> 228/276/292/228; different-class all 132 -> 228/228/292/284; "
          f"tail (188, 164, 164, 188) -> 292/228/228/276 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
