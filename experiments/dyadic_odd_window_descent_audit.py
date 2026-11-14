#!/usr/bin/env python3
"""Audit for section 32 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.

Odd-window descent.  Write a subset T of mu_N as antipodal pairs {+-y_i} and
singles S (pair-free, in classes disjoint from the pairs).  With
Q(w) = prod_i (1 - y_i^2 w) (a split divisor of w^(N/2) - 1) and
R_S(w) = sum_m e_(2m+1)(S) w^m,

    e_(2m+1)(T) = [w^m] (Q . R_S),      e_(2m)(T) = [w^m] (Q . R_S^even).

Claims asserted (exact integer arithmetic in Z[zeta_N]):
  1. The identity on 300 random sets at N = 16, 32, all m.
  2. No 6-subset U of mu_16 has e_2(U) = e_3(U) = 0: of the 8008 subsets,
     7616 have no vanishing e_1..e_5, 336 have only e_3 = 0, and 56 (the
     pair-closed ones) have e_1 = e_3 = e_5 = 0.
  3. Consequence: a 14-subset of mu_32 with exactly two singles is never a
     zero of (e_5, e_7, e_9).

Runtime: a few seconds.  Stdlib only.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import binary_carry_coincidence_audit as b  # noqa: E402


def polymul(A, B, d):
    out = [[0] * d for _ in range(len(A) + len(B) - 1)]
    for i, a in enumerate(A):
        for j, c in enumerate(B):
            out[i + j] = b.add(out[i + j], b.mul(a, c))
    return out


def check_identity(rng):
    for _ in range(300):
        N = rng.choice((16, 32))
        d = N // 2
        classes = rng.sample(range(d), rng.randint(1, d))
        npairs = rng.randint(0, len(classes))
        pairs, singles = classes[:npairs], classes[npairs:]
        S = [c + d * rng.randint(0, 1) for c in singles]
        T = [c for c in pairs] + [c + d for c in pairs] + S
        n = len(T)
        eT = b.esym(N, T, n)
        eS = b.esym(N, S, len(S))
        U = [(2 * c) % N for c in pairs]
        eU = b.esym(N, U, len(U))
        Q = [eU[m] if m % 2 == 0 else [-x for x in eU[m]]
             for m in range(len(U) + 1)]
        Rodd = [eS[2 * m + 1] for m in range((len(S) + 1) // 2) if 2 * m + 1 <= len(S)] or [[0] * d]
        Rev = [eS[2 * m] for m in range(len(S) // 2 + 1)]
        Po = polymul(Q, Rodd, d)
        Pe = polymul(Q, Rev, d)
        for m in range(n + 1):
            j = m
            if j % 2:
                k = (j - 1) // 2
                val = Po[k] if k < len(Po) else [0] * d
            else:
                k = j // 2
                val = Pe[k] if k < len(Pe) else [0] * d
            assert val == eT[j], (N, T, j)


def main():
    rng = random.Random(32)
    check_identity(rng)
    print("1. e_j(T) = [w^m](Q R_S) for odd j and [w^m](Q R_S^even) for even j")

    N = 16
    pattern = {}
    for U in itertools.combinations(range(N), 6):
        e = b.esym(N, list(U), 6)
        key = tuple(int(not any(e[j])) for j in range(1, 6))
        pattern[key] = pattern.get(key, 0) + 1
    assert pattern == {(0, 0, 0, 0, 0): 7616, (0, 0, 1, 0, 0): 336,
                       (1, 0, 1, 0, 1): 56}
    print("2. no 6-subset of mu_16 has e_2 = e_3 = 0 (patterns 7616/336/56)")
    print("3. hence two singles never give a (e_5, e_7, e_9) zero at N = 32")
    print("PASS")


if __name__ == "__main__":
    main()
