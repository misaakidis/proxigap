# Direct test of simultaneous butterfly vanishing

Working audit, not a banked result. The characteristic-zero BCH+1 conjecture
and the prize remain open. No split-prime safety claim follows from this test.

## Target and exact objective

For N=2^m, d=N/2, work in Z[zeta_N]=Z[X]/(X^d+1). For a pair-free T,
write the jth elementary symmetric coefficient in its canonical basis:

    e_j(T) = sum_{i=0}^{d-1} c_i zeta_N^i = U + zeta_N V,

where U contains the even basis coordinates and V the odd coordinates with
one zeta_N factored off. The hypothesis tested is that U,V cannot both be
zero for 1<=j<|T|. This is exactly characteristic-zero BCH+1, not a stronger
surrogate concerning parity, one channel, or positivity.

The objective is the exact nonnegative integer

    E = sum c_i^2 = E_U + E_V.

Orthogonality of the odd Galois embeddings also gives
E = (1/d) sum_{a odd mod N} |sigma_a(e_j(T))|^2.
Thus zero objective is equivalent to the conjectured counterexample. No
floating-point zero threshold or singular-value tolerance is used.

## Search [M], exact arithmetic for each proposal [T]

Source: `bch1_direct_search_20261114.c`. Compile with

    cc -O3 -std=c11 scratchpad/bch1_direct_search_20261114.c -o /tmp/bch1_direct_search

Run the three modes with outputs named as in this directory:

    /tmp/bch1_direct_search 300 3000 0
    /tmp/bch1_direct_search 300 3000 1
    /tmp/bch1_direct_search 100 3000 2

All modes run conductors 32,64,128 with a fixed reproducible seed.
Modes 0 and 1 use support sizes 8 through min(N/2-1,56) and 4<=j<=|T|/2.
Mode 0 minimizes E. Mode 1 minimizes one block first, alternating the target
block between restarts, and then minimizes E on ties. Moves replace one root
by an unused antipodal class or flip its sign, preserving pair-freeness.

Mode 2 uses bases {0,...,d-1} minus {0,4}, |T|=d-2, j=(d-2)/2, and varies
the signs. For these tested parameters, every coordinate of the target
coefficient is even for every proposal. The program asserts this, so the
first mod-2 nonvanishing test cannot settle any of these proposals.

The implementation uses signed 64-bit coefficient coordinates and unsigned
128-bit energies. With |T|<=62 all coefficient and energy bounds fit these
types (coefficients are bounded by C(62,31)). Removal/reinsertion updates are
checked periodically against reconstruction of the full product.

| N | energy-search proposals | lexicographic proposals | carry proposals | simultaneous zeros |
|---|---:|---:|---:|---:|
| 32 | 900000 | 900000 | 300000 | 0 |
| 64 | 900000 | 900000 | 300000 | 0 |
| 128 | 900000 | 900000 | 300000 | 0 |

The ordinary modes encountered 13,232 proposals with exactly one block zero
and at least three roots in each parity class. These are proposal events,
not distinct supports or independent samples. Local searches revisit states
and concentrate near local minima. The 6.3 million proposals provide no
statistical confidence bound on the universal conjecture.

Controls detect a genuine zero when antipodal roots are permitted, and a
genuine one-block zero on a pair-free set. Independent Python audit:

    python3 scratchpad/bch1_direct_audit_20261114.py

It checks reported small witnesses by enumerating all j-subsets, and dense
witnesses by a fresh product expansion, rather than by remove/reinsert.

## A near-cancellation witness [T]

At N=32, let T={6,11,16,17,21,23,26,30}. The target is j=4, with

    e_4(T) = zeta_32^10 + zeta_32^12.

The odd block is exactly zero, the even block has energy 2. The 70 terms
of the elementary symmetric sum reduce to just these two monomials.
This witnesses substantial cancellation without total cancellation. It does
not justify any conjecture that a survivor always has two terms or energy 2.

## Audit correction to the printed section-19 example [T]

The working note `notes/SMOOTH_CHANNEL_CHAIN_RULE_20261113.md` section 19
prints T={0,3,8,12,13,22,23,31} at N=32, j=2 as having zero even block.
Exact subset enumeration instead gives the vector

    [-1,0,2,3,0,-2,-2,0,1,-2,-1,2,2,2,-1,-1],

with block energies 16 and 26: neither is zero. This printed witness does
not support the claimed cancellation. The broader phenomenon is real:
at N=16, T={0,3,4,9}, j=2 has coefficient vector

    [0,-1,0,1,0,-1,0,1],

whose even block is zero and odd block nonzero. The shared working note was
not edited; the correction is recorded here for review.

## Verdict

The core simultaneous-nonvanishing claim survived direct, exact, adversarial
search, including dense cases invisible modulo 2. This is evidence, not a
proof. The energy decomposition is exact but not a strict lower bound: the
missing theorem remains E>0 for every pair-free set. The experiment supplies
no new uniform invariant proving that inequality, and no inference from
these searches to finite-field nonvanishing is valid.
