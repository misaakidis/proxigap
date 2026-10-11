"""o026nh -- the corner identities of a seven-point seed: the lift digit never reaches the mixed term's main part, complementary corners
cancel every minimal opening exactly, and the naive tie lemma fails (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M27).

Conventions of o026mw (split G = O_a + O_b + M), o026my (Delta_J, inclusion-exclusion over open pairs), o026mz ((W*) v(G) <= v(Delta_full) + n/2).
A corner F is a choice of orientation for every quarter-turn pair (the lift of each partner point); F^c flips every orientation.

Claims.
  (1) [P] (lane L1) The lift digit is invisible to the four committees taking one point of each pair.  For y1 = u y0 with u^2 = -1,
          c(y1) = -c(y0) and K(y1, y0) = -K(y0, y1), so the product c(y1) K(y0, y1) = c(y0) K(y1, y0): the hole factor of the outsider and the
          cross weight to it do not depend on which point of the pair the committee holds.  The lift digit K(x_a, x_a') (at nu = n/2) therefore
          enters these four committees as one common factor, and the mixed term's main part is lift-blind to every depth.  Checked exactly.
  (2) [T] (lane L3) Complementary corners have equal depth (H) on two-pair seeds (the handedness law): the named rows here at every lift of
          the singles; lanes: all 2,240 complementary pairs at 64.  [X] for three pairs: the lane checked 8 base-lift patterns per seed (280 pairs),
          but on the orbit the complementary corners differ on 32 of the 128 lifts (292 against 276 at the lift of 33), so (H) fails there.  [P] With every opening t(-i) = i t(i) and every piece of a
          seven-point seed having |J| in {p - 1, p}, i^(p-1) G(F) - G(F^c) = i^(p-1) (1 - i) Delta_full + R_F, all minimal openings cancelling
          exactly (R_F the cofactors' orientation changes): section 191's mirror half made exact.  (H) and the bound (C) on the combination give
          (W*) for two-pair seeds; neither is derived, and for three pairs (H) is false.
  (3) [X] (lane L3) The naive tie lemma "two tied partial sums cancel at most n/2 past the tie" fails: on the orbit at the lift of 33,
          Delta_AT + Delta_BT and Delta_AB + Delta_ABT tie at floor + 72 and G lands at floor + 112, 40 past the tie (lanes: 684 of 3,850 two-pair
          and 228 of 2,428 three-pair ties at 64 fail it).  What holds is (W*) itself, with Delta_full the deepest piece.
Runtime: about 8 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, lifted  # noqa: E402
from o026mw_seed_mixed_transfer import split  # noqa: E402


def floor_(C, cs):
    return 4 * len(cs) + C.n + min(energy(S, C.n) for S in itertools.combinations(cs, 5))


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(64)
    n = 64
    # (1) the product identity
    c = lambda k: C.add(C.mono(2 * k), C.mono(-2 * k))
    for k0 in range(1, 2 * n, 4):
        for du in (n // 2, 3 * n // 2):                       # y1 = i y0 or -i y0
            k1 = k0 + du
            # K(s, t) (x_s - x_t) = x_s + x_t: compare c(y1) (y0 + y1) (y1 - y0) with c(y0) (y1 + y0) (y0 - y1) up to the common denominator
            lhs = C.mul(c(k1), C.mul(C.add(C.mono(k0), C.mono(k1)), C.sub(C.mono(k1), C.mono(k0))))
            rhs = C.mul(c(k0), C.mul(C.add(C.mono(k1), C.mono(k0)), C.sub(C.mono(k0), C.mono(k1))))
            assert lhs == rhs
    print(f"(1) c(y1) K(y0, y1) = c(y0) K(y1, y0) for y1 = +-i y0: the lift digit is a common factor of the 1-1 committees [{time.time() - t0:.0f} s]")
    # (2) complementary corners have equal depth
    for CC, cs in ((C, [9, 13, 29, 37, 45, 49, 61]), (C, [1, 5, 9, 17, 29, 33, 49]), (Cyc(128), [1, 5, 9, 37, 53, 65, 73])):
        m = CC.n
        prs = [(x, y) for x, y in itertools.combinations(cs, 2) if (y - x) % m == m // 2]
        r = [x for x in cs if all(x not in p for p in prs)]
        (a, a2), (b, b2) = prs
        for L in range(8):
            rr = [x + m * ((L >> j) & 1) for j, x in enumerate(r)]
            V = {(sa, sb): CC.val(split(CC, rr, (a, a2 + m * sa), (b, b2 + m * sb))[0]) for sa in (0, 1) for sb in (0, 1)}
            assert V[(0, 0)] == V[(1, 1)] and V[(0, 1)] == V[(1, 0)], (cs, L, V)
    S0 = [1, 5, 9, 17, 33, 37, 49]
    same = 0
    for L in range(128):
        base = lifted(S0, L, n)
        flip = [k + (n if c_ in (33, 49, 37) else 0) for k, c_ in zip(base, S0)]   # flip every pair's partner
        same += C.val(C.G(base)) == C.val(C.G(flip))
    assert same == 96
    print(f"(2) complementary corners have equal depth on the named two-pair seeds; on the orbit only on 96 of 128 lifts [{time.time() - t0:.0f} s]")
    # (3) the naive tie lemma fails on the orbit at the lift of 33
    pairs = {"A": (1, 33), "B": (17, 49), "T": (5, 37)}
    ks = dict(zip(S0, lifted(S0, 16, n)))

    def GJ(J):
        kk = dict(ks)
        for X in "ABT":
            if X not in J:
                kk[pairs[X][1]] = (kk[pairs[X][0]] + n) % (2 * n)
        return C.G([kk[c_] for c_ in S0])
    Gs = {J: GJ(J) for rr in range(4) for J in itertools.combinations("ABT", rr)}

    def Delta(J):
        d = [0] * n
        for rr in range(len(J) + 1):
            for K in itertools.combinations(J, rr):
                d = C.add(d, C.scal((-1) ** (len(J) - rr), Gs[K]))
        return d
    F = floor_(C, S0)
    low = C.add(Delta(("A", "T")), Delta(("B", "T")))
    high = C.add(Delta(("A", "B")), Delta(("A", "B", "T")))
    assert C.val(low) - F == 72 and C.val(high) - F == 72 and C.val(Gs[("A", "B", "T")]) - F == 112
    print(f"(3) orbit: the two partial sums tie at 72 and G lands at 112, 40 past the tie: the naive tie lemma fails [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
