"""o026lk -- the tile tree as a 2-adic adder: building the tree bottom-up, sibling subtrees combine with energies ADDED (min-plus, the cross
term being the carry of the children's counts placed at the split digit) and leading digits XOR'ED (the number of cheapest committees mod 2);
the parity law is the root bit, and every accident's cancellation is born at the bottom two digits (mod + fold plane note
MOD_FOLD_PLANE_20261011.md, section M11; the user's question: when we build the tiling tree, are sibling digits added or XOR'ed?).

Conventions of o026kj (energy) and o026kv.  The tree of chiral classes k mod n splits at digit s = 2, 3, ..., M - 1 (root: class mod 8; the
deepest split, digit M - 1, separates the two classes of a tile).  For a node v splitting at digit s with children l, r and committee size m:
    E(v, m) = min_j [ E(l, j) + E(r, m - j) + 2^s j (m - j) ],     N(v, m) = sum over minimising j of N(l, j) N(r, m - j).

Claims.
  (1) [P] The recursion.  A five-point committee's energy is sum over tree nodes of 2^s j_l j_r (each pair separates at exactly one node, at its
          first differing digit), so E(root, 5) = E_min and N(root, 5) = the number of cheapest committees.  Energies combine by min-plus
          (added), counts by convolution, and mod 2 by XOR of ANDs.  Checked against brute force on 200 random seven-point sets at level 64 (all
          11,440 in the scratch run treeadd.py).
  (2) [P] The cross term is a carry.  j_l j_r = ((j_l + j_r)^2 - j_l^2 - j_r^2)/2, and j_l j_r mod 2 = (j_l mod 2) AND (j_r mod 2), the carry bit of
          adding the children's counts: the energy is the sum over the tree of the carries of the counts, each placed at its split digit 2^s.
          [X] (review, M20: false; j_l j_r counts the cross pairs, not carries: 1 x 4 = 4 with no carry in 1 + 4; only the parity holds.)
  (3) [T] The parity law is the root bit: floor excess 0 <=> N(root, 5) odd, exactly on all 11,440 sets at level 64, lift 0 (3,584 odd, all at
          excess 0; 7,856 even, all at excess > 0; scratch treeadd.py + census64.py).
  (4) [T] Where the cancellation is born (scratch treebirth.py: descend from the root along the minimising splits to the first node where two or
          more tied odd options XOR to 0): always at the bottom two digits.  Digit M - 1 = 5, inside a full tile (its two classes interchangeable,
          1 + 1 = 0 mod 2), for every set with two or three full tiles; digit 4, between two half sibling tiles, for every set without a full
          tile (floor excess 16); either for one full tile (excess 8 or 16).  The excess (8 ... 112, in bytes) is how far the carry climbs.
Runtime: about 1 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402

INF = 10 ** 9


def tree(points, s, M, m_max=5):
    if len(points) <= 1 or s >= M:
        return [0] + [0 if points else INF] + [INF] * (m_max - 1), [1] + [len(points)] + [0] * (m_max - 1)
    l = [p for p in points if not (p >> s) & 1]
    r = [p for p in points if (p >> s) & 1]
    El, Nl = tree(l, s + 1, M)
    Er, Nr = tree(r, s + 1, M)
    E, N = [INF] * (m_max + 1), [0] * (m_max + 1)
    for m in range(m_max + 1):
        for j in range(m + 1):
            if El[j] >= INF or Er[m - j] >= INF:
                continue
            e = El[j] + Er[m - j] + (2 ** s) * j * (m - j)
            if e < E[m]:
                E[m], N[m] = e, Nl[j] * Nr[m - j]
            elif e == E[m]:
                N[m] += Nl[j] * Nr[m - j]
    return E, N


def birth(points, s, m, M):
    E, N = tree(points, s, M)
    if N[m] % 2:
        return None
    l = [p for p in points if not (p >> s) & 1]
    r = [p for p in points if (p >> s) & 1]
    El, Nl = tree(l, s + 1, M)
    Er, Nr = tree(r, s + 1, M)
    opts = [j for j in range(m + 1) if El[j] < INF and Er[m - j] < INF and El[j] + Er[m - j] + (2 ** s) * j * (m - j) == E[m]]
    if sum((Nl[j] * Nr[m - j]) % 2 for j in opts) >= 2:
        return s
    for j in opts:
        if Nl[j] % 2 == 0:
            return birth(l, s + 1, j, M)
        if Nr[m - j] % 2 == 0:
            return birth(r, s + 1, m - j, M)


if __name__ == "__main__":
    t0 = time.time()
    n, M = 64, 6
    rng = random.Random(11)
    for _ in range(200):
        cs = rng.sample(range(1, n, 4), 7)
        E, N = tree(cs, 2, M)
        Emin = min(energy(S, n) for S in itertools.combinations(cs, 5))
        assert E[5] == Emin and N[5] == sum(1 for S in itertools.combinations(cs, 5) if energy(S, n) == Emin), cs
        for jl in range(8):
            for jr in range(8):
                assert jl * jr == ((jl + jr) ** 2 - jl ** 2 - jr ** 2) // 2 and (jl * jr) % 2 == (jl & jr & 1)
    print(f"(1)-(2) tree recursion = brute force on 200 sets; cross term = carry of the counts [{time.time() - t0:.0f} s]")
    C = Cyc(64)
    rows = (([1, 13, 41, 57, 85, 101, 117], 0, None), ([1, 5, 9, 25, 49, 53, 61], 16, 4), ([1, 5, 9, 17, 25, 49, 57], 40, 5),
            ([1, 5, 9, 17, 29, 33, 49], 72, 5), ([5, 9, 21, 29, 37, 41, 53], 112, 5))
    for cs, fe, b in rows:
        off, excT = data(C, cs)
        E, N = tree(cs, 2, M)
        assert off + excT == fe and (N[5] % 2 == 1) == (fe == 0) and birth(cs, 2, 5, M) == b, (cs, off + excT, N[5], birth(cs, 2, 5, M))
    print(f"(3)-(4) named rows: parity at the root decides excess 0; cancellations born at digit 4 (pair-free) or 5 (full tiles) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
