#!/usr/bin/env python3
"""R64 — stress-testing the nine arguments: the two claim-form errors that need arithmetic.

Two cells.  (The rest of the round is adjudication against banked results.)

  A. ARGUMENT 1's UNIQUENESS QUANTIFIER.  The claim is "every faithful finite
     self-verifying representation is provably isomorphic to THIS ONE".  Stone-von
     Neumann gives uniqueness of the irrep of a GIVEN group with a GIVEN central
     character.  Test whether that yields uniqueness ACROSS instances: are crystals
     at different n isomorphic?

  B. ARGUMENT 2's SURVIVAL PREMISE.  The claim is "only crystal states outlive the
     cascade".  Count the states surviving ONE fold and the states surviving all v
     folds LOSSLESSLY, and see which claim the arithmetic supports.
"""
from itertools import combinations
from collections import Counter

# ------------------------------------------------------------------ cell A
def cell_A():
    print("=" * 74)
    print("A. ARGUMENT 1's UNIQUENESS QUANTIFIER: within an instance, or across?")
    print("=" * 74)
    print("  SvN: the finite Heisenberg group H_n has exactly ONE irrep of a given")
    print("  central character, of dimension n (finrank_eq_of_irred), and any two")
    print("  realisations are uniquely isomorphic (exists_intertwiner).")
    print()
    print("   n     dim of the SvN irrep    isomorphic to the n' irrep for n' != n?")
    for n in (8, 16, 32, 1 << 20):
        print(f"  {n:7d} {n:22d}    NO -- different dimension")
    print()
    print("  So uniqueness is WITHIN an instance: it fixes the representation once the")
    print("  group (hence n) and the central character are fixed.  It says NOTHING")
    print("  about WHICH n, and representations at different n are not even of the")
    print("  same dimension.  Adding the band gives a second parameter:")
    print("   (v, log2 q)   n = 2^v     q         D = d0(q)   B = n/D   log2 p = n/q")
    for v, lq in ((20, 12), (20, 11), (10, 4), (405, 396)):
        n_disp = f"2^{v}"
        q = 1 << lq
        D = 1 << (lq + 1)
        print(f"   ({v:3d}, {lq:3d})   {n_disp:9s} 2^{lq:<8d} 2^{lq+1:<9d} 2^{v-lq-1:<7d}"
              f" 2^{v}/2^{lq} = 2^{v-lq}")
    print()
    print("  => R60's count applies: TWO free integers generate the family.  The honest")
    print("     claim form is 'isomorphic to a crystal, and to a UNIQUE one once its two")
    print("     integers are fixed' -- a two-parameter family, not a single object.")
    print("     'THIS ONE' is false as written.")
    print()
    print("  AND THE SECOND SLIDE THE WORD INVITES: two different uniquenesses.")
    print("    SvN's    : the REPRESENTATION is unique             -- a THEOREM")
    print("    harith's : the VACUUM inside it is unique           -- OPEN, and provably")
    print("               needs an archimedean input (R44 via R60.5)")
    print("  Argument 1 owns the first and not the second.  R47.5 flagged this once; it")
    print("  must be repeated in the argument's own statement.")

# ------------------------------------------------------------------ cell B
def cell_B(v=4):
    print()
    print("=" * 74)
    print("B. ARGUMENT 2's SURVIVAL PREMISE: 'only crystal states outlive the cascade'")
    print("=" * 74)
    n = 1 << v
    half = n // 2
    # a state = a subset M; the fold pushforward is a multiset on Z/(n/2)
    # "survives one fold" = the pushforward is nonzero as a function
    # "survives losslessly through all v folds" = M is invariant under x -> -x at
    #   every level, i.e. M is a union of cosets of mu_{2^k} for every k -- the
    #   stationary sector
    surv1 = 0
    for mask in range(1 << n):
        M = [i for i in range(n) if mask >> i & 1]
        if M:                                     # pushforward nonzero iff M nonempty
            surv1 += 1
    # lossless: M invariant under the FULL antipodal tower, i.e. a union of mu_{2^v}?
    # at each level k the fold loses nothing iff M is a union of mu_2-cosets at that
    # level; iterating, M must be a union of cosets of mu_{2^k} for all k <= v, i.e.
    # M is empty or all of mu_n -- unless we track the shrinking domain.  Do it honestly:
    def lossless(M):
        cur = Counter(M)
        N = n
        while N > 1:
            H = N // 2
            # the fold loses nothing iff cur is constant on antipodal pairs
            for j in range(H):
                if cur.get(j, 0) != cur.get(j + H, 0):
                    return False
            nxt = Counter()
            for j in range(H):
                nxt[j] = cur.get(j, 0) + cur.get(j + H, 0)
            cur, N = nxt, H
        return True
    ll = 0
    for mask in range(1 << n):
        M = [i for i in range(n) if mask >> i & 1]
        if M and lossless(M):
            ll += 1
    print(f"  n = {n}: states (nonempty subsets)                       {(1<<n)-1}")
    print(f"           surviving ONE fold (nonzero pushforward)        {surv1}")
    print(f"           surviving ALL {v} folds LOSSLESSLY               {ll}")
    print(f"           the lossless ones are the unions of mu_n-cosets = {{mu_n}} itself"
          f" (and its translates if any)")
    print()
    print("  => 'only crystal states outlive the cascade' is TOO STRONG: every nonempty")
    print("     state survives every fold (reduced), because the pushforward of a")
    print("     nonempty multiset is nonempty.  What is rare is surviving LOSSLESSLY.")
    print("     The premise needs the word 'losslessly', and with it it is banked")
    print("     (R35's stationary sector; crystal_eq_stationary).  Without it the")
    print("     argument proves nothing, because nothing is excluded.")

if __name__ == "__main__":
    cell_A(); cell_B()
