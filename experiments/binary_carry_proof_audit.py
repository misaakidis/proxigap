#!/usr/bin/env python3
"""Exact exploratory audit for notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

Checks complete-section valuations, deletion energies, counterexamples to
partial-section rigidity, and the completion/hole certificate. Stdlib only;
normally finishes in seconds. These checks do not prove general nonvanishing.
"""
from itertools import combinations, product


def shift(a, t):
    d = len(a)
    out = [0] * d
    for r, value in enumerate(a):
        q, s = divmod(r + t, d)
        out[s] += (-1 if q % 2 else 1) * value
    return out


def records(T, N):
    d = N // 2
    out = [[1] + [0] * (d - 1)] + [[0] * d for _ in T]
    for k, t in enumerate(T):
        for j in range(k + 1, 0, -1):
            out[j] = [a + b for a, b in zip(out[j], shift(out[j - 1], t))]
    return out


def homogeneous(H, j, N):
    d = N // 2
    out = [[1] + [0] * (d - 1)] + [[0] * d for _ in range(j)]
    for t in H:
        for k in range(1, j + 1):
            out[k] = [a + b for a, b in zip(out[k], shift(out[k - 1], t))]
    return out[j]


def valuation(a):
    if not any(a):
        return float('inf')
    depth = 0
    while sum(a) % 2 == 0:
        b = [(a[0] - sum(a[1:])) // 2]
        for x in a[1:]:
            b.append(b[-1] + x)
        a = b
        depth += 1
    return depth


def energy(a):
    return sum(x * x for x in a)


def hole_term_depths(H, j, N):
    """Exact depths of each summand in the completion identity."""
    d = N // 2
    hv = [valuation(homogeneous(H, k, N)) for k in range(j + 1)]
    return [hv[j]] + [d - (r & -r) + hv[j - r] for r in range(1, j + 1)]


def semicircle_certificate(T, N):
    if len(T) <= 1:
        return True
    for a in range(1, N, 2):
        U = sorted(a * t % N for t in T)
        if max((U[(i + 1) % len(U)] - U[i]) % N
               for i in range(len(U))) > N // 2:
            return True
    return False


def main():
    complete = 0
    holes_checked = 0
    certificates = 0
    deletion = 0
    for N in (4, 8, 16):
        d = N // 2
        for signs in product((0, 1), repeat=d):
            S = [r + d * s for r, s in enumerate(signs)]
            E = records(S, N)
            for j in range(1, d):
                assert valuation(E[j]) == d - (j & -j)
                complete += 1
            # Every completion and every one- or two-point hole at these horizons.
            for q in (1, 2):
                for indices in combinations(range(d), q):
                    H = [S[i] for i in indices]
                    T = [x for i, x in enumerate(S) if i not in indices]
                    F = records(T, N)
                    if q == 2:
                        U = records([x for x in S if x != H[0]], N)
                        V = records([x for x in S if x != H[1]], N)
                    for j in range(1, len(T) + 1):
                        h = homogeneous(H, j, N)
                        if q == 2:
                            delta = (H[0] - H[1]) % N
                            lowbit = delta & -delta
                            order = N // lowbit
                            expected = (float('inf') if (j + 1) % order == 0
                                        else lowbit * (((j + 1) & -(j + 1)) - 1))
                            assert valuation(h) == expected
                            lhs = [a - b for a, b in
                                   zip(shift(F[j], H[0]), shift(F[j], H[1]))]
                            rhs = [a - b for a, b in
                                   zip(shift(U[j], H[0]), shift(V[j], H[1]))]
                            assert lhs == rhs
                            assert valuation(U[j]) == valuation(V[j]) == 0
                        threshold = d - (1 << (j.bit_length() - 1))
                        diff = [a - (-1) ** j * b for a, b in zip(F[j], h)]
                        assert valuation(diff) >= threshold
                        if valuation(h) < threshold:
                            assert valuation(F[j]) == valuation(h)
                            certificates += 1
                        holes_checked += 1
        for choices in product((-1, 0, 1), repeat=d):
            T = [i + (d if c < 0 else 0) for i, c in enumerate(choices) if c]
            E = records(T, N)
            Ds = [records(T[:i] + T[i + 1:], N) for i in range(len(T))]
            for j in range(1, len(T)):
                lhs = sum(energy(A[j]) - energy(A[j - 1]) for A in Ds)
                assert lhs == (len(T) - 2 * j) * energy(E[j])
                deletion += 1
    base = [0, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14]
    section = [16, 18, 19, 20, 21, 6, 8, 25, 26, 11, 28, 30]
    assert valuation(records(base, 32)[2]) == 16
    assert valuation(records(section, 32)[2]) == 18
    assert energy(records([8, 9, 10, 11, 12, 13, 15], 16)[2]) == 29
    assert energy(records(list(range(7)), 16)[2]) == 37
    assert energy(records([5, 8, 9, 10, 12, 15], 16)[3]) == 4
    # All canonical hole sets at N=16; test every remaining sign choice.
    stronger = 0
    additional = 0
    base_certificates = 0
    N = 16
    d = N // 2
    for q in range(1, d - 1):
        for H in combinations(range(d), q):
            base = [r for r in range(d) if r not in H]
            certs = []
            for j in range(1, len(base) // 2 + 1):
                depths = hole_term_depths(H, j, N)
                low = min(depths)
                if depths.count(low) == 1:
                    certs.append((j, low))
                    base_certificates += 1
                    additional += depths[0] >= d - (1 << (j.bit_length() - 1))
            for signs in product((0, 1), repeat=len(base)):
                E = records([r + d * s for r, s in zip(base, signs)], N)
                for j, low in certs:
                    assert valuation(E[j]) == low
                    stronger += 1
    assert hole_term_depths([15, 10, 3, 4], 2, 16) == [7, 9, 6]
    assert additional > 0
    geometry = {}
    for N in (4, 8, 16):
        d = N // 2
        totals = [0, 0]
        for choices in product((-1, 0, 1), repeat=d):
            T = [r + (d if c < 0 else 0) for r, c in enumerate(choices) if c]
            if not T:
                continue
            totals[0] += 1
            if semicircle_certificate(T, N):
                assert all(any(a) for a in records(T, N))
                totals[1] += 1
        geometry[N] = totals
    assert geometry == {4: [8, 8], 8: [80, 80], 16: [6560, 5216]}
    assert not semicircle_certificate([8, 9, 10, 6, 15], 16)
    print(dict(complete=complete, hole_identities=holes_checked,
               strict_certificates=certificates, deletion_identities=deletion))
    print(dict(unique_minimum_bases=base_certificates,
               additional_bases=additional, unique_minimum_sign_checks=stronger))
    print('Geometric coverage (all nonempty sets, certified):', geometry)
    print('Exact checks passed. General nonvanishing and the prize remain open.')


if __name__ == '__main__':
    main()
