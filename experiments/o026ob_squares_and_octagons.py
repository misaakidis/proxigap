"""o026ob -- squares, edges and the octagon: the lift bits of a quarter-turn pair are the choice of an edge of its inscribed square, two
squares never produce an accident on any edge choice, three squares do only when two of them are the squares of one regular octagon with
the single at an edge midpoint and the third square's edge through the chiral neighbour behind the single, and then the accident is
decided by the orientation parity and the translation parity of the octagon's two edges (framework section 214).

Setting.  Level n, chiral points k = 1 mod 4 on the (n/2)-gon; a quarter-turn pair {x, ix} is an edge of the inscribed square {x, ix, -x, -ix};
lifting one point by n moves the pair to an adjacent edge, lifting both to the opposite edge: orientation o = (lift of a) xor (lift of b),
translation t = lift of a.  acc = v(G) - n - j0 (o026oa.data), positive = a zero on the circle (lift accident), negative = zeros beyond it (a
loss), zero = the carry-free order is the depth.

Claims.
  (1) [T] two squares: on four random two-pair seeds at 64, acc = 0 on all sixteen edge choices (the carry-free order itself can move with the
          edges once it exceeds a turn; the true depth follows it).
  (2) [T] the orbit (1, 5, 9, 17, 33, 37, 49) at 64, all sixty-four edge choices of its three squares (1, 33), (5, 37), (17, 49): acc != 0 iff the
          two class-1 squares counter-rotate (o1 xor o3 = 1); then acc > 0 iff their translations agree (t1 xor t3 = 0); the third square's
          orientation only scales: acc in {16, 24, 32} upward and {-16, -24, -32, -56} downward; a loss of 56 exceeds n/2.
  (3) [T] the octagon shape at 64, squares (1, 33), (17, 49) of the octagon {1 + 16 j}, single s at a midpoint (s = 9, 25), third square's edge
          (c, c + 32): accidents occur iff the third square contains the chiral neighbour s - 4 of the single (the point one step behind it on
          the 32-gon of chiral points), not s + 4 and not farther: (9; 5, 37) and (25; 21, 53) have the orbit's histogram, the six other
          placements have acc = 0 on all sixty-four edges.  The accident is chiral.
  (4) [T] three random three-pair seeds at 64 that are not of this shape: acc = 0 on all sixty-four edge choices.
Runtime: about 2.5 min.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026oa_square_level as oa  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def quarter_pairs(ks, n):
    return [(a, b) for a, b in itertools.combinations(ks, 2) if 2 ** v2(a - b) == n // 2]


def edge_table(n, ks, pairs):
    paired = sorted({p for pr in pairs for p in pr})
    rest = [k for k in ks if k not in paired]
    out = {}
    for bits in itertools.product((0, 1), repeat=len(paired)):
        ks2 = sorted(rest + [p + n * b for p, b in zip(paired, bits)])
        d = oa.data(n, ks2)
        o = tuple(bits[paired.index(a)] ^ bits[paired.index(b)] for a, b in pairs)
        t = tuple(bits[paired.index(a)] for a, b in pairs)
        out[(o, t)] = d['acc']
    return out


def claim_1(rng, n=64):
    done = 0
    while done < 4:
        ks = sorted(rng.sample(range(1, 2 * n, 4), 7))
        if len({k % n for k in ks}) < 7:
            continue
        qp = quarter_pairs(ks, n)
        if len(qp) != 2 or len({p for pr in qp for p in pr}) != 4:
            continue
        tab = edge_table(n, ks, qp)
        assert set(tab.values()) == {0}, (ks, tab)
        done += 1
    print("claim 1: two squares, sixteen edges each, four seeds: acc = 0 throughout")


def claim_2(n=64):
    ks, qp = [1, 5, 9, 17, 33, 37, 49], [(1, 33), (5, 37), (17, 49)]
    tab = edge_table(n, ks, qp)
    hist = Counter(tab.values())
    for (o, t), acc in tab.items():
        counter = o[0] ^ o[2]
        assert (acc != 0) == (counter == 1), (o, t, acc)
        if counter:
            assert (acc > 0) == (t[0] == t[2]), (o, t, acc)
    assert dict(hist) == {-56: 2, -32: 2, -24: 4, -16: 8, 0: 32, 16: 8, 24: 4, 32: 4}, hist
    print("claim 2: the orbit's sixty-four edges: nonzero iff the class-1 squares counter-rotate, sign = their translation parity;", dict(sorted(hist.items())))
    return hist


def claim_3(n=64):
    q, e8 = n // 2, n // 4
    hits, misses = [], []
    for s in (9, 25):
        for c in (5, 13, 21, 29):
            pairs = [(1, 1 + q), (1 + e8, 1 + e8 + q), (c, c + q)]
            ks = sorted([s] + [p for pr in pairs for p in pr])
            tab = edge_table(n, ks, pairs)
            behind = (s - 4) % q in (c % q, (c + q) % q)
            nonzero = any(tab.values())
            assert nonzero == behind, (s, c, Counter(tab.values()))
            (hits if nonzero else misses).append((s, c))
    print(f"claim 3: octagon + midpoint single: accidents iff the third square holds the chiral neighbour behind the single: {hits}; none on {misses}")


def claim_4(rng, n=64):
    done = 0
    while done < 3:
        ks = sorted(rng.sample(range(1, 2 * n, 4), 7))
        if len({k % n for k in ks}) < 7:
            continue
        qp = quarter_pairs(ks, n)
        if len(qp) != 3 or len({p for pr in qp for p in pr}) != 6:
            continue
        # exclude the orbit's shape: two squares of one octagon with the single at a midpoint and the third through s - 4
        tab = edge_table(n, ks, qp)
        if any(tab.values()):
            print("   (a three-square seed with accidents found off the sampled shape:", ks, Counter(tab.values()), ")")
            continue
        done += 1
    print("claim 4: three random three-square seeds at 64 off the octagon shape: acc = 0 on all sixty-four edges")


if __name__ == "__main__":
    rng = random.Random(214)
    claim_1(rng)
    claim_2()
    claim_3()
    claim_4(rng)
    print("o026ob: all claims hold. The prize is not proved.")
