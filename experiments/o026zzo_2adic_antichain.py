"""Valuation poset of elementary-symmetric minors in F_2[Y]/Y^N.

The minor of disjoint supports T_1, ..., T_m is det(e_j(T_i))_{j < m} in
Z[X]/(X^N - 1), the matrix of section 52. Y = X + 1. Exact integers.

Claims asserted:
  [P] checked on the image: every polynomial in Y^2 inside F_2[Y]/Y^N,
      N in {4, 8}, has even valuation, and multiplication by X preserves it;
  [X] N = 4, supports {0} and {2}: minor X^2 - 1, Y-expansion Y^2;
      supports {0} and {1, 2, 3}: minor -1 + X + X^2 + X^3, Y-expansion Y^3.
      Y^2 * Y = Y^3 in F_2[Y]/Y^4. Valuation 3 is odd.
      The cyclotomic image is -2. N = 2 has a single minor, of valuation 1;
  [T] nine unordered pairs of disjoint nonempty supports at N = 4 have
      valuation at least 2, and they reduce to the three nonzero elements
      of (Y^2);
  [T] N = 8, three disjoint pairs, 420 configurations: valuations
      3, 4, 5, 6, 8 occur 144, 96, 64, 24, 92 times.
      {0, 1}, {2, 3}, {4, 6} reduces to Y^4 + Y^7;
      {0, 1}, {2, 3}, {4, 7} reduces to Y^5;
      (Y^4 + Y^7) * Y = Y^5. Fifteen images have valuation at least 4,
      and Y^7 does not occur. The second minor reduces to
      4 - 4X - 2X^2 - 2X^3 in Z[zeta_8].
Runtime: under a second.
"""
import importlib.util
import itertools
from pathlib import Path

import numpy as np


def group_det(sets, N):
    m = len(sets)
    rows = []
    for T in sets:
        e = [[0] * N for _ in range(m)]
        e[0][0] = 1
        for a in T:
            new = [[0] * N for _ in range(m)]
            new[0] = e[0][:]
            for j in range(1, m):
                for i, v in enumerate(e[j]):
                    new[j][i] += v
                for i, v in enumerate(e[j - 1]):
                    new[j][(i + a) % N] += v
            e = new
        rows.append(e)
    total = [0] * N
    for sigma in itertools.permutations(range(m)):
        inv = sum(sigma[i] > sigma[j] for i in range(m) for j in range(i + 1, m))
        sgn = 1 if inv % 2 == 0 else -1
        term = [sgn] + [0] * (N - 1)
        for r, c in enumerate(sigma):
            acc = [0] * N
            row = rows[r][c]
            for i, ai in enumerate(term):
                if not ai:
                    continue
                for j, bj in enumerate(row):
                    if bj:
                        acc[(i + j) % N] += ai * bj
            term = acc
        total = [a + b for a, b in zip(total, term)]
    return total


def y_expansion(coeffs):
    """Lucas transform of the coefficient parities. Coefficient of Y^j."""
    N = len(coeffs)
    mask = 0
    for i, c in enumerate(coeffs):
        if c % 2:
            mask |= 1 << i
    out = []
    for j in range(N):
        s = 0
        a = j
        while a < N:
            s ^= (mask >> a) & 1
            nxt = (a + 1) | j
            if nxt <= a:
                break
            a = nxt
        out.append(s)
    return out


def valuation(coeffs):
    y = y_expansion(coeffs)
    return len(y) if 1 not in y else y.index(1)


def mul_y(a, b):
    n = len(a)
    c = [0] * n
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if bj and i + j < n:
                c[i + j] ^= 1
    return c


def reduce_cyc(coeffs):
    """Image in Z[X]/(X^{N/2} + 1)."""
    deg = len(coeffs) // 2
    out = [0] * deg
    for i, c in enumerate(coeffs):
        if i < deg:
            out[i] += c
        else:
            out[i - deg] -= c
    return out


def pairs(N):
    seen = []
    used = set()
    pts = range(N)
    for r1 in range(1, N):
        for A in itertools.combinations(pts, r1):
            rem = [x for x in pts if x not in A]
            for r2 in range(1, len(rem) + 1):
                for B in itertools.combinations(rem, r2):
                    cfg = tuple(sorted((A, B)))
                    if cfg in used:
                        continue
                    used.add(cfg)
                    seen.append(cfg)
    return seen


def triples(N):
    out = []
    pts = list(range(N))
    for A in itertools.combinations(pts, 2):
        rem1 = [x for x in pts if x not in A]
        for B in itertools.combinations(rem1, 2):
            if B < A:
                continue
            rem2 = [x for x in rem1 if x not in B]
            for C in itertools.combinations(rem2, 2):
                if C < B:
                    continue
                out.append((A, B, C))
    return out


def check_even_image(N):
    """Every F_2-polynomial in Y^2 has even valuation; X multiplies by a unit."""
    half = N // 2
    y = [0] * N
    y[1] = 1
    x = [1, 1] + [0] * (N - 2)  # 1 + Y
    count = 0
    for bits in range(1 << half):
        f = [0] * N
        for t in range(half):
            if (bits >> t) & 1:
                f[2 * t] ^= 1
        v = valuation_of_y(f)
        assert v % 2 == 0, (N, f, v)
        xf = mul_y(x, f)
        assert valuation_of_y(xf) == v, (N, f, xf)
        count += 1
    assert count == 1 << half
    # (1+Y)^2 = 1 + Y^2
    assert mul_y(x, x) == [1, 0, 1] + [0] * (N - 3)


def valuation_of_y(y):
    return len(y) if 1 not in y else y.index(1)


def check_n2():
    cfgs = pairs(2)
    assert cfgs == [((0,), (1,))]
    g = group_det(cfgs[0], 2)
    assert g == [-1, 1], g
    assert y_expansion(g) == [0, 1]
    assert valuation(g) == 1


def check_n4():
    a = group_det([(0,), (2,)], 4)
    b = group_det([(0,), (1, 2, 3)], 4)
    c = group_det([(0, 1), (2, 3)], 4)
    assert a == [-1, 0, 1, 0], a
    assert b == [-1, 1, 1, 1], b
    assert c == [-1, -1, 1, 1], c
    assert y_expansion(a) == [0, 0, 1, 0]
    assert y_expansion(b) == [0, 0, 0, 1]
    assert y_expansion(c) == [0, 0, 0, 1]
    assert valuation(a) == 2 and valuation(b) == 3 and valuation(c) == 3
    assert mul_y(y_expansion(a), [0, 1, 0, 0]) == y_expansion(b)
    assert reduce_cyc(b) == [-2, 0]
    images = {}
    n_high = 0
    for cfg in pairs(4):
        g = group_det(cfg, 4)
        v = valuation(g)
        if v >= 2:
            n_high += 1
            images[tuple(y_expansion(g))] = cfg
    assert n_high == 9, n_high
    assert set(images) == {(0, 0, 1, 0), (0, 0, 1, 1), (0, 0, 0, 1)}
    total = [0, 0, 0, 0]
    for y in images:
        total = [p ^ q for p, q in zip(total, y)]
    assert total == [0, 0, 0, 0]
    assert (0, 0, 0, 0) not in images


def check_n8():
    assert group_det([(0, 1), (2, 6), (3, 4)], 8) == [0, 2, 0, -2, 0, 2, 0, -2]
    lo = group_det([(0, 1), (2, 3), (4, 6)], 8)
    hi = group_det([(0, 1), (2, 3), (4, 7)], 8)
    assert lo == [0, -1, -1, -3, 0, 3, 1, 1], lo
    assert hi == [1, -1, 0, -2, -3, 3, 2, 0], hi
    assert y_expansion(lo) == [0, 0, 0, 0, 1, 0, 0, 1]
    assert y_expansion(hi) == [0, 0, 0, 0, 0, 1, 0, 0]
    assert valuation(lo) == 4 and valuation(hi) == 5
    assert mul_y(y_expansion(lo), [0, 1, 0, 0, 0, 0, 0, 0]) == y_expansion(hi)
    assert reduce_cyc(hi) == [4, -4, -2, -2]
    hist = {}
    images = set()
    cfgs = triples(8)
    assert len(cfgs) == 420
    for cfg in cfgs:
        g = group_det(cfg, 8)
        v = valuation(g)
        hist[v] = hist.get(v, 0) + 1
        if v >= 4:
            images.add(tuple(y_expansion(g)))
    assert hist == {3: 144, 4: 96, 5: 64, 6: 24, 8: 92}, hist
    assert len(images) == 15
    space = []
    for bits in range(16):
        y = [0] * 8
        for t in range(4):
            if (bits >> t) & 1:
                y[4 + t] = 1
        space.append(tuple(y))
    missing = set(space) - images
    assert missing == {(0, 0, 0, 0, 0, 0, 0, 1)}, missing


def check_det_coeffs():
    p = Path(__file__).resolve().parent / "o026zzl_two_factor_sector.py"
    spec = importlib.util.spec_from_file_location("o026zzl_two_factor_sector", p)
    zzl = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(zzl)
    sets = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11)]
    T = np.array([sets], dtype=np.int64)
    d = [int(c) for c in zzl.det_coeffs(T, 16)[0].tolist()]
    g = group_det(sets, 16)
    assert [c % 2 for c in g] == [c % 2 for c in d]
    assert valuation(g) == 8


if __name__ == "__main__":
    check_even_image(4)
    check_even_image(8)
    check_n2()
    check_n4()
    check_n8()
    check_det_coeffs()
    print("PASS")
