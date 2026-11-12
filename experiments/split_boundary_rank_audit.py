#!/usr/bin/env python3
"""Exact split-field audit of the boundary rank identity, working note section 15.

Stdlib only; runs in seconds. This verifies an identity, not a uniform
incidence bound. Includes a pair-free coefficient vanishing modulo 97.
"""
from itertools import product
from random import Random


def rank(rows, p):
    rows = [row[:] for row in rows]
    if not rows:
        return 0
    k = 0
    for c in range(len(rows[0])):
        pivot = next((i for i in range(k, len(rows)) if rows[i][c] % p), None)
        if pivot is None:
            continue
        rows[k], rows[pivot] = rows[pivot], rows[k]
        inv = pow(rows[k][c] % p, -1, p)
        rows[k] = [x * inv % p for x in rows[k]]
        for i in range(k + 1, len(rows)):
            a = rows[i][c] % p
            rows[i] = [(x - a * y) % p for x, y in zip(rows[i], rows[k])]
        k += 1
    return k


def locator(roots, p):
    f = [1]
    for x in roots:
        g = [0] * (len(f) + 1)
        for i, c in enumerate(f):
            g[i] = (g[i] - x * c) % p
            g[i + 1] = (g[i + 1] + c) % p
        f = g
    return f


def check(roots, D, start, width, p):
    s = len(roots)
    f = locator(roots, p)
    window = range(start, start + width)
    boundary = [i for i in range(D + s + 1) if i not in window]
    M = [[f[r - c] if 0 <= r - c <= s else 0 for c in range(D + 1)]
         for r in window]
    B = [[pow(x, i, p) for i in boundary] for x in roots]
    observed = rank(M, p)
    assert observed == width - s + rank(B, p)
    if start >= s or D + s + 1 - start - width >= s:
        assert observed == width
    return observed


def main():
    rng = Random(20261112)
    checks = 0
    for N, p in ((8, 17), (8, 41), (16, 97), (32, 193)):
        zeta = next(x for x in range(2, p)
                    if pow(x, N, p) == 1 and pow(x, N // 2, p) != 1)
        for _ in range(300):
            s = rng.randrange(1, N // 2 + 1)
            base = rng.sample(range(N // 2), s)
            exponents = [x + N // 2 * rng.randrange(2) for x in base]
            roots = [pow(zeta, x, p) for x in exponents]
            D = rng.randrange(0, 12)
            width = rng.randrange(1, D + s + 2)
            start = rng.randrange(D + s + 2 - width)
            check(roots, D, start, width, p)
            checks += 1
    exponents = [8, 9, 10, 12, 5, 6, 15]
    roots = [pow(8, x, 97) for x in exponents]
    assert len({x % 8 for x in exponents}) == len(exponents)
    f = locator(roots, 97)
    assert f[1] == 0  # degree 7: this coefficient is e_6.
    assert check(roots, 0, 1, 1, 97) == 0
    B = [[pow(x, i, 97) for i in (0, 2, 3, 4, 5, 6, 7)] for x in roots]
    assert rank(B, 97) == 6
    print(f'{checks} exact window/boundary rank identities passed.')
    print('Pair-free N=16, p=97 witness: boundary rank 6 instead of 7.')


if __name__ == '__main__':
    main()
