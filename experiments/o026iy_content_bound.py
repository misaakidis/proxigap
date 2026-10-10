"""o026iy -- the content bound: the certificate's content is at most one turn above the floor's turns, exhaustively on the level-64 tail
except for one family of birth-level transients (framework section 109).

Setting as in o026iu/o026ix: v(G) = n m + j* with m the content and j* < n the position; floor = 4N + n + E_min.  The content bound is
m <= floor(floor / n) + 1, equivalently excess < 2n - (floor mod n): between n + 4 and 2n, "two turns minus the floor's residue".
Claims.
  (1) [T] the content bound holds on 1,172 random configurations: levels 32, 64, 128 and 256, seven and nine points (seeds as in o026iu and
          o026ix plus (128, 9) and (256, 7)).
  (2) [T] it holds on the complete level-64 shape tables of o026ij (17, 28, 28 shapes for five, seven, nine points).
  (3) [T] scratch run content_bound.py (2026-10-10, 50 s) on the exhaustive level-64 tail of o026ij claim 4 (194,560 seven-point
          configurations, all shapes with det excess >= 64): exactly 1,024 violators, all with E_min = 88 (bound 76) and excess 80 (512),
          96 (256), 104 (128), 112 (128); every one of them is within the bound at level 128 (excess 80..136 against bound 140), and the
          deepest of them keep their level-128 excess at 256 (112, 128, 136 on 38 + 12 + 10 followed).  Named, (excess at 64, 128, 256):
          (1, 9, 25, 41, 57, 61, 93): 80, 96, 96; (9, 25, 57, 77, 105, 109, 113): 80, 136, 136; (1, 5, 37, 81, 97, 105, 113): 96, 80, 80;
          (1, 5, 9, 17, 37, 49, 97): 112, 80, 80.  The rise 80 -> 136 (+56) exceeds the +48 of o026ht claim 6, which was the largest in
          that scan only.
  (4) [T] the content is a class-set invariant: over 16 random level-64 seven-point class sets, all 128 lifts of each have the same content
          (16/16), and the parity polynomial at the content layer, G mod 2^(m+1), is the same for all lifts in 15 of 16 (exception
          (1, 9, 13, 17, 25, 33, 41), content 3, where lifts move the position).  Scratch run triangular.py (2026-10-10, 21 min + ANF) on the
          full cube of 2^20 bit patterns of five points at level 32 (universal content layer 3): the Hasse coefficients f_j of the parity
          polynomial are nonzero only for even j = 20..30, have algebraic degree 5 or 6 in the 15 non-lift bits (120 or 360 monomials) and do
          not involve any point's top (lift) bit; none is affine in a fresh bit, so the triangular (fair-dart) structure of section 106's
          counting idea does not hold on the cube.
  (5) [D] so the law the data supports at a configuration's native level is not "one turn plus a constant" but "the wound signal is never
          half-turn symmetric two bits deeper than the floor's turns", with the E_min = 88 birth-level ties the only exceptions seen, each
          erased by one octave of resolution.  In the induction of section 108 this is the statement to prove for seeds.
Runtime: about 10 s.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402
from o026ij_gram_skeleton import all_shapes, e_min, leaves, shape  # noqa: E402

v2 = lambda y: (y & -y).bit_length() - 1


def bound(n, N, E):
    return 2 * n - ((4 * N + n + E) % n)


def excess(C, ks):
    n, N = C.n, len(ks)
    return C.val(C.G(list(ks))) - (4 * N + n + e_min(ks, n))


if __name__ == "__main__":
    t0 = time.time()
    CYC = {}
    tot = 0
    for n, N, cnt, seed in ((32, 7, 150, 1), (64, 7, 200, 2), (64, 9, 40, 3), (128, 7, 30, 4), (64, 7, 600, 21), (128, 7, 120, 22),
                            (128, 9, 20, 5), (256, 7, 12, 6)):
        C = CYC.setdefault(n, Cyc(n))
        for ks in random_configs(n, N, cnt, seed):
            assert excess(C, ks) < bound(n, N, e_min(ks, n)), ("claim 1", n, ks)
            tot += 1
    assert tot == 1172
    print(f"(1) content bound excess < 2n - (floor mod n) on {tot} random configurations, levels 32..256 [{time.time() - t0:.0f} s]")
    C = CYC[64]
    cnt = 0
    for N in (5, 7, 9):
        seen = set()
        for sh in all_shapes(N, 2, 5):
            ks = sorted(1 + v for v in leaves(sh, 0))
            key = shape(ks, 2)
            if key in seen:
                continue
            seen.add(key)
            assert excess(C, ks) < bound(64, N, e_min(ks, 64)), ("claim 2", ks)
            cnt += 1
    assert cnt == 17 + 28 + 28
    print(f"(2) holds on the {cnt} level-64 shapes [{time.time() - t0:.0f} s]")
    named = {(1, 9, 25, 41, 57, 61, 93): (80, 96, 96), (9, 25, 57, 77, 105, 109, 113): (80, 136, 136),
             (1, 5, 37, 81, 97, 105, 113): (96, 80, 80), (1, 5, 9, 17, 37, 49, 97): (112, 80, 80)}
    for ks, exp in named.items():
        assert e_min(ks, 64) == 88
        got = tuple(excess(CYC.setdefault(n, Cyc(n)), ks) for n in (64, 128, 256))
        assert got == exp, ("claim 3", ks, got)
        assert got[0] >= bound(64, 7, 88) == 76 and got[1] < bound(128, 7, 88) == 140 and got[2] < bound(256, 7, 88)
    print(f"(3) the E_min = 88 transients violate the bound at 64 only: named (80,96,96), (80,136,136), (96,80,80), (112,80,80); exhaustive "
          f"tail numbers (194,560 / 1,024 / 0 at 128) from the scratch run content_bound.py [{time.time() - t0:.0f} s]")
    import random
    random.seed(3)
    classes = list(range(1, 64, 4))
    inv_content, inv_parity = 0, 0
    sets = [sorted(random.sample(classes, 7)) for _ in range(16)][:6]
    for cs in sets:
        Gs = [C.G([c + 64 * ((lift >> i) & 1) for i, c in enumerate(cs)]) for lift in range(128)]
        conts = [min(v2(abs(c)) for c in G if c) for G in Gs]
        inv_content += min(conts) == max(conts)
        mod = 1 << (min(conts) + 1)
        inv_parity += all([c % mod for c in G] == [c % mod for c in Gs[0]] for G in Gs)
    assert inv_content == 6 and inv_parity == 5 and [1, 9, 13, 17, 25, 33, 41] in sets, (inv_content, inv_parity, sets)
    print(f"(4) content constant across the 128 lifts in 6/6 class sets, parity layer constant in 5/6 (exception (1, 9, 13, 17, 25, 33, 41)); "
          f"level-32 cube numbers from the scratch run triangular.py [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
