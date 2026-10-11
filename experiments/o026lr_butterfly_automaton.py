"""o026lr -- the configuration as a cellular automaton: the tile-tree adder of section M11 is a radix-2 decimation-in-frequency butterfly on
the row of chiral classes (stage t pairs cell i with cell i + L/2^t), its parity layer is a finite-state automaton whose root bit is the parity
law, and the depth bits of the digit accidents (section M13) are the second binary digits of Walsh-Hadamard coefficients, i.e. the second
layer of the integer XOR-butterfly on the same row (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M14).

Conventions of o026lk (tree recursion), o026lo (bitmask rules).  Row: cell i holds class 1 + 4i, i < L = n/4.  Stage t (t = 1 .. log2 L)
combines cells i and i + L/2^t inside blocks of size L/2^(t-1), i.e. siblings at the current top digit M - t: digit 5 (a tile's two classes),
then 4, 3, 2 at level 64.  A cell's state is (E(v, m), N(v, m)) for m = 0 .. 5; its parity layer is N(v, m) mod 2.

Claims.
  (1) [P] The butterfly is the tree.  Cells i and i + L/2^t differ exactly in digit M - t of the class, so the DIF butterfly's pairs are the tile
          tree's siblings, from the tile (stage 1, digit M - 1) to the root (digit 2), and the adder of section M11 is this automaton:
          energies combine by min-plus with the cross term 2^digit j(m - j), counts by convolution.  Checked: the root parity bit equals the
          parity law on 400 census rows at level 64.
  (2) [T] Space-time diagrams of the parity layer (state = N(v, m) mod 2 for m = 0 .. 5).  A full tile's stage-1 state is 101000: the 0 at m = 1
          is its two interchangeable classes, the XOR cancellation of section M11; a half tile is 110000, an empty one 100000.  For the square
          seed [1, 5, 9, 17, 25, 49, 57] the root state is 110100 (count 4, accident); for [1, 13, 41, 57, 85, 101, 117] it is 110101 (count 7,
          excess 0).
  (3) [P] / [T] The second layer is Walsh.  For a frame point c and a digit j put W_j(c) = sum over the points of (-1)^(digit j of (k - c)), a
          Walsh-Hadamard (square-wave) coefficient of the occupancy row.  With |S| = 7 odd, W_j(c) is odd: its first binary digit is constant,
          and section M13's bit is its second, P_j(c) = ((7 - W_j(c))/2) mod 2.  For the cousin top quads fe = 48 - 8 P3 reads: W_8(c) = 3 mod 4 ->
          48, W_8(c) = 1 mod 4 -> 40 (512 of 512).  The Walsh-Hadamard transform is the integer XOR-butterfly on the same row, so the depth bit of
          a digit accident is a second-layer output of the second automaton on the configuration.
Runtime: [X] about 3 s -> under 1 s (review, M20).  The prize is not proved.
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402
from o026lk_tree_adder import tree  # noqa: E402

n = 64
L = n // 4
INF = 10 ** 9
CLASSES = list(range(1, n, 4))


def butterfly(cs):
    occ = set(c % n for c in cs)
    cells = [([0, 0 if c in occ else INF] + [INF] * 4, [1, 1 if c in occ else 0] + [0] * 4) for c in CLASSES]
    rows, digit = [], n.bit_length() - 2
    while len(cells) > 1:
        span, new = len(cells) // 2, [None] * (len(cells) // 2)
        for i in range(span):
            a, b = cells[i], cells[i + span]
            E, N = [INF] * 6, [0] * 6
            for m in range(6):
                for j in range(m + 1):
                    if a[0][j] >= INF or b[0][m - j] >= INF:
                        continue
                    e = a[0][j] + b[0][m - j] + (2 ** digit) * j * (m - j)
                    if e < E[m]:
                        E[m], N[m] = e, a[1][j] * b[1][m - j]
                    elif e == E[m]:
                        N[m] += a[1][j] * b[1][m - j]
            new[i] = (E, N)
        rows.append([''.join(str(x % 2) for x in N) for E, N in new])
        cells, digit = new, digit - 1
    return cells[0], rows


if __name__ == "__main__":
    t0 = time.time()
    rng = random.Random(4)
    for _ in range(300):
        cs = rng.sample(CLASSES, 7)
        (E, N), _ = butterfly(cs)
        Et, Nt = tree(cs, 2, n.bit_length() - 1)
        assert E[5] == Et[5] and N[5] == Nt[5], cs
    print(f"(1) DIF butterfly = tile tree adder (E_min and the count) on 300 random sets [{time.time() - t0:.0f} s]")
    C = Cyc(n)
    for cs, root, fe in (([1, 5, 9, 17, 25, 49, 57], '110100', 40), ([1, 5, 9, 17, 29, 33, 49], '110100', 72),
                         ([1, 13, 41, 57, 85, 101, 117], '110101', 0)):
        (E, N), rows = butterfly(cs)
        assert rows[-1] == [root] and sum(data(C, cs)) == fe and (root[-1] == '1') == (fe == 0), (cs, rows[-1])
    (E, N), rows = butterfly([1, 5, 9, 17, 25, 49, 57])
    assert rows[0].count('101000') == 2 and rows[0].count('110000') == 3 and rows[0].count('100000') == 3
    print(f"(2) space-time: full tile 101000 at stage 1, root 110100 (accident) / 110101 (excess 0) [{time.time() - t0:.0f} s]")
    for cs, c, fe in (([1, 5, 9, 17, 25, 49, 57], 1, 40), ([1, 5, 9, 29, 37, 57, 61], 29, 48)):
        W = sum((-1) ** ((((k - c) % n) >> 3) & 1) for k in cs)
        assert fe == sum(data(C, cs)) == 48 - 8 * (((7 - W) // 2) % 2) and W % 4 == (1 if fe == 40 else 3), (cs, W)
    print(f"(3) cousin depth = 48 - 8 x (second binary digit of the Walsh coefficient W_8(c)) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
