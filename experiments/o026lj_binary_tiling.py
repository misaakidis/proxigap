"""o026lj -- the tiling in binary: a tile (a point's Klein rectangle plus its quarter turn) is the exponent with its top two binary digits
forgotten, the tiles form a binary tree on the remaining digits, the fold merges sibling classes into antipodal pairs, and at level 64 the
tie offset and the square class are read off the configuration's tile word, with one carry for the octagon (mod + fold plane note
MOD_FOLD_PLANE_20261011.md, section M10).

Conventions of o026kv.  Chiral class k mod n (lift-free), tile t = k mod n/2 (digits 2 .. M - 2), within-tile digit M - 1, lift digit M.
A configuration's tile word: each tile empty, half (one class) or full (both classes, a quarter-turn pair).

Claims.
  (1) [P] The dictionary.  Forgetting digit M (the antipode) gives the class, i.e. the Klein rectangle {+-x, +-1/x}; forgetting digits M - 1 and M
          gives the tile, the rectangle plus its quarter turn (the D4 orbit of section 96).  In nested radicals the tile forgets the two outermost
          signs: all 8 points of a tile share eta(x^4) = 2cos 4theta (the point folded twice), and different tiles have different eta(x^4).  The two
          classes of a tile differ in digit M - 1 only: pair energy n/2, the deepest siblings of the binary tree, while archimedeanly a quarter turn
          apart.  Tiles at tree distance s (first different digit s) carry pair energy 2^s.  The fold k -> 2k shifts the digits up: a full tile
          becomes an antipodal pair (section 116's factor), two full tiles an exact zero.  Archimedeanly the tiles' central squares (section M9)
          are nested frames ordered by the distance d = |t - n/4| in clicks to the hole: half-side sin(pi/4 - pi d/n), one odd d per tile.  Checked
          at levels 32, 64, 128.
  (2) [T] Level 64, exhaustively at lift 0 (scratch census64.py + tilebin.py, tilebin2.py): with two full tiles, the tie offset is a function of
          the tile word (the split digit s of the full tiles and the split digits of the three half tiles from them) in most cells, and the square
          class is a binary rule:
          no octagon (s = 3): square <=> the two sibling tiles (digit-4 partners) of the full tiles are both half and the last point lies in the
              other half of the tree (split digit 2): 256 of 3840 two-pair sets, no exception (offset -28, excT 68 or 76; the same tiles with all
              three points in the other half give offset +20);
          octagon (s = 4): square <=> the two points in the other half differ in digit 3 and the point in the cousin subtree sits at +n/8 clicks
              (not -n/8) from the orientation-0 tile, i.e. its digit 4 equals digit 3 of that tile: a carry from digit 3 into digit 4.  128 of
              128, the other orientation ramified at offset 4.
  (3) [T] Level 128 (scratch two128v.py, oct128.py samples): the no-octagon rule generalises as "full tiles split at digit s >= 3, both digit-5
          siblings half, last point outside the split subtree": all 15 sampled sets of that shape are square (offset -(n/2 - 4)), covering 15
          of the 16 sampled no-octagon square rows; the remaining one, [113, 177, 129, 193, 105, 77, 197] (split digit 4, offset +4, excT 132),
          has the level-64 octagon family's tile pattern without an octagon.  The octagon carry rule holds at level 64 lift 0 only (with random
          lifts at 128 it is not necessary).
Runtime: [X] about 5 s -> about 1 s (review, M20).  The prize is not proved.
"""
import cmath
import collections
import math
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402

v2 = lambda x: 99 if x == 0 else (x & -x).bit_length() - 1
bit = lambda x, j: (x >> j) & 1


def tile_word(cs, n):
    occ = collections.defaultdict(list)
    for c in cs:
        occ[(c % n) % (n // 2)].append(c % n)
    full = sorted(t for t, v in occ.items() if len(v) == 2)
    half = sorted(t for t, v in occ.items() if len(v) == 1)
    return full, half


def no_octagon_rule(cs, n):
    M = n.bit_length() - 1
    full, half = tile_word(cs, n)
    if len(full) != 2 or not 3 <= v2(full[0] ^ full[1]) <= M - 3:
        return False
    s = v2(full[0] ^ full[1])
    sib = {full[0] ^ (1 << (M - 2)), full[1] ^ (1 << (M - 2))}
    rest = [t for t in half if t not in sib]
    return sib <= set(half) and len(rest) == 1 and v2(rest[0] ^ full[0]) < s


def octagon_rule_64(cs):
    full, half = tile_word(cs, 64)
    if len(full) != 2 or v2(full[0] ^ full[1]) != 4:
        return None
    t0 = [t for t in full if bit(t, 4) == 0][0]        # lift 0: orientation-0 tile
    other = [t for t in half if v2(t ^ t0) == 2]
    cousin = [t for t in half if v2(t ^ t0) == 3]
    if len(other) != 2 or len(cousin) != 1:
        return False
    return bit(other[0], 3) != bit(other[1], 3) and bit(cousin[0], 4) == bit(t0, 3)


if __name__ == "__main__":
    t0 = time.time()
    # (1) dictionary
    for n in (32, 64, 128):
        C = Cyc(n)
        seen = {}
        for k in range(1, 2 * n, 4):
            t = (k % n) % (n // 2)
            e4 = tuple(C.add(C.mono(4 * k), C.mono(-4 * k)))
            for j in range(4):                                     # the D4 orbit: quarter turns and mirror
                for s in (1, -1):
                    kk = (s * k + j * (n // 2)) % (2 * n)
                    assert tuple(C.add(C.mono(4 * kk), C.mono(-4 * kk))) == e4
            assert seen.setdefault(e4, t) == t
        assert len(seen) == n // 8
        ds = sorted(abs(t - n // 4) for t in range(1, n // 2, 4))
        assert ds == list(range(1, n // 4, 2))
        for t in range(1, n // 2, 4):
            th = math.pi * t / n
            assert abs(min(abs(math.cos(th)), abs(math.sin(th))) - math.sin(math.pi / 4 - math.pi * abs(t - n // 4) / n)) < 1e-12
    print(f"(1) tiles = k mod n/2, one eta(x^4) per tile (n/8 tiles), frames ordered by d = |t - n/4| [{time.time() - t0:.0f} s]")
    # (2) level 64 named rows: tile rules against the fold-plane data
    C64 = Cyc(64)
    rows64 = (([1, 5, 9, 17, 25, 49, 57], True), ([1, 5, 13, 21, 29, 37, 45], True), ([1, 5, 9, 13, 25, 37, 45], False),
              ([1, 5, 9, 17, 33, 37, 53], False), ([1, 5, 9, 17, 29, 33, 49], True), ([1, 5, 9, 17, 33, 45, 49], True),
              ([1, 5, 9, 13, 25, 41, 57], False), ([1, 5, 9, 17, 25, 33, 49], False))
    for cs, sq in rows64:
        off, excT = data(C64, cs)
        assert (excT >= 60) == sq, cs
        oct_ = octagon_rule_64(cs)
        pred = no_octagon_rule(cs, 64) if oct_ is None else oct_
        assert pred == sq, (cs, pred, sq)
    print(f"(2) level-64 named rows: no-octagon tree rule and octagon carry rule agree with the square class [{time.time() - t0:.0f} s]")
    # (3) level 128 named rows
    C128 = Cyc(128)
    for ks, sq, rule in (([5, 69, 53, 117, 37, 61, 85], True, True), ([109, 45, 37, 101, 77, 5, 57], True, True),
                         ([45, 109, 101, 37, 13, 69, 21], False, False), ([113, 177, 129, 193, 105, 77, 197], True, False)):
        off, excT = data(C128, ks)
        assert (excT >= 124) == sq and no_octagon_rule(ks, 128) == rule, (ks, off, excT)
    assert data(C128, [113, 177, 129, 193, 105, 77, 197]) == (4, 132)
    print(f"(3) level 128: the generalised tree rule on named rows; the offset-+4 exception [113, 177, 129, 193, 105, 77, 197] [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
