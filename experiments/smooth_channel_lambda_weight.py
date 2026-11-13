#!/usr/bin/env python3
"""Checks for section 17 of notes/SMOOTH_CHANNEL_CHAIN_RULE_20261113.md.

The expansion e_k = sum_i c_i (-lambda)^i, with c_i the sum of binomial
coefficients of the integer subset sums, agrees with the direct
coefficient at every pair-free set of mu_8.

At N=8 and N=16 every positive degree has a unique minimum of the weight
i + (N/2) v_2(c_i). The least odd index is strictly below N/2 except for
256 coefficients at N=16, all with n=6, k=3, where the index equals N/2
and v_2(C(6,3))=2.

Runtime: under a minute.
"""
import itertools


def v2(n):
    if n == 0:
        return 99
    v = 0
    n = abs(n)
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def direct_basis(N, T, k):
    half = N // 2
    acc = {}
    for S in itertools.combinations(T, k):
        s = sum(S) % N
        acc[s] = acc.get(s, 0) + 1
    b = [0] * half
    for e, c in acc.items():
        if e < half:
            b[e] += c
        else:
            b[e - half] -= c
    return b


def mul_by_neg_lambda(b):
    """Multiply by -lambda = zeta - 1."""
    n = len(b)
    shifted = [0] * n
    for i, c in enumerate(b):
        if not c:
            continue
        p = i + 1
        if p < n:
            shifted[p] += c
        else:
            shifted[p - n] -= c
    return [s - c for s, c in zip(shifted, b)]


def expansion_basis(N, T, k):
    """sum_i c_i (-lambda)^i in the power basis."""
    half = N // 2
    cs = {}
    for S in itertools.combinations(T, k):
        sig = sum(S)
        c = 1
        cs[0] = cs.get(0, 0) + 1
        for i in range(1, sig + 1):
            c = c * (sig - i + 1) // i
            cs[i] = cs.get(i, 0) + c
    acc = [0] * half
    power = [0] * half
    power[0] = 1  # (-lambda)^0
    max_i = max(cs)
    for i in range(max_i + 1):
        ci = cs.get(i, 0)
        if ci:
            for j in range(half):
                acc[j] += ci * power[j]
        power = mul_by_neg_lambda(power)
    return acc


def weights(N, T):
    """For each positive degree, (least odd index, number of minimizers,
    v2 of c_0)."""
    phi = N // 2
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
    out = {}
    for k in range(1, len(T) + 1):
        poly = polys[k]
        istar = next(i for i, ci in enumerate(poly) if ci % 2)
        best = None
        nwin = 0
        for i, ci in enumerate(poly):
            if not ci:
                continue
            val = i + phi * v2(ci)
            if best is None or val < best:
                best = val
                nwin = 1
            elif val == best:
                nwin += 1
        out[k] = (istar, nwin, v2(poly[0]))
    return out


def main():
    # Expansion identity at N=8.
    N = 8
    for choices in itertools.product((0, 1, 2), repeat=N // 2):
        T = [v + (N // 2 if s == 2 else 0) for v, s in enumerate(choices) if s]
        if not T:
            continue
        for k in range(1, len(T) + 1):
            assert expansion_basis(N, T, k) == direct_basis(N, T, k)

    # Unique minimum at N=8 and N=16.
    boundary = 0
    for N in (8, 16):
        phi = N // 2
        for choices in itertools.product((0, 1, 2), repeat=phi):
            T = [v + (phi if s == 2 else 0) for v, s in enumerate(choices) if s]
            if not T:
                continue
            for k, (istar, nwin, f0) in weights(N, T).items():
                assert nwin == 1
                assert istar <= phi
                if istar == phi:
                    boundary += 1
                    assert len(T) == 6 and k == 3 and f0 == 2
                else:
                    assert istar < phi
    assert boundary == 256
    print("smooth_channel_lambda_weight: PASS")


if __name__ == "__main__":
    main()
