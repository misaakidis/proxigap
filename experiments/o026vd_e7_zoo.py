#!/usr/bin/env python3
"""
o026vd — the e_7 zoo at conductor 32: the unexplained minimal error supports of the dominant monomial line, dissected (round note §196;
computation by lane T, scripts and outputs in notes/o026_scripts/e7zoo_20261020/).

Runtime: about 5 s (exact checks of the committed representatives in Z[zeta_32]).  The classification runs (explain.py 79 s,
combined.py 381 s, ties.py about 5 min) are lane T's scratch runs, committed.

Setting.  The monomial line x^16, x^24 on mu_32 at k = 16, agreement margin 2: a 14-set T is bad iff e_7(T) = 0 (round note §191(c)).
Its minimal supports with trivial stabiliser: 50 688 sets = 1584 rotation classes = 99 affine orbits.

Claims.
(1) [T] Product closure (term-wise splits T = A ⊔ B with sizes 2+12, 4+10, 6+8 and every term e_i(A) e_{7-i}(B) zero) explains 416 classes
    (13 312 sets); the residue is 1168 classes (37 376 sets, 73 affine orbits), committed as exotic_e7.txt, none with a term-wise split.
(2) [T] In the residue, 912 classes lie on one-parameter torsion cosets with non-generic ties, most often a mirror pair moving as
    x -> xy, x' -> x'/y over a 12-point core B with e_6(B) = 0 and x x' = -e_7(B)/e_5(B), the core vanishing being itself exotic; 208
    classes (6656 sets, 13 affine orbits), committed as isolated_e7.txt, lie on no such coset with support |A| + |C| <= 6: candidate
    isolated torsion points.
(3) [T], asserted here exactly: every committed representative has e_7(T) = 0 in Z[zeta_32] and trivial stabiliser in the affine group
    {a -> u a + b}; for the 208 isolated ones e_7 is the only vanishing e_j (1 <= j <= 13), and their parity split (|T_e|, |T_o|) is (9, 5) or
    (5, 9) for 160 of 208.
(4) [T] None of them is built from the conductor-16 zoo (64 nine-sets with e_2 = 0): pull-backs are excluded by the trivial stabiliser,
    no parity class equals a zoo set, and containments are at chance level.  The residue comes from cancellation between the two parity
    classes: both components of the parity descent cancel with 2 to 4 nonzero terms each.

The prize is not proved.
"""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'notes', 'o026_scripts', 'e7zoo_20261020')
N, H = 32, 16


def esyms(A):
    """e_j(zeta^A) in Z[zeta_32] as vectors of length 16 (zeta^16 = -1), j = 0..|A|"""
    r = np.zeros((len(A) + 1, N), dtype=np.int64)
    r[0, 0] = 1
    for a in A:
        r[1:] = r[1:] + np.roll(r[:-1], a, axis=1)
    return r[:, :H] - r[:, H:]


def stabiliser_trivial(A):
    S = frozenset(A)
    for u in range(1, N, 2):
        for b in range(N):
            if (u, b) == (1, 0):
                continue
            if frozenset((u * a + b) % N for a in A) == S:
                return False
    return True


def load(name, skip=0):
    """exotic_e7.txt lines are 'j a_1 ... a_14' (the index j = 7 first); isolated_e7.txt lines are the 14 exponents"""
    return [list(map(int, l.split()))[skip:] for l in open(os.path.join(D, name)) if l.strip()]


def main():
    exo = load('exotic_e7.txt', skip=1)
    iso = load('isolated_e7.txt')
    assert len(exo) == 1168 and len(iso) == 208
    for A in exo:
        assert len(A) == 14 and not esyms(A)[7].any(), A
        assert stabiliser_trivial(A), A
    split = 0
    for A in iso:
        E = esyms(A)
        assert not E[7].any()
        assert all(E[j].any() for j in range(1, 14) if j != 7), A
        assert stabiliser_trivial(A)
        ne = sum(1 for a in A if a % 2 == 0)
        split += (ne, 14 - ne) in ((9, 5), (5, 9))
    assert split == 160, split
    print("residue: %d classes with e_7 = 0 exactly and trivial affine stabiliser" % len(exo))
    print("isolated: %d classes, only e_7 vanishes, parity split (9,5)/(5,9) for %d" % (len(iso), split))
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
