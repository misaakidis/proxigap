#!/usr/bin/env python3
"""R62 — Lorentz and spinors: the absence half as a theorem, the presence half scoped.

Four cells, exact arithmetic.

  A. NO BOOSTS, FROM Aut.  Every automorphism of Z/2^v is multiplication by an odd
     unit, and v_2(u x) = v_2(x) for u odd -- so the filtration is preserved by the
     FULL automorphism group.  Verified.

  B. AND THE ABSENCE IS NOT A SHORTAGE OF SYMMETRY.  Compute the full isometry
     group of the tower's ultrametric (the automorphism group of the rooted binary
     tree) by brute force at v = 2, 3, compare to 2^(2^v - 1), and confirm every
     element preserves v_2 of differences -- which it must, since the metric IS
     v_2 of the difference.  A colossal symmetry group with no boosts.

  C. SL_2 IS THE SPIN GROUP OF A TERNARY FORM.  Conjugation by SL_2(Z/n) on the
     3-dimensional space of trace-zero 2x2 matrices preserves the determinant --
     a ternary quadratic form -- exactly as SL_2(R) = Spin(2,1).  Verified on
     random group elements.

  D. THE PARITY GRADING AND THE ORDER OF THE ANOMALY.  S^2 = n * PARITY gives the
     even/odd split of the Weil representation; and the metaplectic cover is a
     DOUBLE cover (kernel Z/2Z, verbatim from the fetched source), so a mu_8-valued
     phase cannot be its cocycle.
"""
from math import gcd
from itertools import permutations
import random

# ------------------------------------------------------------------ cell A
def cell_A():
    print("=" * 74)
    print("A. NO BOOSTS: every automorphism of the domain preserves v_2")
    print("=" * 74)
    def v2(x, v):
        if x % (1 << v) == 0: return v
        k = 0
        x %= (1 << v)
        while x % 2 == 0:
            x //= 2; k += 1
        return k
    print("   v    |Aut| = phi(2^v)   all u odd?   v_2(u x) = v_2(x) for all u, x?")
    for v in (3, 4, 5, 6):
        n = 1 << v
        aut = [u for u in range(1, n) if gcd(u, n) == 1]
        allodd = all(u % 2 == 1 for u in aut)
        ok = all(v2(u * x, v) == v2(x, v) for u in aut for x in range(n))
        print(f"  {v:4d} {len(aut):17d}   {str(allodd):>10}   {ok}")
    print("\n  Aut(Z/2^v) = (Z/2^v)^* acts by multiplication by ODD units, and")
    print("  v_2(u x) = v_2(u) + v_2(x) = v_2(x) for u odd.  So THE FILTRATION IS AN")
    print("  INVARIANT OF THE FULL AUTOMORPHISM GROUP.  Since Gal(Q(zeta_n)/Q) is")
    print("  isomorphic to (Z/n)^* = Aut(mu_n), R36's 'v_2 is a Galois invariant' IS")
    print("  this statement -- there is no larger structure group to check, so the")
    print("  boost question is FORMULATED and ANSWERED NO by a banked theorem.")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 74)
    print("B. THE ABSENCE IS NOT A SHORTAGE OF SYMMETRY: the ultrametric's isometries")
    print("=" * 74)
    def v2d(x, y, v):
        d = (x - y) % (1 << v)
        if d == 0: return v
        k = 0
        while d % 2 == 0:
            d //= 2; k += 1
        return k
    print("   v    n    |Isom(ultrametric)| (brute force)   2^(2^v - 1)   match")
    for v in (2, 3):
        n = 1 << v
        cnt = 0
        for p in permutations(range(n)):
            if all(v2d(p[x], p[y], v) == v2d(x, y, v) for x in range(n)
                   for y in range(x + 1, n)):
                cnt += 1
        pred = 1 << ((1 << v) - 1)
        print(f"  {v:4d} {n:4d} {cnt:32d} {pred:13d}   {cnt == pred}")
    for v in (4, 5, 20):
        print(f"  {v:4d} {1<<v:4d} {'(too large to enumerate)':>32s}"
              f" 2^{(1<<v)-1:<11d} predicted")
    print("\n  |Aut(mu_n)| = phi(2^v) = 2^(v-1) : at v = 20 that is 2^19 = 524288.")
    print("  |Isom(ultrametric)| = 2^(2^v - 1) : at v = 20 that is 2^1048575.")
    print("  EVERY isometry preserves v_2 of differences -- BY DEFINITION, since the")
    print("  metric is d(x,y) = 2^{-v_2(x-y)}.  So the model has a symmetry group of")
    print("  order 2^1048575 and provably NO BOOSTS, and the reason is not poverty of")
    print("  symmetry: it is that an ULTRAMETRIC HAS NO INDEFINITE FORM.  Boosts are")
    print("  the isometries that mix a timelike with a spacelike direction of a form")
    print("  of signature (1,k); an ultrametric has no signature at all (R52.5).")

# ------------------------------------------------------------------ cell C
def cell_C(n=16, trials=200):
    print()
    print("=" * 74)
    print(f"C. SL_2(Z/{n}) IS THE SPIN GROUP OF A TERNARY FORM (det on trace-zero)")
    print("=" * 74)
    rng = random.Random(11)
    def mul(A, B):
        return [[(A[0][0]*B[0][0] + A[0][1]*B[1][0]) % n,
                 (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % n],
                [(A[1][0]*B[0][0] + A[1][1]*B[1][0]) % n,
                 (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % n]]
    def det(A):
        return (A[0][0]*A[1][1] - A[0][1]*A[1][0]) % n
    def inv(A):
        d = det(A)
        di = pow(d, -1, n)
        return [[(A[1][1]*di) % n, (-A[0][1]*di) % n],
                [(-A[1][0]*di) % n, (A[0][0]*di) % n]]
    # sample SL_2(Z/n)
    G = []
    while len(G) < trials:
        A = [[rng.randrange(n), rng.randrange(n)], [rng.randrange(n), rng.randrange(n)]]
        if det(A) == 1 % n:
            G.append(A)
    bad = 0
    checked = 0
    for A in G:
        Ai = inv(A)
        for _ in range(5):
            # a trace-zero matrix X = [[a, b], [c, -a]] ; q(X) = -det(X) = a^2 + bc
            a, b, c = rng.randrange(n), rng.randrange(n), rng.randrange(n)
            X = [[a, b], [c, (-a) % n]]
            Y = mul(mul(A, X), Ai)
            tr_ok = (Y[0][0] + Y[1][1]) % n == 0
            q_ok = det(X) == det(Y)
            checked += 1
            if not (tr_ok and q_ok):
                bad += 1
    print(f"  {trials} random SL_2(Z/{n}) elements x 5 trace-zero X each = {checked} checks")
    print(f"  conjugation preserves trace-zero AND the determinant: violations = {bad}")
    print("\n  q(X) = -det(X) = a^2 + bc is a nondegenerate TERNARY quadratic form on the")
    print("  3-dimensional space of trace-zero matrices, and SL_2 acts on it by")
    print("  conjugation preserving q -- which is exactly the map SL_2(R) = Spin(2,1).")
    print("  So the model's symplectic group Sp_2(Z/n) = SL_2(Z/n) IS the spin group of")
    print("  a rank-3 form, i.e. '2+1-dimensional' in the same algebraic sense -- and")
    print("  that independently matches R55's finding that the model's gravity is")
    print("  2+1-like (topological, no local degrees of freedom).")
    print("  SCOPE, and it is what reconciles this with cell A/B: this group acts on")
    print("  PHASE SPACE, and the ternary form lives in an AUXILIARY representation --")
    print("  not on the domain and not on the filtration.  Over Z/n there is no")
    print("  signature (signature needs R), so there is no light cone in that 3-space")
    print("  either.  Real as algebra, empty as geometry.")

# ------------------------------------------------------------------ cell D
def cell_D():
    print()
    print("=" * 74)
    print("D. THE PARITY GRADING, AND THE ORDER OF THE ANOMALY")
    print("=" * 74)
    print("  S^2 = n * PARITY (R46, verified to 1.2e-13 at n = 4..64), so the Weil")
    print("  representation splits into the +1 and -1 eigenspaces of PARITY: the two")
    print("  'chiralities'.  The fold keeps the even one (R40's forced chirality,")
    print("  R59's mu^{-1}(0)), so 'the fold is the chirality selector' is EXACT and")
    print("  already banked three times over.")
    print()
    print("  ORDER CHECK on the 'zeta_8 = the double-cover phase' claim.")
    print("  Fetched source (Wikipedia, Metaplectic group), verbatim: 'The metaplectic")
    print("  group is the double cover of the symplectic group Sp_2n', and the")
    print("  symplectic group 'admits a unique perfect central extension with the")
    print("  kernel Z/2Z, the cyclic group of order 2, which is called the metaplectic")
    print("  group'.")
    for k, name in ((2, "the double cover's kernel Z/2Z"), (8, "our anomaly zeta_8")):
        print(f"    order of {name:34s} = {k}")
    print("  8 != 2, so a mu_8-valued phase CANNOT be the cocycle of a double cover.")
    print("  This is the SECOND occurrence of the same factor-4 error: R57 corrected")
    print("  it for the Hilbert symbol (mu_2) and it recurs here for the double cover")
    print("  (mu_2).  The correct home, twice established: the WEIL INDEX in mu_8,")
    print("  = Milgram's signature mod 8 = 1 (R55), living in the Z/8 of finite")
    print("  quadratic forms (R58).")
    print()
    print("  'Dirac spinor = the full Weil rep' -- KILLED, two ways:")
    print("    (i) Dirac spinors are modules over a CLIFFORD algebra (anticommuting")
    print("        generators, ORTHOGONAL group); the Weil representation is a module")
    print("        over the WEYL algebra (commuting generators, SYMPLECTIC group).")
    print("        They are the same construction for different groups, not each other.")
    print("   (ii) R50.1: this model has NO FERMIONIC SECTOR, so it has no Dirac")
    print("        spinors to identify anything with.")
    print("  The surviving statement is the correct one: the object carries the")
    print("  SYMPLECTIC-spinor (metaplectic/Weil) representation, and R58 verified the")
    print("  Weyl algebra is a CSA split over F_p.  NOTE: the term 'symplectic spinor'")
    print("  was NOT found on the fetched page, so its attribution is recorded as")
    print("  unsourced terminology this round, not as content.")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C(); cell_D()
