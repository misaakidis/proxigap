"""o026jk -- the reduction to seeds after the census: class sets with at most one quarter-turn pair are lift-independent with excess at
most 16 at level 64, one-pair newborns satisfy the visibility bound with room, and the two seed lemmas are the open statements (framework
section 121).

Claims (level 64, seven points unless stated).
  (1) [T] level 32: the 8 seven-point class sets are one Galois orbit, and all 8 x 128 = 1,024 configurations have excess exactly 16.
  (2) [P given sections 112, 114, 116 and the octave rule] at most one quarter-turn pair => excess <= 16 and no lift moves the depth: zero
          pairs are lifts from level 32 (excess 16); one pair has excess E(rest) - E_min <= 16 since the pair point's chords to the rest have
          energy <= 16; the committee bound then gives margin min_a v(D_a) - v(G) >= n - excess + [min_S (E(S) - e*_S(a)) - E_min] >= 64 - 16
          - 32 = 16 > 0.  Measured on 230 such configurations: margins 40 (zero pairs) and 48 (one pair), excess 16 and 0..16.
  (3) [P given (2)] visibility slack (energies-only form) n + 20 + sum_pairs E - v(G) is 56 for zero pairs and >= 72 for one pair
          (closed form: the 11 outside pair energies minus 8); in the pair-sum normalisation of section 104 add 42.
  (4) [T] (peer census, section 120, all 11,440 class sets x 128 lifts): spread of the lift cube 0 unless >= 2 pairs, <= 64 always, 64 only
          with 3 pairs and max excess 112; u_min = 4 wherever u varies; nine points never move under lifts.  Cited, not recomputed.
  (5) [D] the two open seed lemmas at the native level: skeleton <= n - 20 and u <= 4 + n.
Runtime: about 15 s.
"""
import itertools
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


if __name__ == "__main__":
    t0 = time.time()
    C32 = Cyc(32)
    sets32 = [sorted(set(range(1, 32, 4)) - {c}) for c in range(1, 32, 4)]
    assert len({tuple(sorted((a * c) % 32 for c in sets32[0])) for a in range(1, 32, 4)}) == 8
    ex32 = Counter()
    for cs in sets32:
        for l in range(128):
            ks = [c + 32 * ((l >> i) & 1) for i, c in enumerate(cs)]
            E = min(energy(S, 32) for S in itertools.combinations(ks, 5))
            ex32[C32.val(C32.G(ks)) - (28 + 32 + E)] += 1
    assert ex32 == {16: 1024}, ex32
    print(f"(1) level 32: one Galois orbit of 8 class sets, excess 16 on all 1,024 configurations [{time.time() - t0:.0f} s]")
    n = 64
    C = Cyc(n)
    margin, slack, exc = Counter(), Counter(), Counter()
    for ks in random_configs(n, 7, 400, 77):
        ks = list(ks)
        pairs = [(a, b) for a, b in itertools.combinations(range(7), 2) if (ks[a] - ks[b]) % n == n // 2]
        if len(pairs) > 1:
            continue
        G = C.G(ks)
        v = C.val(G)
        E = min(energy(S, n) for S in itertools.combinations(ks, 5))
        ex = v - (28 + n + E)
        md = min(C.val(C.sub(G, C.G(ks[:a] + [(ks[a] + n) % 128] + ks[a + 1:]))) for a in range(7))
        p = len(pairs)
        margin[(p, md - v)] += 1
        slack[(p, n + 20 + energy(ks, n) - v)] += 1
        exc[(p, ex)] += 1
        assert ex <= 16 and md - v >= 16
        if p == 1:
            (a, b), = pairs
            rest = [ks[i] for i in range(7) if i not in (a, b)]
            assert ex == energy(rest, n) - E
            outside = energy(ks, n) - energy(rest, n)
            assert n + 20 + energy(ks, n) - v == outside - 8 and outside - 8 >= 64
    assert margin == {(0, 40): 31, (1, 48): 199} and min(s for (p, s) in slack if p == 1) == 72 and slack[(0, 56)] == 31, (margin, slack)
    print(f"(2)-(3) 230 configurations with <= 1 pair: excess {dict(sorted(exc.items()))}, margins {dict(sorted(margin.items()))}, "
          f"slack {dict(sorted(slack.items()))} [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
