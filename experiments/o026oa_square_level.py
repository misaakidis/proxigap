"""o026oa -- the square class is a property of the level, not of the configuration: the depth of the fold-plane cosine is conserved along the
chain, Hensel makes the norm product a square at every level below that depth, the seed level is where the turn first shrinks below the
angle, and the accident is the extra root approximation there; one octave up every square is a non-square and every accident is gone
(framework section 213).

Setting (sections 49, 194, 211, 212).  For a configuration k read at level n: e_tie(n) = v(T~) - v(q1) - v(q~2) in level-n own units (the depth of
cos phi), e_cf = j0 - ord q1-bar - ord q~2-bar its carry-free part, acc(n) = v(G) - n - j0 the accident, M~ the norm product in Q_2(zeta_(n/2)).

Claims.
  (1) [T] conservation: on the sixteen sign patterns of the section-110 orbit, on the two five-point squares, on the H counterexample and on its
          excess-72 cousin, e_tie read at 128 equals e_cf (the same number at 64 and 128), and the depth at 128 is the carry-free order: every
          accident of level 64 disappears one octave up (the zeros on the 64-circle are inside the 128-circle).
  (2) [P] / [T] Hensel's bound (section 49) says e_tie(n) <= n unless M~ is a square at that level.  Since e_tie is conserved down the chain while
          the turn n halves, M~ must be a square at every level n < e_tie in the tie case: on every set here M~ is a square at 64 exactly when
          e_tie > 64 (68, 76, 84) and a non-square at 128 where the same e_tie < 128.  The square class belongs to the level.
  (3) [T] at 64, e_tie = e_cf + acc: acc = 16, 16, 32, 24 on the four square sign patterns (the lift accidents; near root 2 e_tie - n beyond its
          carry-free value 2 e_cf - n by 2 acc), acc = -32, -24, -16, -16 on the four loss patterns (non-squares: the true angle is shallower
          than its Lucas value, the zeros beyond the circle), acc = 0 elsewhere and on every row at 128.  So at the seed level the angle leaves
          its Lucas value in both directions, up only through a square.
  (4) [D] (W*) in this language: |acc| <= n/2, i.e. the near root is within 2 e_cf of the anti-certificate and a loss is at most half a turn;
          the orbit attains both 32 = n/2.  Measured, not derived.
Runtime: about 6 s.
"""
import itertools
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026ny_fold_plane_radii as ny  # noqa: E402
import o026nz_root_approximation as nz  # noqa: E402


def data(n, ks):
    r = nz.analyse_root(n, ks)
    o1, o2 = ny.carry_free_pell_orders(ks)
    e_cf = r['j0'] - o1 - o2
    return dict(depth=r['vG'] - n, j0=r['j0'], e_tie=r['e_tie'], e_cf=e_cf, acc=r['vG'] - n - r['j0'], square=r['square'],
                near=(2 * r['e_tie'] - n) if r['square'] else None)


if __name__ == "__main__":
    base = [1, 5, 9, 17, 33, 37, 49]
    sets = [base[:3] + [k + 64 * l for k, l in zip(base[3:], lifts)] for lifts in itertools.product((0, 1), repeat=4)]
    sets += [[5, 21, 25, 93, 117], [13, 25, 65, 105, 121], [25, 57, 137, 149, 173, 225, 233], [117, 141, 197, 217, 221, 229, 237]]
    accs, squares64 = [], 0
    for ks in sets:
        a, b = data(64, ks), data(128, ks)
        assert b['e_tie'] == b['e_cf'] == a['e_cf'] and b['acc'] == 0 and b['depth'] == b['j0'], (ks, a, b)        # claim 1
        assert a['square'] == (a['e_tie'] > 64) and not b['square'] and b['e_tie'] < 128, (ks, a, b)                 # claim 2
        assert a['e_tie'] == a['e_cf'] + a['acc'] and abs(a['acc']) <= 32, (ks, a)                                      # claims 3, 4
        assert (a['acc'] > 0) <= a['square'] and (a['acc'] < 0) <= (not a['square']), (ks, a)
        if a['square']:
            squares64 += 1
            assert a['near'] == 2 * a['e_tie'] - 64 and a['near'] - (2 * a['e_cf'] - 64) == 2 * a['acc']
        accs.append(a['acc'])
    assert sorted(a for a in accs if a) == [-32, -24, -16, -16, 16, 16, 24, 32] and squares64 == 8
    print(f"claims 1-4 on {len(sets)} sets: e_tie(128) = e_cf (the same at 64 and 128); squares at 64 iff e_tie > 64 ({squares64} of them), none at 128;"
          f" at 64 e_tie = e_cf + acc with acc in {sorted(set(accs))}: positive only on squares (accidents), negative only on non-squares (losses), |acc| <= 32 = n/2")
    print("o026oa: all claims hold. The prize is not proved.")
