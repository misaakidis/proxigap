#!/usr/bin/env python3
"""Checks for section 18 of notes/SMOOTH_CHANNEL_CHAIN_RULE_20261113.md.

Ramification: for every pair-free coefficient at N=8, embedding eta=zeta^2
into mu_16 doubles the lambda-valuation. 216 coefficients.

Unique fold channel: every pair-free set at N=32 of size at most 5 has, in
every positive degree, a unique lightest channel in at least one block, and
the coefficient is nonzero. 829792 coefficients.

Runtime: under a minute.
"""
import itertools
from collections import Counter


def v2(n):
    if n == 0:
        return 99
    v = 0
    n = abs(n)
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def elem(N, T, k):
    half = N // 2
    acc = Counter()
    if k == 0:
        return [1] + [0] * (half - 1)
    for S in itertools.combinations(T, k):
        acc[sum(S) % N] += 1
    b = [0] * half
    for e, c in acc.items():
        if e < half:
            b[e] += c
        else:
            b[e - half] -= c
    return b


def embed(b):
    big = [0] * (2 * len(b))
    for i, c in enumerate(b):
        big[2 * i] += c
    return big


def norm_v(b):
    n = len(b)
    if all(x == 0 for x in b):
        return None
    cols = []
    for j in range(n):
        col = [0] * n
        for i, ci in enumerate(b):
            if not ci:
                continue
            p = i + j
            if p < n:
                col[p] += ci
            else:
                col[p - n] -= ci
        cols.append(col)
    M = [[cols[j][i] for j in range(n)] for i in range(n)]
    sign = 1
    for col in range(n - 1):
        if M[col][col] == 0:
            for r in range(col + 1, n):
                if M[r][col] != 0:
                    M[col], M[r] = M[r], M[col]
                    sign = -sign
                    break
            else:
                return None
        piv = M[col][col]
        for i in range(col + 1, n):
            for j in range(col + 1, n):
                num = M[i][j] * piv - M[i][col] * M[col][j]
                den = M[col - 1][col - 1] if col else 1
                M[i][j] = num // den
    d = sign * M[-1][-1]
    return None if d == 0 else v2(d)


def child_weights(T):
    polys = {0: [1]}
    for t in T:
        c = 1
        pt = [1]
        for i in range(1, t + 1):
            c = c * (t - i + 1) // i
            pt.append(c)
        new = {}
        for k, poly in polys.items():
            keep = new.get(k, [])
            if len(keep) < len(poly):
                keep.extend([0] * (len(poly) - len(keep)))
            for i, ci in enumerate(poly):
                keep[i] += ci
            new[k] = keep
            acc = new.get(k + 1, [])
            need = len(poly) + len(pt) - 1
            if len(acc) < need:
                acc.extend([0] * (need - len(acc)))
            for i, ci in enumerate(poly):
                if not ci:
                    continue
                for j, cj in enumerate(pt):
                    acc[i + j] += ci * cj
            new[k + 1] = acc
        polys = new
    out = {0: 0}
    for k, poly in polys.items():
        if k == 0:
            continue
        out[k] = min(i + 8 * v2(ci) for i, ci in enumerate(poly) if ci)
    return out


def coeff_zero(T, k):
    acc = [0] * 32
    for S in itertools.combinations(T, k):
        acc[sum(S) % 32] += 1
    return all(acc[r] == acc[r + 16] for r in range(16))


def block_vals(k, na, nc, wa, wc, odd):
    vals = []
    for t in range(k + 1):
        if odd:
            ja, jc = k - 2 * t - 1, 2 * t + 1
        else:
            ja, jc = k - 2 * t, 2 * t
        if 0 <= ja <= na and 0 <= jc <= nc:
            vals.append(2 * (wa[ja] + wc[jc]))
    return vals


def unique(vals):
    return bool(vals) and vals.count(min(vals)) == 1


def main():
    bad = 0
    checked = 0
    for choices in itertools.product((0, 1, 2), repeat=4):
        T = [v + (4 if s == 2 else 0) for v, s in enumerate(choices) if s]
        if not T:
            continue
        for k in range(1, len(T) + 1):
            small = elem(8, T, k)
            vs = norm_v(small)
            vb = norm_v(embed(small))
            checked += 1
            if vb != 2 * vs:
                bad += 1
    assert checked == 216 and bad == 0

    cache = {}

    def weights(T):
        key = tuple(sorted(T))
        if key not in cache:
            cache[key] = child_weights(key)
        return cache[key]

    covered = zeros = 0
    for n in range(1, 6):
        for slots in itertools.combinations(range(16), n):
            for mask in range(1 << n):
                T = [slots[i] + (16 if (mask >> i) & 1 else 0) for i in range(n)]
                A = [t // 2 for t in T if t % 2 == 0]
                C = [(t - 1) // 2 for t in T if t % 2 == 1]
                wa, wc = weights(A), weights(C)
                for k in range(1, n + 1):
                    u = block_vals(k, len(A), len(C), wa, wc, False)
                    v = block_vals(k, len(A), len(C), wa, wc, True)
                    assert unique(u) or unique(v)
                    assert not coeff_zero(T, k)
                    covered += 1
    assert covered == 829792
    print("smooth_channel_fold_channel: PASS")


if __name__ == "__main__":
    main()
