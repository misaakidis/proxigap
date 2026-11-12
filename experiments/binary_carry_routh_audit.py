#!/usr/bin/env python3
"""Exact audit for section 22 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

All arithmetic is exact in Z[zeta], zeta a primitive 16th root of unity.

  1. Routh regularity.  For every pair-free T at N=16 with 2 <= |T| <= 5,
     every Hurwitz leading minor Delta_k (1 <= k < |T|) built from the
     records is nonzero: Euclid's algorithm on the even and odd parts of
     E_T never meets a zero pivot.  (A scratch run extends this to |T| = 6,
     20,496 minors in all.)
  2. Column gaps.  Fourier minors det(zeta^(t b)), rows T pair-free, columns
     B starting at 0 with all gaps in {1,2}: none vanishes for |T| <= 5
     (39,648 minors).  At |T| = 6 the column set (0,1,3,5,7,8), which
     contains the antipodal column pair {0,8}, gives exactly 64 zeros.

Stdlib only; about five seconds; run from experiments/.  Finite evidence.
"""
from itertools import combinations, permutations, product

from binary_carry_proof_audit import records
from binary_carry_classical_audit import ring_mul

N, D = 16, 8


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


PERMS = {n: signed_perms(n) for n in range(1, 7)}


def pairfree(n):
    for V in combinations(range(D), n):
        for s in product((0, 1), repeat=n):
            yield [v + D * b for v, b in zip(V, s)]


def hurwitz_minor(rec, n, k):
    total = [0] * D
    for perm, sign in PERMS[k]:
        term = [sign] + [0] * (D - 1)
        for r in range(k):
            m = 2 * (perm[r] + 1) - (r + 1)
            if not 0 <= m <= n:
                term = None
                break
            term = ring_mul(term, rec[m])
        if term:
            total = [a + b for a, b in zip(total, term)]
    return total


def fourier_minor(T, B):
    vec = [0] * D
    for perm, sign in PERMS[len(T)]:
        e = sum(t * B[perm[i]] for i, t in enumerate(T)) % N
        if e >= D:
            vec[e - D] -= sign
        else:
            vec[e] += sign
    return vec


def main():
    minors = 0
    for n in range(2, 6):
        for T in pairfree(n):
            rec = records(T, N)
            for k in range(1, n):
                assert any(hurwitz_minor(rec, n, k)), (T, k)
                minors += 1
    assert minors == 11536, minors
    print(f"Routh regularity: {minors} Hurwitz minors, none zero")

    tests = 0
    for n in range(2, 6):
        for gaps in product((1, 2), repeat=n - 1):
            B = [0]
            for g in gaps:
                B.append(B[-1] + g)
            for T in pairfree(n):
                assert any(fourier_minor(T, B)), (T, B)
                tests += 1
    assert tests == 39648, tests
    zeros = sum(1 for T in pairfree(6)
                if not any(fourier_minor(T, (0, 1, 3, 5, 7, 8))))
    assert zeros == 64, zeros
    print(f"column gaps <= 2: {tests} minors nonzero for |T| <= 5; "
          f"{zeros} zeros at columns (0,1,3,5,7,8), |T| = 6")
    print("Routh audit: all assertions passed")


if __name__ == '__main__':
    main()
