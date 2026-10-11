"""o026ln -- the accidents identified in the tree-adder framing (section M11): at level 64 every accident is a cancellation born at the bottom
of the tile tree; 82 percent climb exactly as the tree's integer arithmetic says (the first energy tier with an odd committee count) with no
lift dependence, and the other 18 percent are exactly the top quads, where the next digit of the cross units cuts the carry short and the lifts
enter (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M12).

Conventions of o026lk (tree recursion), o026kj (skeleton), o026kt (W_tree), o026kv ((tie offset, excT); floor excess = their sum).
The tree's generating function F(root, 5) = {E: number of five-point committees of energy E} is computed bottom-up by
F(v, m) = sum_j F(l, j) F(r, m - j) q^(2^s j (m - j)); the "first odd tier" is the least E with an odd count, measured from E_min.

Claims.
  (1) [T] Exhaustively at level 64, lift 0 (scratch accidents.py, all 11,440 seven-class sets): 7,856 accidents (floor excess > 0, exactly the
          sets with an even root count, section M11), all born at the bottom two digits of the tile tree.
  (2) [T] Tree accidents: 6,480 of them (82 percent) satisfy skeleton = first odd tier = floor excess, so the lift part is 0.  They are all
          the accidents with W_tree <= 36, the W = 40 sets below equality (skeleton < 36) and 16 octagon sets; their excess is 8, 16, 24 or 32.
          No certificate digit beyond the counting enters: the excess is read off the tile tree by integer arithmetic.
  (3) [T] Digit accidents: the other 1,376 are top quads, namely all 512 W = 40 equality sets (skeleton 36) and 864 of the 880 W = 48 (octagon)
          sets.  Here the tree's counts stay even up to a deep tier (first odd tier 32 to 96 above the floor), but the actual skeleton is 32, 36
          or 44: the second digit of the cross units brings a residue in early (or, at W = 40, lands on the odd tier and moves it by +4).
          [X] (review, M20: per M13 and section 164 the skeleton is a carry-free parallelogram identity; only u is second-layer.)  The lift
          part u = floor excess - skeleton ranges over 0 ... 68 here and only here.  Every accident deeper than 32 is a digit accident, as are the
          388 square-class sets of section M7 and the maximum 112 (the section 110 orbit).
Runtime: [X] about 5 s -> about 1 s (review, M20).  The prize is not proved.
"""
import collections
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import skeleton  # noqa: E402
from o026kt_square_waves import W_tree  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402

n, M = 64, 6


def gen(points, s, m_max=5):
    if len(points) <= 1 or s >= M:
        return [collections.Counter({0: 1}), collections.Counter({0: len(points)}) if points else collections.Counter()] + \
               [collections.Counter() for _ in range(m_max - 1)]
    l = [p for p in points if not (p >> s) & 1]
    r = [p for p in points if (p >> s) & 1]
    Fl, Fr = gen(l, s + 1), gen(r, s + 1)
    F = [collections.Counter() for _ in range(m_max + 1)]
    for m in range(m_max + 1):
        for j in range(m + 1):
            for el, nl in Fl[j].items():
                for er, nr in Fr[m - j].items():
                    F[m][el + er + (2 ** s) * j * (m - j)] += nl * nr
    return F


def first_odd(cs):
    F = gen(cs, 2)[5]
    return min(E for E, N in F.items() if N % 2) - min(F)


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(n)
    tree_rows = (([1, 5, 9, 25, 49, 53, 61], 16), ([1, 5, 9, 17, 33, 37, 53], 24), ([1, 5, 9, 13, 17, 33, 41], 16))
    digit_rows = (([1, 5, 9, 17, 25, 49, 57], 36, 32, 40), ([1, 5, 9, 13, 25, 37, 45], 36, 48, 40), ([1, 5, 9, 17, 29, 33, 49], 44, 96, 72),
                  ([1, 5, 9, 17, 25, 33, 49], 32, 64, 32), ([5, 9, 21, 29, 37, 41, 53], 44, 72, 112))
    for cs, fe in tree_rows:
        off, excT = data(C, cs)
        assert off + excT == fe and skeleton(C, cs) == fe == first_odd(cs) and W_tree(cs, n) <= 40, cs
    for cs, sk, fo, fe in digit_rows:
        off, excT = data(C, cs)
        assert off + excT == fe and skeleton(C, cs) == sk and first_odd(cs) == fo and W_tree(cs, n) in (40, 48), (cs, skeleton(C, cs), first_odd(cs))
    print(f"(2) tree accidents: skeleton = first odd tier = floor excess (16, 24, 16); "
          f"(3) digit accidents on top quads: skeleton 36/32/44 against first odd tier 32/48/96/64/72, floor excess up to 112 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
