"""o026iz -- the exceptions to the content bound are one Galois orbit, and the tie is the orientation parity of two quarter-turn pairs
(framework section 110).

Setting: level 64, seven points, E_min = 88, the 1,024 configurations of o026iy claim 3 that violate the content bound at their birth level.
A quarter-turn pair is two points k, k + 32 of a class set (mod 64); its two lifts (top bits) put the pair at x_b = +i x_a or -i x_a, the
relative lift bit being the pair's orientation.
Claims.
  (1) [T] the 1,024 are one Galois orbit: the 16 class sets {a * (1, 5, 9, 17, 33, 37, 49) mod 64 : a = 1 mod 4}, each with exactly 64 of its
          128 lifts tying, excess 80 (32 lifts), 96 (16), 104 (8), 112 (8) against 48 on the other 64.  Shape: a lone point and two quarter-turn
          pairs on one side of the finest split, one quarter-turn pair on the other.  Scratch count from the tail data: the E_min = 88 class
          sets there form 8 orbits of 16, four of this shape with maximal excess 112, 72, 56, 56 and four of the other shape with maximal
          excess 32; (1, 5, 9, 25, 37, 41, 57) is the same shape outside the orbit with excess 48 or 56 on every lift.  The tie is an orbit
          property, not a shape property.
  (2) [T] orientation parity: every class set of the orbit has three quarter-turn pairs, two of which share a class mod 8 (pairs A, B); the
          tie indicator over the 7 lift bits is affine, tie iff rel(A) xor rel(B) = c (c = 0 or 1 by class set), on all 16 class sets; the
          lifts of the third pair and of the lone point do not enter.
  (3) [T] inside the tie the depth is not affine: for (1, 5, 9, 17, 33, 37, 49) the indicator of excess 96 has algebraic degree 3 and that of
          112 degree 4 in the lift bits.
  (4) [D] the accident of the induction of section 108, made explicit: two Euler pairs (antipodal one fold down) whose orientations +-i agree
          in parity, a chirality coincidence that the birth level cannot resolve and the next octave does (o026iy claim 3).
Runtime: about 6 s.
"""
import itertools
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ij_gram_skeleton import shape  # noqa: E402


def anf(ind, V):
    a = ind[:]
    for b in range(V):
        for p in range(1 << V):
            if not (p >> b) & 1:
                a[p | (1 << b)] ^= a[p]
    return [p for p in range(1 << V) if a[p]]


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    cs0 = (1, 5, 9, 17, 33, 37, 49)
    orbit = sorted({tuple(sorted((a * c) % n for c in cs0)) for a in range(1, n, 4)})
    assert len(orbit) == 16
    key0 = shape(list(cs0), 2)
    assert key0 == (2, (3, (), (4, (5, (), ()), (5, (), ()))), (5, (), ())), key0
    total_tie, rule_ok = 0, 0
    deg = {}
    for cs in orbit:
        cs = list(cs)
        assert shape(cs, 2) == key0
        pairs = [(a, b) for a, b in itertools.combinations(range(7), 2) if (cs[a] - cs[b]) % n == 32]
        assert len(pairs) == 3
        same = [(a, b) for a, b in pairs if sum(1 for c, d in pairs if cs[c] % 8 == cs[a] % 8) == 2]
        assert len(same) == 2
        (a1, b1), (a2, b2) = same
        exc = []
        for lift in range(128):
            ks = [c + n * ((lift >> i) & 1) for i, c in enumerate(cs)]
            exc.append(C.val(C.G(ks)) - (28 + n + 88))
        dist = Counter(exc)
        assert dist == {48: 64, 80: 32, 96: 16, 104: 8, 112: 8}, (cs, dist)
        total_tie += sum(e >= 76 for e in exc)
        par = [((l >> a1) ^ (l >> b1) ^ (l >> a2) ^ (l >> b2)) & 1 for l in range(128)]
        cval = {par[l] for l in range(128) if exc[l] >= 76}
        rule_ok += len(cval) == 1 and all((par[l] in cval) == (exc[l] >= 76) for l in range(128))
        if tuple(cs) == cs0:
            for val in (96, 112):
                deg[val] = max(bin(p).count("1") for p in anf([1 if e == val else 0 for e in exc], 7))
    assert total_tie == 1024 and rule_ok == 16, (total_tie, rule_ok)
    print(f"(1)-(2) one orbit of 16 class sets, 64 tying lifts each (1,024), excess 48 / 80 / 96 / 104 / 112 = 64 / 32 / 16 / 8 / 8; tie iff "
          f"rel(A) xor rel(B) = c on 16/16 [{time.time() - t0:.0f} s]")
    cs = [1, 5, 9, 25, 37, 41, 57]
    assert shape(cs, 2) == key0 and tuple(cs) not in set(orbit)
    dist = Counter(C.val(C.G([c + n * ((lift >> i) & 1) for i, c in enumerate(cs)])) - (28 + n + 88) for lift in range(128))
    assert dist == {48: 64, 56: 64}, dist
    print("(1) same shape outside the orbit, (1, 5, 9, 25, 37, 41, 57): excess 48 or 56 on every lift, no tie")
    assert deg == {96: 3, 112: 4}, deg
    print(f"(3) inside the tie: indicator of excess 96 has degree 3, of 112 degree 4, in the lift bits")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
