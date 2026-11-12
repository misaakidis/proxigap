#!/usr/bin/env python3
"""Exact audit for section 24 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

Fourier minors M(T,B) = det(zeta^(t b)), zeta a primitive N-th root of unity,
N = 8, 16, in exact arithmetic in Z[zeta].  Rows and columns are normalised
to contain 0 (a translation multiplies the minor by a root of unity).

  1. Two-by-two law: M({t,t'},{b,b'}) = 0 iff v_2(t-t') + v_2(b-b') >= log2 N.
  2. Two-sided pair-freeness.  N=8, sizes 2..4: 5, 45, 149 zero minors, none
     with rows and columns both pair-free.  N=16, size 2: 17 zeros, 4 with
     both sides pair-free (all explained by 1); size 3: 945 zeros, none with
     both sides pair-free.  (Scratch run, size 4 at N=16: 207,025 minors,
     18,977 zeros, none with both sides pair-free.)
  3. Minors nonzero at every split prime.  A nonzero minor whose norm is a
     power of 2 is a unit times a power of 1-zeta, hence nonzero in every
     field of odd characteristic containing zeta.  Counts (nonzero, of which
     norm a power of 2): N=8: (44,44), (396,360), (1076,1076);
     N=16: (208,208), (10080,6768).
  4. Fold identity for pair-closed columns B = B' + {0, N/2}: the minor is
     zero unless T has as many even as odd elements, and then equals, up to a
     root of unity and sign, 2^(n/2) times the product of two minors of
     order N/2.  Checked on every pair-closed B of size 4 at N=16 against
     every T containing 0.

Stdlib only; about two seconds; run from experiments/.  Finite evidence.
"""
from itertools import combinations, permutations

from binary_carry_classical_audit import ring_mul


def signed_perms(n):
    out = []
    for p in permutations(range(n)):
        s = 1
        for i in range(n):
            for j in range(i + 1, n):
                if p[i] > p[j]:
                    s = -s
        out.append((p, s))
    return out


PERMS = {n: signed_perms(n) for n in range(1, 5)}


def minor(T, B, N):
    d = N // 2
    vec = [0] * d
    for p, s in PERMS[len(T)]:
        e = sum(t * B[p[i]] for i, t in enumerate(T)) % N
        if e >= d:
            vec[e - d] -= s
        else:
            vec[e] += s
    return vec


def galois(a, u):
    d = len(a)
    out = [0] * d
    for r, x in enumerate(a):
        q, s = divmod(r * u, d)
        out[s] += -x if q % 2 else x
    return out


def norm(a):
    d = len(a)
    prod = [1] + [0] * (d - 1)
    for u in range(1, 2 * d, 2):
        prod = ring_mul(prod, galois(a, u))
    assert not any(prod[1:])
    return abs(prod[0])


def pair_free(S, N):
    return len({s % (N // 2) for s in S}) == len(S)


def v2(x, N):
    x %= N
    return (x & -x).bit_length() - 1 if x else N.bit_length() - 1


def embed(a, N):
    """Element of Z[zeta_(N/2)] as an element of Z[zeta_N]."""
    out = [0] * (N // 2)
    for r, x in enumerate(a):
        out[2 * r] = x
    return out


def main():
    expect = {(8, 2): (5, 0, 44, 44), (8, 3): (45, 0, 396, 360),
              (8, 4): (149, 0, 1076, 1076), (16, 2): (17, 4, 208, 208),
              (16, 3): (945, 0, 10080, 6768)}
    for (N, n), want in expect.items():
        subs = [T for T in combinations(range(N), n) if T[0] == 0]
        zero = zero_pf = nonzero = mono = 0
        for T in subs:
            for B in subs:
                m = minor(T, B, N)
                if any(m):
                    nonzero += 1
                    x = norm(m)
                    mono += x & (x - 1) == 0
                else:
                    zero += 1
                    zero_pf += pair_free(T, N) and pair_free(B, N)
                if n == 2:
                    law = v2(T[1] - T[0], N) + v2(B[1] - B[0], N) >= v2(0, N)
                    assert law == (not any(m))
        assert (zero, zero_pf, nonzero, mono) == want, (N, n, zero, zero_pf,
                                                         nonzero, mono)
        print(f"N={N} size {n}: {zero} zero minors, {zero_pf} with both sides "
              f"pair-free; {mono} of {nonzero} nonzero minors have 2-power norm")

    N, d, checks = 16, 8, 0
    for Bp in combinations(range(d), 2):
        B = (Bp[0], Bp[1], Bp[0] + d, Bp[1] + d)
        for T in combinations(range(N), 4):
            if T[0] != 0:
                continue
            m = minor(T, B, N)
            Te = [t // 2 for t in T if t % 2 == 0]
            To = [t // 2 for t in T if t % 2]
            if len(Te) != 2:
                assert not any(m)
            else:
                prod = ring_mul(embed(minor(Te, Bp, d), N),
                                embed(minor(To, Bp, d), N))
                assert norm(m) == 4 ** d * norm(prod)
                assert any(m) == any(prod)
            checks += 1
    print(f"fold identity for pair-closed columns: {checks} minors")
    print("Chebotarev audit: all assertions passed")


if __name__ == '__main__':
    main()
