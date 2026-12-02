"""Heard rows: the effective excess of a structured family is the number of window rows its word reaches.

Model: RS on mu_n, n = 128, k = 64, window W = 64, rung a = M + 1 = 9 with M = 8,
disagreement t = 55. The one-hole family at a point x0 is the locators
Q(x) f(x^M), Q = (x^M - x0^M)/(x - x0), with f split of degree 6 on the
fifteen coarse points other than x0^M: 5005 patterns. Field F_65537.
Syndrome s_j = sum_x w(x) x^j for j = 1..W, window rows m = 1..a.

[P] Filter and fold. Write h_m = sum_x w(x) Q(x) x^m. The window entry of
    column i at row m is h_{m + M i}. If w Q equals B(x^M) x^c on mu_n, then
    h_m = 0 unless m = -c mod M, so the pencil is zero outside the rows of
    one class and its normal rank is at most the number of those rows.
[P] A word (x - x0) A(x^M) x^c is matched to the hole x0: w Q = (x^M - x0^M)
    A(x^M) x^c. For a fixed pattern the pencil is affine in the parameter, so
    a pattern is bad for at most one parameter unless it is bad for all. When
    one row is heard, every pattern not killed by that row is bad.
[T] With rows m = 1..9, classes 1..7 and 0 are heard once and class 1 twice.
    A matched line heard once has normal rank 1 and 4810, 4830, 4826, 4826,
    4842, 4791, 4797 distinct bad parameters (the 5005 patterns less birthday
    collisions in F_65537). Heard twice: rank 2, none. Random line: rank 7,
    none. Two classes in both words: rank 2, none. One class per word: rank 2,
    one.
[T] One matched line scanned over all 128 holes: 4835 bad parameters at its
    own hole, none at the other 127. Every other hole sees it at rank 2. The
    syndrome images of the matched spaces have dimension 8, and the image for
    the hole x0 and one class meets the image for every other (hole, class)
    in zero.
[T] Second fold. A line heard twice whose coarse word plays one harmonic
    mod 2 and vanishes at the hole's antipodal pair makes all 35 = C(7, 3)
    antipodal patterns f(y^2) bad. On six such lines the distinct counts are
    recorded in SECOND_FOLD; in scratch runs they were 35 up to one birthday
    collision or one random-rate hit (34, 36). A random coarse word at the
    same rank has none.
[T] On the mu_64 model of o026zzzzx the eight carrier words occupy one
    class mod 4, heard by two window rows, and the carrier pencil has rank 2.

Runtime about 20 seconds.
The prize is not proved.
"""

import itertools
import random

import numpy as np

P = 65537
N = 128
K = 64
W = N - K
M = 8
A_WIN = M + 1
T_ERR = W - A_WIN
D = (T_ERR - (M - 1)) // M
GEN = pow(3, (P - 1) // N, P)
MU = [pow(GEN, i, P) for i in range(N)]
COARSE = [pow(GEN, M * i, P) for i in range(N // M)]
X = np.array([[pow(x, j, P) for x in MU] for j in range(1, W + 1)], dtype=np.int64)
PATTERNS = {}


def syndrome(word):
    return (X @ np.array(word, dtype=np.int64)) % P


def polymul(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] = (out[i + j] + x * y) % P
    return out


def family_matrix(s, x0):
    q = [pow(x0, M - 1 - l, P) for l in range(M)]

    def h(m):
        return sum(q[l] * int(s[m + l - 1]) for l in range(M)) % P

    return np.array(
        [[h(m + M * i) for i in range(D + 1)] for m in range(1, A_WIN + 1)],
        dtype=np.int64,
    )


def pattern_matrix(y0):
    labels = [y for y in COARSE if y != y0]
    cols = []
    for roots in itertools.combinations(labels, D):
        f = [1]
        for r in roots:
            f = polymul(f, [(-r) % P, 1])
        cols.append(f)
    return np.array(cols, dtype=np.int64).T


def rank(matrix):
    rows = [list(map(int, r)) for r in matrix]
    width = len(rows[0])
    rk = 0
    for c in range(width):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % P), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], -1, P)
        rows[rk] = [v * inv % P for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % P:
                f = rows[i][c]
                rows[i] = [(rows[i][j] - f * rows[rk][j]) % P for j in range(width)]
        rk += 1
    return rk


def count(s0, s1, x0, rng):
    y0 = pow(x0, M, P)
    if y0 not in PATTERNS:
        PATTERNS[y0] = pattern_matrix(y0)
    f = PATTERNS[y0]
    h0 = family_matrix(s0, x0)
    h1 = family_matrix(s1, x0)
    left = (h0 @ f) % P
    right = (h1 @ f) % P
    normal = max(rank((h0 + rng.randrange(P) * h1) % P) for _ in range(3))
    gammas = set()
    for c in range(f.shape[1]):
        av = left[:, c]
        bv = right[:, c]
        if not bv.any():
            continue
        i = int(np.nonzero(bv)[0][0])
        gamma = (-int(av[i]) * pow(int(bv[i]), -1, P)) % P
        if np.all((av + gamma * bv) % P == 0):
            gammas.add(gamma)
    return normal, len(gammas)


def matched(x0, c, rng):
    env = {y: rng.randrange(P) for y in COARSE}
    return [((x - x0) % P) * env[pow(x, M, P)] % P * pow(x, c, P) % P for x in MU]


def matched_image(x1, c):
    rows = []
    for y in COARSE:
        word = [
            ((x - x1) % P) * (1 if pow(x, M, P) == y else 0) * pow(x, c, P) % P
            for x in MU
        ]
        rows.append(syndrome(word))
    return np.array(rows)


def second_fold(x0, harmonic, structured, rng):
    y0 = pow(x0, M, P)
    if structured:
        inner = {}
        for y in COARSE:
            z = y * y % P
            if z not in inner:
                inner[z] = 0 if z == y0 * y0 % P else rng.randrange(P)
        coarse_word = {y: inner[y * y % P] * pow(y, harmonic, P) % P for y in COARSE}
    else:
        coarse_word = {y: (0 if y == y0 else rng.randrange(P)) for y in COARSE}
    env = {}
    for y in COARSE:
        b = coarse_word[y] * pow(y, -1, P) % P
        env[y] = rng.randrange(P) if y == y0 else b * pow((y - y0) % P, -1, P) % P
    return [((x - x0) % P) * env[pow(x, M, P)] % P * pow(x, 7, P) % P for x in MU]


SECOND_FOLD = [(2, 35), (2, 35), (2, 35), (2, 36), (2, 35), (2, 35)]


def antipodal_all_bad(s0, s1, x0):
    """Every pattern f(y^2), three roots among the seven squares other than x0^(2M), is bad."""
    y0 = pow(x0, M, P)
    squares = sorted({y * y % P for y in COARSE} - {y0 * y0 % P})
    if len(squares) != 7:
        raise AssertionError(squares)
    h0 = family_matrix(s0, x0)
    h1 = family_matrix(s1, x0)
    total = 0
    for roots in itertools.combinations(squares, 3):
        f = [1]
        for z in roots:
            f = polymul(f, [(-z) % P, 0, 1])
        vec = np.array(f, dtype=np.int64)
        av = (h0 @ vec) % P
        bv = (h1 @ vec) % P
        if not bv.any():
            return False
        i = int(np.nonzero(bv)[0][0])
        gamma = (-int(av[i]) * pow(int(bv[i]), -1, P)) % P
        if not np.all((av + gamma * bv) % P == 0):
            return False
        total += 1
    return total == 35


def heard(c):
    cls = (-c) % M
    return sum(1 for m in range(1, A_WIN + 1) if m % M == cls)


def carrier_check():
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import o026zzzzx_hole_minor as old

    mu = old.mu_group()
    x0 = mu[0]
    basis = old.locator_basis(x0)
    labels = sorted({pow(x, 2 * old.M, old.P) for x in mu})
    crng = random.Random(0)
    for _ in range(8):
        eu = {y: crng.randrange(old.P) for y in labels}
        ew = {y: crng.randrange(old.P) for y in labels}
        left = old.columns(mu, {x: (x - x0) * eu[pow(x, 2 * old.M, old.P)] % old.P for x in mu}, basis)
        right = old.columns(mu, {x: (x - x0) * ew[pow(x, 2 * old.M, old.P)] % old.P for x in mu}, basis)
        classes = {
            (old.T_ERR + r - old.M * c) % old.M
            for c in range(old.D)
            for r in range(old.A_WIN)
            if left[c][r] or right[c][r]
        }
        rows = sum(1 for r in range(old.A_WIN) if (old.T_ERR + r) % old.M in classes)
        if classes != {0} or rows != 2:
            raise AssertionError((classes, rows))
        if old.rank_at(left, right, 5) != 2:
            raise AssertionError("carrier rank")


def main():
    assert (T_ERR, D, len(COARSE)) == (55, 6, 16)
    assert [m % M for m in range(1, A_WIN + 1)] == [1, 2, 3, 4, 5, 6, 7, 0, 1]
    rng = random.Random(1)
    x0 = MU[5]

    rand = lambda: [rng.randrange(P) for _ in range(N)]
    if count(syndrome(rand()), syndrome(rand()), x0, rng) != (7, 0):
        raise AssertionError("random line")
    once = []
    for c in range(M):
        result = count(syndrome(matched(x0, c, rng)), syndrome(matched(x0, c, rng)), x0, rng)
        if result[0] != heard(c):
            raise AssertionError((c, result))
        once.append(result[1])
    if once != [4810, 4830, 4826, 4826, 4842, 4791, 4797, 0]:
        raise AssertionError(once)
    mixed = lambda: [(u + v) % P for u, v in zip(matched(x0, 2, rng), matched(x0, 3, rng))]
    if count(syndrome(mixed()), syndrome(mixed()), x0, rng) != (2, 0):
        raise AssertionError("two classes")
    if count(syndrome(matched(x0, 2, rng)), syndrome(matched(x0, 3, rng)), x0, rng) != (2, 1):
        raise AssertionError("one class per word")

    s0 = syndrome(matched(x0, 2, rng))
    s1 = syndrome(matched(x0, 2, rng))
    scan = [count(s0, s1, x, rng) for x in MU]
    hits = [(i, r) for i, r in enumerate(scan) if r[1]]
    if hits != [(5, (1, 4835))]:
        raise AssertionError(hits)
    if sorted({r[0] for i, r in enumerate(scan) if i != 5}) != [2]:
        raise AssertionError("other holes")

    base = matched_image(x0, 2)
    r0 = rank(base)
    if r0 != 8:
        raise AssertionError(r0)
    for i in range(N):
        if i == 5:
            continue
        for c in range(M):
            other = matched_image(MU[i], c)
            if r0 + rank(other) - rank(np.vstack([base, other])) != 0:
                raise AssertionError((i, c))

    folded = []
    for harmonic in (0, 1):
        for _ in range(3):
            line = (second_fold(x0, harmonic, True, rng), second_fold(x0, harmonic, True, rng))
            s0, s1 = syndrome(line[0]), syndrome(line[1])
            if not antipodal_all_bad(s0, s1, x0):
                raise AssertionError(("antipodal", harmonic))
            folded.append(count(s0, s1, x0, rng))
    if folded != SECOND_FOLD:
        raise AssertionError(folded)
    for _ in range(3):
        line = (second_fold(x0, 0, False, rng), second_fold(x0, 0, False, rng))
        if count(syndrome(line[0]), syndrome(line[1]), x0, rng) != (2, 0):
            raise AssertionError("random coarse word")

    carrier_check()
    print("heard rows ok", once, hits)


if __name__ == "__main__":
    main()
