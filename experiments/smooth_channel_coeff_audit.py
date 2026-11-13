#!/usr/bin/env python3
"""Exact check for section 12 of notes/SMOOTH_CHANNEL_CHAIN_RULE_20261113.md.

Every pair-free subset of the N-th roots of unity, N = 8 and N = 16,
has every coefficient of prod_t (1 + zeta^t z) nonzero in Z[zeta].
Arithmetic is in the basis 1, zeta, ..., zeta^{N/2 - 1}, using
zeta^{N/2} = -1. No floating point.

Runtime: under a second.
"""
import itertools


def shift(vec, t, N):
    M = N // 2
    out = [0] * M
    for i, a in enumerate(vec):
        if not a:
            continue
        k = i + t
        sign = 1
        if k >= N:
            k -= N
        if k >= M:
            k -= M
            sign = -sign
        out[k] += sign * a
    return out


def multiply_factor(coeffs, t, N):
    """Multiply sum coeffs[j] z^j by (1 + zeta^t z)."""
    out = [None] * (len(coeffs) + 1)
    out[0] = coeffs[0][:]
    for j, vec in enumerate(coeffs):
        if j > 0:
            out[j] = [a + b for a, b in zip(out[j], vec)]
        term = shift(vec, t, N)
        if out[j + 1] is None:
            out[j + 1] = term
        else:
            out[j + 1] = [a + b for a, b in zip(out[j + 1], term)]
    return out


def all_nonzero(N):
    M = N // 2
    sets = 0
    zero = 1
    for choices in itertools.product((0, 1, 2), repeat=M):
        T = [v + (M if s == 2 else 0) for v, s in enumerate(choices) if s]
        coeffs = [[1] + [0] * (M - 1)]
        for t in T:
            coeffs = multiply_factor(coeffs, t, N)
        sets += 1
        for vec in coeffs:
            if any(vec):
                continue
            zero = 0
            break
        if not zero:
            return sets, T
    return sets, None


def main():
    for N, expect in ((8, 81), (16, 6561)):
        sets, bad = all_nonzero(N)
        assert sets == expect, (N, sets, expect)
        assert bad is None, (N, bad)
        print(f"N={N}: {sets} pair-free sets, every coefficient nonzero")
    print("PASS")


if __name__ == "__main__":
    main()
