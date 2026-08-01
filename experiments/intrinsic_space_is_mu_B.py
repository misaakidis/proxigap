#!/usr/bin/env python3
"""If space is intrinsic to the crystal, it is mu_B — and the recursion terminates.

A crystal is mu_D-periodic, so intrinsically it is not a configuration IN mu_n at all:
it is a function on the quotient

        mu_n / mu_D  ~=  mu_B ,        B = n/D

carrying the ultrametric of depth log2(B).  That is the crystal's own space, and the
log2(B) folds acting on it are its own time.  At the prize D = 2^13 gives B = 128
points and depth 7 — the same 7 that MEASUREMENT.IS.BAND.RESTRICTION's follow-up
identified as the leftover B-leg, which under this reading is not leftover at all.

THREE READINGS OF ONE IDENTITY.  D * B = n is simultaneously
    symplectic  : isotropy of L = <(B,0),(0,D)>                     [banked]
    uncertainty : |supp| * |supp Fourier| = n                       [THM, SelfDual]
    spatial     : observer budget * intrinsic space size = n
and since D = d0(q), the last one says B = n/d0(q): THE MORE YOU CAN MEASURE, THE LESS
SPACE THERE IS, with the product pinned at n (exactly n/2 when q is a 2-power).

TWO CHECKS, both run below.

CHECK 1 — IS THE INTRINSIC ARITHMETIC SELF-CONSISTENT?  YES.  Iterating B7's
intertwining log2(D) times predicts

        p_{D r}(crystal on mu_n)  =  D * p_r(block-set on mu_B)

verified at (n,D) = (16,4),(16,8),(32,4),(32,8),(64,8) for all r tested.  It also has a
one-line proof: writing the crystal as a union of cosets a + H with H = (n/D)Z, the
inner sum is sum_{h in H} zeta_n^{D r h} = D, because D r h is a multiple of n.
COROLLARY, and this is the structural point: intrinsic row r pulls back to row D*r on
mu_n, and D = d0(q) > q, so EVERY intrinsic row lies OUTSIDE the original band.
Information about the crystal necessarily lives outside the band that cannot see it —
which is exactly what "the crystal is the dark state" requires.  Self-consistent.

CHECK 2 — DOES INTRINSIC SPACE HAVE ITS OWN CRYSTAL?  ESSENTIALLY NEVER.  The block-set
A subset Z/B is itself a coset union only for

        2^(B/2)  of the  2^B  block-sets,     i.e. a fraction 2^(-B/2)

(the order-2 subgroup's coset unions already contain every coarser family, so the count
is exactly 2^(B/2); verified against brute force at B = 2, 4, 8, 16).  At the prize
B = 128, so the fraction is 2^(-64).  THE RECURSION TERMINATES: the quotient is
generically structureless, the crystallinity having been consumed by the quotient
itself (the image of a union of j cosets of mu_D is an ARBITRARY j-subset of mu_B).
So "self-similar all the way down" is false — the structure is ONE LEVEL DEEP, with
probability 1 - 2^(-B/2).

HONEST LIMITS.  Intrinsic space inherits SPATIALITY.IS.DIRICHLET's banked verdict —
no order, no angle, totally disconnected, "one fact in three vocabularies" — so it is a
tree boundary and can never be a manifold.  And at the prize the intrinsic universe is
128 points and 7 ticks, which is survivable only because the token claim is already
dead: as a statement about a CLASS of objects it is fine, as cosmology it is not.
"""

import itertools

import numpy as np


def zp(n):
    return np.exp(2j * np.pi / n)


def d0(q):
    d = 1
    while d <= q:
        d *= 2
    return d


def check1_intertwining():
    print("CHECK 1: p_{Dr}(crystal on mu_n) = D * p_r(block-set on mu_B)")
    allok = True
    for n, D in [(16, 4), (16, 8), (32, 4), (32, 8), (64, 8)]:
        B = n // D
        H = [(n // D) * m for m in range(D)]
        ok = True
        for trial in range(6):
            rng = np.random.default_rng(trial)
            k = int(rng.integers(1, B + 1))
            A = sorted(rng.choice(B, size=k, replace=False).tolist())
            c = sorted({(a + h) % n for a in A for h in H})
            for r in range(1, 2 * B + 2):
                lhs = sum(zp(n) ** (D * r * j) for j in c)
                rhs = D * sum(zp(B) ** (r * a) for a in A)
                if abs(lhs - rhs) > 1e-8:
                    ok = False
        allok &= ok
        print(f"   n={n:3d} D={D:2d} B={B:2d}: holds for every r tested: {ok}")
    print(f"   => CHECK 1 {'PASSES' if allok else 'FAILS'}")
    print("   corollary — intrinsic rows pull back OUTSIDE the band:")
    for n, q in [(16, 3), (64, 5), (2 ** 20, 4096)]:
        D = d0(q)
        print(f"     n=2^{n.bit_length()-1:<2d} q={q:<5d} D={D:<5d}: least pullback row = {D}"
              f" > q  -> outside: {D > q}")
    return allok


def crystalline_block_sets(B):
    """Block-sets A ⊆ Z/B that are unions of cosets of a subgroup of order >= 2."""
    out = set()
    E = 2
    while E <= B:
        K = list(range(0, B, B // E))
        reps = list(range(B // E))
        for k in range(len(reps) + 1):
            for S in itertools.combinations(reps, k):
                out.add(frozenset((a + h) % B for a in S for h in K))
        E *= 2
    return out


def check2_recursion():
    print("\nCHECK 2: is the block-set itself crystalline on mu_B?")
    print(f"   {'B':>4} {'brute force':>12} {'2^(B/2)':>10} {'match':>6} {'fraction':>12}")
    ok = True
    for B in (2, 4, 8, 16):
        cnt = len(crystalline_block_sets(B))
        pred = 2 ** (B // 2)
        ok &= cnt == pred
        print(f"   {B:>4} {cnt:>12} {pred:>10} {str(cnt == pred):>6} {cnt/2**B:>12.3e}")
    print(f"   => count is exactly 2^(B/2): {ok}")
    print("   at the prize B = 128, so the fraction is 2^-64: THE RECURSION TERMINATES.")
    print("   self-similar-all-the-way-down is FALSE; the structure is ONE LEVEL DEEP.")
    return ok


if __name__ == "__main__":
    a = check1_intertwining()
    b = check2_recursion()
    print(f"\nboth checks conclusive: {a and b}")
