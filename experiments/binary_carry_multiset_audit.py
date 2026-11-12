#!/usr/bin/env python3
"""Exact audit for section 23 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

Lattice (multiset) form of the nonvanishing conjecture.  For a nonzero
alpha = sum_v m_v zeta^v in Z[zeta] (zeta a primitive 2d-th root of unity,
integer multiplicities m_v of either sign) put

    E_alpha(z) = prod_v (1 + sgn(m_v) zeta^v z)^|m_v|.

Its roots form a multiset of 2d-th roots of unity with no antipodal pair,
and alpha -> E_alpha(z)/E_alpha(-z) is a group homomorphism.  Claim tested:
E_alpha has no zero coefficient.

  1. d=4, |m_v| <= 5: 14,641 lattice points (a theorem here, by the open
     half-plane criterion of section 10, which ignores multiplicity).
  2. d=8, |m_v| <= 2: 390,625 lattice points.
  3. Powers: E_T^m for every pair-free T at N=16 with |T| <= 4, m <= 6
     (10,176 polynomials), and for the section-10 obstruction
     T={6,8,9,10,15}, which lies in no open half-plane, m <= 12.

Exact integer arithmetic in Z[t]/(t^d+1).  Stdlib only; about fifteen seconds;
run from experiments/.  Finite evidence, not a proof.
"""
from itertools import combinations, product

from binary_carry_proof_audit import shift


def times_factor(poly, v, sign, d):
    out = poly + [[0] * d]
    for k in range(len(out) - 1, 0, -1):
        out[k] = [a + sign * b for a, b in zip(out[k], shift(out[k - 1], v))]
    return out


def lattice_zeros(d, M):
    zeros = points = 0

    def rec(v, poly):
        nonlocal zeros, points
        if v == d:
            points += 1
            zeros += sum(1 for row in poly[1:-1] if not any(row))
            return
        rec(v + 1, poly)
        for sign in (1, -1):
            p = poly
            for _ in range(M):
                p = times_factor(p, v, sign, d)
                rec(v + 1, p)

    rec(0, [[1] + [0] * (d - 1)])
    return points, zeros


def power_zeros(T, N, top):
    d = N // 2
    zeros = 0
    poly = [[1] + [0] * (d - 1)]
    for _ in range(top):
        for t in T:
            poly = times_factor(poly, t % d, -1 if t >= d else 1, d)
        zeros += sum(1 for row in poly[1:-1] if not any(row))
    return zeros


def main():
    r4 = lattice_zeros(4, 5)
    assert r4 == (14641, 0), r4
    r8 = lattice_zeros(8, 2)
    assert r8 == (390625, 0), r8
    print(f"lattice form: d=4 {r4[0]} points, d=8 {r8[0]} points, 0 zeros")

    polys = 0
    for n in range(1, 5):
        for V in combinations(range(8), n):
            for s in product((0, 1), repeat=n):
                T = [v + 8 * b for v, b in zip(V, s)]
                assert power_zeros(T, 16, 6) == 0, T
                polys += 6
    assert polys == 10176, polys
    assert power_zeros([6, 8, 9, 10, 15], 16, 12) == 0
    print(f"powers: {polys} polynomials E_T^m at N=16, and the "
          "five-point obstruction to m=12, 0 zeros")
    print("multiset audit: all assertions passed")


if __name__ == '__main__':
    main()
