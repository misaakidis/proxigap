"""o026lu -- all accidents at level 64 computed in binary, without computing a certificate: the tree adder's root bit says whether there is
an accident, the tree's own arithmetic gives the depth of the tree accidents, and the digit accidents follow bitmask rules in the top quad's
frame, ending in a carry-like cascade on the three-pair octagons (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M15).

Conventions of o026lk (tree), o026ln (first odd tier), o026lo (bitmask rules), o026kv (floor excess fe = tie offset + excT).  Level 64, lift 0.

The predictor.
  1. Root bit (section M11): fe = 0 iff the number of cheapest committees is odd.
  2. Tree accidents (section M12): if the configuration has no top quad in the equality pattern, fe = the first odd tier of the tree's
     generating function.
  3. Cousin top quads (W = 40, tile pattern of the equality set): fe = 48 - 8 P3 (section M13).
  4. Octagon top quads, two pairs: free residues (4,4,8), (8,12,12), (4,8,12) mod 16 from the base c0 -> section M13's bitmasks; otherwise fe = 32.
  5. Octagon top quads, three pairs: skeleton 44 iff the free point sits at relative residue 8 mod 16 and the third pair at 4 or 12 mod 16;
     otherwise fe = 32.  On skeleton 44 a cascade reads one bit per step and stops at the first 0:
         free point's relative digit 4 = 0                 -> 48
         third pair at 12 mod 16                           -> 56
         digit 2 of c0 = third pair's relative digit 4     -> 72
         free point's relative digit 5 = 1                 -> 80
         digit 2 of c0 = 0                                 -> 96
         else 104 or 112 (one example each; digit 3 of c0 fits: 1 -> 104, 0 -> 112, underdetermined).
     Populations 32, 16, 8, 4, 2, 1, 1: each step halves, like a carry running through a string of ones.

Claims.
  (1) [T] Exhaustively at level 64, lift 0 (scratch predictor.py over the census of section M2): the predictor gives the floor excess of all
          11,440 seven-class sets, 11,438 by the rules above and the last two by the fitted bit (tag corrected to [C] for
          the fitted bit, fitted on its own two examples; lift-0 class sets only, not every configuration; review M20).  No certificate, Pell coordinate or skeleton
          is computed: only the tile tree, the counts and a handful of relative digits.
  (2) [T] Re-checked here against the certificate itself on 300 random seven-class sets and on the cascade rows.
Runtime: about 5 s.  The prize is not proved.
"""
import collections
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kt_square_waves import W_tree  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402
from o026lk_tree_adder import tree  # noqa: E402
from o026ln_accident_taxonomy import first_odd  # noqa: E402
from o026lo_digit_accident_bitmasks import predict as bitmask  # noqa: E402

n, M = 64, 6
v2 = lambda x: 99 if x == 0 else (x & -x).bit_length() - 1
bit = lambda x, j: (x >> j) & 1


def predict_fe(cs):
    E, N = tree(cs, 2, M)
    if N[5] % 2:
        return 0
    occ = collections.defaultdict(list)
    for c in cs:
        occ[c % 32].append(c)
    full = sorted(t for t, v in occ.items() if len(v) == 2)
    half = sorted(t for t, v in occ.items() if len(v) == 1)
    w = W_tree(cs, n)
    if w == 40 and len(full) == 2 and v2(full[0] ^ full[1]) == 3:
        rel = sorted((v2(h ^ full[0]), v2(h ^ full[1])) for h in half)
        if rel in ([(2, 2)] * 3, [(2, 2), (3, 4), (4, 3)]):
            return bitmask(cs)
    if w == 48:
        c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
        octo = {(c0 + 16 * j) % n for j in range(4)}
        rest = [k for k in cs if k not in octo]
        if len(full) == 2:
            shape = tuple(sorted(((k - c0) % n) % 16 for k in rest))
            return bitmask(cs) if shape in ((4, 4, 8), (8, 12, 12), (4, 8, 12)) else 32
        prs = [(a, b) for a, b in itertools.combinations(sorted(cs), 2) if (b - a) % n == n // 2]
        tp = [p for p in prs if p[0] not in octo]
        free = [c for c in cs if all(c not in p for p in prs)]
        if not (tp and free and (free[0] - c0) % 16 == 8 and (tp[0][0] - c0) % 16 in (4, 12)):
            return 32
        rf, rt = (free[0] - c0) % n, (tp[0][0] - c0) % 32
        if bit(rf, 4) == 0:
            return 48
        if rt % 16 == 12:
            return 56
        if bit(c0, 2) == bit(rt, 4):
            return 72
        if bit(rf, 5):
            return 80
        if bit(c0, 2) == 0:
            return 96
        return 104 if bit(c0, 3) else 112
    return first_odd(cs)


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(n)
    rng = random.Random(2026)
    for _ in range(300):
        cs = sorted(rng.sample(range(1, n, 4), 7))
        assert predict_fe(cs) == sum(data(C, cs)), cs
    print(f"(2) predictor = floor excess on 300 random lift-0 seven-class sets [{time.time() - t0:.0f} s]")
    cascade = (([1, 9, 17, 21, 33, 49, 53], 48), ([1, 9, 21, 25, 41, 53, 57], 56), ([1, 5, 17, 25, 33, 37, 49], 72),
               ([5, 13, 17, 29, 45, 49, 61], 80), ([9, 25, 29, 33, 41, 57, 61], 96), ([13, 17, 29, 37, 45, 49, 61], 104),
               ([5, 9, 21, 29, 37, 41, 53], 112))
    for cs, fe in cascade:
        assert predict_fe(cs) == fe == sum(data(C, cs)), (cs, predict_fe(cs), sum(data(C, cs)))
    print(f"(2) the three-pair octagon cascade 48, 56, 72, 80, 96, 104, 112 on named rows [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
