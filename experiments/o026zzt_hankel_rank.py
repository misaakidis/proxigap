"""Rank of the key-equation Hankel under even/odd decimation.

For a sequence s of length N = 2^n, N >= 2, the key-equation Hankel has
N/2 rows and N/2 + 1 columns, entry (i, j) equal to s_{i+j}. This uses
every symbol: the last entry is the corner. Length 1 is the 1 by 1 matrix
(s). For a syndrome pair (a, b) the matrix H_N(a, b) is the vertical stack
of the two Hankel matrices. The sector syndromes are the even and odd
subsequences, and H_{N/2} is the same stack on each pair.

Claims asserted, exact rank over Q:
  [X] N = 2, a = (0, 0), b = (1, 1):
      H = [[0, 0], [1, 1]] has rank 1,
      H_even = [[0], [1]] has rank 1,
      H_odd = [[0], [1]] has rank 1.
      This is the lexicographically first counterexample in {0, 1}^2 x {0, 1}^2.
  [T] the constant syndrome a = 0, b = (1, ..., 1) has ranks 1, 1, 1 at
      N = 4, 8, 16;
  [T] among the 256 binary pairs at N = 4, 105 disagree, and the
      lexicographically first is a = (0, 0, 0, 0), b = (0, 0, 1, 0),
      with ranks 2, 1, 0.
Runtime: under a second.
"""
from fractions import Fraction


def hankel(seq):
    length = len(seq)
    if length == 1:
        rows, cols = 1, 1
    else:
        rows = length // 2
        cols = length - rows + 1
    return [[seq[i + j] for j in range(cols)] for i in range(rows)]


def stack(a, b):
    return hankel(a) + hankel(b)


def decimate(seq, parity):
    return tuple(seq[i] for i in range(parity, len(seq), 2))


def rank(rows):
    matrix = [[Fraction(entry) for entry in row] for row in rows]
    nrows = len(matrix)
    ncols = len(matrix[0])
    rk = 0
    col = 0
    while rk < nrows and col < ncols:
        pivot = next((i for i in range(rk, nrows) if matrix[i][col] != 0), None)
        if pivot is None:
            col += 1
            continue
        matrix[rk], matrix[pivot] = matrix[pivot], matrix[rk]
        pivot_value = matrix[rk][col]
        for j in range(col, ncols):
            matrix[rk][j] /= pivot_value
        for i in range(nrows):
            if i != rk and matrix[i][col] != 0:
                factor = matrix[i][col]
                for j in range(col, ncols):
                    matrix[i][j] -= factor * matrix[rk][j]
        rk += 1
        col += 1
    return rk


def ranks(a, b):
    whole = rank(stack(a, b))
    even = rank(stack(decimate(a, 0), decimate(b, 0)))
    odd = rank(stack(decimate(a, 1), decimate(b, 1)))
    return whole, even, odd


def check_rank_samples():
    assert rank([[1, 0], [0, 1]]) == 2
    assert rank([[1, 1], [1, 1]]) == 1
    assert rank([[0, 0], [0, 0]]) == 0
    assert rank([[0, 0, 1], [0, 1, 0]]) == 2


def check_smallest():
    a, b = (0, 0), (1, 1)
    assert stack(a, b) == [[0, 0], [1, 1]]
    assert stack(decimate(a, 0), decimate(b, 0)) == [[0], [1]]
    assert stack(decimate(a, 1), decimate(b, 1)) == [[0], [1]]
    assert ranks(a, b) == (1, 1, 1)
    first = None
    failures = 0
    for a0 in (0, 1):
        for a1 in (0, 1):
            for b0 in (0, 1):
                for b1 in (0, 1):
                    pair = ((a0, a1), (b0, b1))
                    got = ranks(*pair)
                    if got[0] != got[1] + got[2]:
                        failures += 1
                        if first is None:
                            first = (pair, got)
    assert failures == 3
    assert first == (((0, 0), (1, 1)), (1, 1, 1))


def check_constant(length):
    a = (0,) * length
    b = (1,) * length
    assert ranks(a, b) == (1, 1, 1)


def check_binary_n4():
    first = None
    failures = 0
    for mask_a in range(16):
        a = tuple((mask_a >> i) & 1 for i in range(4))
        for mask_b in range(16):
            b = tuple((mask_b >> i) & 1 for i in range(4))
            got = ranks(a, b)
            if got[0] != got[1] + got[2]:
                failures += 1
                if first is None or (a, b) < first[0]:
                    first = ((a, b), got)
    assert failures == 105, failures
    assert first == (((0, 0, 0, 0), (0, 0, 1, 0)), (2, 1, 0))
    # the matrix of that pair, for the record
    assert stack((0, 0, 0, 0), (0, 0, 1, 0)) == [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 1],
        [0, 1, 0],
    ]


if __name__ == "__main__":
    check_rank_samples()
    check_smallest()
    for n in (4, 8, 16):
        check_constant(n)
    check_binary_n4()
    print("PASS")
