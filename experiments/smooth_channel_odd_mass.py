#!/usr/bin/env python3
"""Exact checks for section 16 of
notes/SMOOTH_CHANNEL_CHAIN_RULE_20261113.md.

Asserts the convolution multiplicities named in the section, the mod-2
arithmetic of the (3,3) parity count, and the mod-2 behaviour of the
two open (4,4) components: V at degree 3 is nonzero mod 2 for every
pair of pair-free 4-sets at M=8 (256 pairs) and M=16 (1,254,400 pairs);
V at degree 4 is zero mod 2 for 256 of 256 pairs at M=8 and for
402,432 of 1,254,400 pairs at M=16.

Runtime: under a minute.
"""
import itertools
import math
from collections import Counter


def multiplicity(na, nc, k):
    u = v = 0
    for t in range(k + 1):
        ja, jc = k - 2 * t, 2 * t
        if 0 <= ja <= na and 0 <= jc <= nc:
            u += math.comb(na, ja) * math.comb(nc, jc)
        ja, jc = k - 2 * t - 1, 2 * t + 1
        if 0 <= ja <= na and 0 <= jc <= nc:
            v += math.comb(na, ja) * math.comb(nc, jc)
    return u, v


def expect_odd_side(na, nc):
    """Every degree has an odd multiplicity."""
    n = na + nc
    for k in range(1, n + 1):
        u, v = multiplicity(na, nc, k)
        assert u % 2 == 1 or v % 2 == 1, (na, nc, k, u, v)


def critical_count(b1, c1):
    """Multiplicity of the parity class the monomial does not meet."""
    b0, c0 = 3 - b1, 3 - c1
    even = b0 * c0 + b1 * c1
    odd = b0 * c1 + b1 * c0
    target_odd = (1 + b1 + c1) % 2 == 1
    return even if target_odd else odd


def pair_free_4(M):
    half = M // 2
    sets = []
    for slots in itertools.combinations(range(half), 4):
        for flips in itertools.product((0, 1), repeat=4):
            sets.append(tuple(slots[i] + flips[i] * half for i in range(4)))
    return sets


def sum_mask(elems, k, M):
    mask = 0
    if k == 0:
        return 1
    for comb in itertools.combinations(elems, k):
        mask ^= 1 << (sum(comb) % M)
    return mask


def rot(mask, shift, M):
    shift %= M
    if shift == 0:
        return mask
    full = (1 << M) - 1
    return ((mask << shift) | (mask >> (M - shift))) & full


def conv_mod2(a, b, M):
    out = 0
    for i in range(M):
        if (a >> i) & 1:
            out ^= rot(b, i, M)
    return out


def nonzero_mod2(mask, M):
    half = M // 2
    for h in range(half):
        if ((mask >> h) ^ (mask >> (h + half))) & 1:
            return True
    return False


def components_mod2(M, sets):
    """Return (v3_zero, v4_zero, pairs)."""
    e1, e2, e3 = [], [], []
    for S in sets:
        e1.append(sum_mask(S, 1, M))
        e2.append(sum_mask(S, 2, M))
        e3.append(sum_mask(S, 3, M))
    z3 = z4 = 0
    n = len(sets)
    for i in range(n):
        for j in range(n):
            v3 = conv_mod2(e2[i], e1[j], M) ^ rot(e3[j], 1, M)
            v4 = conv_mod2(e3[i], e1[j], M) ^ rot(conv_mod2(e1[i], e3[j], M), 1, M)
            if not nonzero_mod2(v3, M):
                z3 += 1
            if not nonzero_mod2(v4, M):
                z4 += 1
    return z3, z4, n * n


def main():
    assert multiplicity(3, 3, 3) == (10, 10)
    for k, pair in enumerate(
        [(3, 3), (6, 9), (10, 10), (9, 6), (3, 3), (0, 1)], start=1
    ):
        assert multiplicity(3, 3, k) == pair
    for k, pair in enumerate(
        [(4, 3), (9, 12), (16, 19), (19, 16), (12, 9), (3, 4), (0, 1)], start=1
    ):
        assert multiplicity(4, 3, k) == pair
    for k, pair in enumerate(
        [(5, 3), (13, 15), (25, 31), (35, 35), (31, 25), (15, 13), (3, 5), (0, 1)],
        start=1,
    ):
        assert multiplicity(5, 3, k) == pair
    expect_odd_side(4, 3)
    expect_odd_side(5, 3)
    for k in range(1, 8):
        u, v = multiplicity(4, 4, k)
        assert u % 2 == 0 and v % 2 == 0
    assert multiplicity(4, 4, 8) == (1, 0)

    for b1 in range(4):
        for c1 in range(4):
            assert critical_count(b1, c1) % 2 == 1

    # Every pair of pair-free 3-sets at M=8 and M=16 has odd critical mass.
    for M, expect_sets in ((8, 32), (16, 448)):
        half = M // 2
        sets = []
        for comb in itertools.combinations(range(half), 3):
            for flips in itertools.product((0, 1), repeat=3):
                ex = tuple(comb[i] + flips[i] * half for i in range(3))
                if len(set(ex)) == 3:
                    sets.append(ex)
        assert len(sets) == expect_sets
        for B in sets:
            for C in sets:
                assert critical_count(
                    sum(x % 2 for x in B), sum(x % 2 for x in C)
                ) % 2 == 1

    z3, z4, pairs = components_mod2(8, pair_free_4(8))
    assert (z3, z4, pairs) == (0, 256, 256)
    z3, z4, pairs = components_mod2(16, pair_free_4(16))
    assert (z3, z4, pairs) == (0, 402432, 1254400)
    print("smooth_channel_odd_mass: PASS")


if __name__ == "__main__":
    main()
