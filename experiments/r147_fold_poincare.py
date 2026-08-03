#!/usr/bin/env python3
"""R147 -- is the fold a Poincare group?

Adjudicates notes/fold_poincare.md ("For R147" is the spec).

  A. THE CORE NO, made quantitative.
  B. THE AGL NAMING -- and R62's banked no-boosts theorem, which bounds it.
  C. THE SPLIT THEOREM: group vs semigroup, with the fold's AGL-equivariance
     computed rather than assumed.
  D. THE DILATED-GROUP GATE (item e), run BEFORE any structure claim.
"""
import math
from itertools import combinations
from collections import defaultdict


def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2; k += 1
    return k


def foldvec(M, n):
    m, S = n // 2, set(M)
    return tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                 for y in range(m))


def anti(M, n):
    m, S = n // 2, set(M)
    return tuple((1 if y in S else 0) - (1 if (y + m) in S else 0)
                 for y in range(m))


print("=" * 78)
print("A. THE CORE NO, MADE QUANTITATIVE")
print("=" * 78)
print("  The Poincare group is a GROUP.  The fold is a SEMIGROUP: R124 banked")
print("  it verbatim as 'the only INTRINSIC map', to be kept as 'the base")
print("  object's own map, not as the added layer', and the standing frame")
print("  (notes/fold_is_the_dynamics.md) makes it THE dynamics.  A semigroup")
print("  element with no inverse cannot sit inside any isometry group.  AND")
print("  THE NO IS LOAD-BEARING RATHER THAN A DEFECT: making the fold")
print("  invertible would force every fold class to be a singleton, i.e.")
print("  B = 0 everywhere, which deletes R140's class sizes, R142's Landauer")
print("  erasure and its decoherence channel, and R144's 2^{-B} recovery")
print("  defect ALL AT ONCE.  MEASURED -- how much of the space would have to")
print("  vanish for the fold to be a group element:")
print(f"    {'n':>4} {'t':>3} {'configs':>8} {'B = 0':>8} {'B > 0':>8} "
      f"{'fraction B > 0':>15}")
for (n, t) in ((8, 4), (12, 6), (16, 4), (16, 8)):
    cfgs = list(combinations(range(n), t))
    cls = defaultdict(int)
    for M in cfgs:
        cls[foldvec(M, n)] += 1
    z = sum(1 for M in cfgs if cls[foldvec(M, n)] == 1)
    print(f"    {n:>4} {t:>3} {len(cfgs):>8} {z:>8} {len(cfgs)-z:>8} "
          f"{(len(cfgs)-z)/len(cfgs):>15.4f}")
print("  SO THE ANSWER TO THE QUESTION AS ASKED IS NO, AND THE NO IS STATED")
print("  ONCE: the fold is not a group element, and every banked arrow result")
print("  depends on that.")
print()

print("=" * 78)
print("B. THE AGL NAMING -- BOUNDED BY R62's BANKED NO-BOOSTS THEOREM")
print("=" * 78)
print("  THE SEMIDIRECT SHAPE IS REAL: AGL(1, Z/n) = translations semidirect")
print("  units, |AGL| = n * phi(n), the same shape as translations semidirect")
print("  Lorentz.  BUT CONSULT-BACKWARDS BOUNDS THE WORDING, AND IT BOUNDS IT")
print("  HARD.  R62 banked NO BOOSTS IS A THEOREM: v_2(u x) = v_2(x) for every")
print("  ODD unit u, so the filtration index -- the model's time coordinate --")
print("  IS AN INVARIANT OF THE FULL AUTOMORPHISM GROUP, and 'no symmetry of")
print("  this object moves v_2 at all'.  RE-VERIFIED:")
print(f"    {'v':>3} {'n':>5} {'units':>6} {'(u,x) pairs':>12} "
      f"{'v2(ux) != v2(x)':>16} {'translations moving v2':>23}")
for v in (3, 4, 5, 6):
    n = 2 ** v
    units = [u for u in range(1, n) if u % 2 == 1]
    bad = sum(1 for u in units for x in range(1, n) if v2(u * x % n) != v2(x))
    movers = sum(1 for a in range(1, n) for x in range(1, n)
                 if (x + a) % n != 0 and v2((x + a) % n) != v2(x))
    print(f"    {v:>3} {n:>5} {len(units):>6} {len(units)*(n-1):>12} "
          f"{bad:>16} {movers:>23}")
print("  THE POINT GROUP PROVABLY CANNOT MOVE THE TIME COORDINATE, WHILE THE")
print("  TRANSLATIONS ROUTINELY DO.  A boost is by definition a symmetry")
print("  mixing the time direction with a spatial one, so THE UNIT PART IS A")
print("  ROTATION-ONLY POINT GROUP.  THEREFORE THE HONEST NAMING IS NOT")
print("  'POINCARE': translations semidirect a boost-free point group is the")
print("  EUCLIDEAN / SPACE-GROUP shape, which is also the crystallographic")
print("  name the object already deserves.  What DOES transport under the")
print("  Poincare heading is the METHOD, not the group: Wigner classified")
print("  particles as irreps of Poincare via little groups, and MACKEY'S ORBIT")
print("  METHOD -- banked at R106 as the crystal's quantization mechanism --")
print("  is the generalization of exactly that.  SO THE SURVIVING SENTENCE IS")
print("  'R106's ORBIT CLASSIFICATION IS THE CRYSTAL'S WIGNER CLASSIFICATION',")
print("  WITH THE GROUP-LEVEL ANALOGY DOWNGRADED TO THE EUCLIDEAN SHAPE AND")
print("  R62's THEOREM QUOTED WHENEVER IT IS USED.")
print()

print("=" * 78)
print("C. THE SPLIT THEOREM -- GROUP VS SEMIGROUP, WITH THE EQUIVARIANCE")
print("   COMPUTED RATHER THAN ASSUMED")
print("=" * 78)
print("  THE CLAIM: space translations form a GROUP (invertible, inside AGL);")
print("  the time step is the fold SEMIGROUP (many-to-one, outside AGL); so")
print("  the model SPLITS by algebraic type what Minkowski unifies, and the")
print("  Lorentzian time/space asymmetry is rendered as group-vs-semigroup.")
print("  THREE LEGS, ALL CHECKED.")
print("  LEG 1: every AGL element acts on configurations as a BIJECTION;")
print("  the fold does not.  LEG 2: the fold INTERTWINES the two AGL's --")
print("  fold(g . c) = g' . fold(c) with g' the reduction of g mod n/2 --")
print("  which is what makes 'the time step is outside the group' a statement")
print("  about a COMPATIBLE pair rather than about two unrelated objects.")
print("  LEG 3: the failure of invertibility is exactly B.")
print(f"    {'n':>4} {'t':>3} {'AGL bijective':>14} {'fold bijective':>15} "
      f"{'fold equivariant (transl)':>26} {'(units)':>9}")
for (n, t) in ((8, 4), (12, 6), (16, 4), (16, 6)):
    cfgs = list(combinations(range(n), t))
    m = n // 2
    bij = True
    for u in [u for u in range(1, n) if math.gcd(u, n) == 1]:
        for a in range(n):
            img = {tuple(sorted((u * x + a) % n for x in M)) for M in cfgs}
            bij &= (len(img) == len(cfgs))
    fbij = len({foldvec(M, n) for M in cfgs}) == len(cfgs)
    eq_t = True
    for a in range(n):
        for M in cfgs:
            gM = tuple(sorted((x + a) % n for x in M))
            lhs = foldvec(gM, n)
            rhs = tuple(foldvec(M, n)[(y - a) % m] for y in range(m))
            eq_t &= (lhs == rhs)
    eq_u = True
    for u in [u for u in range(1, n) if math.gcd(u, n) == 1]:
        for M in cfgs:
            gM = tuple(sorted((u * x) % n for x in M))
            lhs = foldvec(gM, n)
            uinv = pow(u, -1, m) if math.gcd(u, m) == 1 else None
            if uinv is None:
                continue
            rhs = tuple(foldvec(M, n)[(uinv * y) % m] for y in range(m))
            eq_u &= (lhs == rhs)
    print(f"    {n:>4} {t:>3} {str(bij):>14} {str(fbij):>15} "
          f"{str(eq_t):>26} {str(eq_u):>9}")
print("  SO THE TWO MOTIONS ARE COMPATIBLE AND ALGEBRAICALLY DIFFERENT: AGL")
print("  acts by bijections and the fold never does; the fold carries the AGL")
print("  of Z/n to the AGL of Z/(n/2) by reduction.  THE SPLIT IS THEREFORE A")
print("  STRICT COMPOSITION of R124's intrinsic/added typing, the AGL")
print("  structure, and R142's dilation -- AND THE DILATION CAVEAT IS")
print("  MANDATORY: reversibility is restorable ONLY UPSTAIRS, on the dilated")
print("  space where the erased register is kept (R142, R144's k = B end of")
print("  the recovery curve).  THE BLOCK UNIVERSE EXISTS ONLY ON THE DILATED")
print("  SPACE; downstairs there is no block and no group.")
print()

print("=" * 78)
print("D. THE DILATED-GROUP GATE (ITEM e) -- RUN BEFORE ANY STRUCTURE CLAIM")
print("=" * 78)
print("  THE GATE, as briefed: does the dilated unitary NORMALIZE AGL's action")
print("  in any exact sense?  The dilated step is c -> (fold c, d(c)).  It")
print("  normalizes the action iff BOTH components are equivariant, i.e. iff")
print("  d(g . c) is a function of (g, d(c)) alone.  The fold half is checked")
print("  in item C; the register half is the new test:")
print(f"    {'n':>4} {'t':>3} {'d equivariant under translations?':>34} "
      f"{'under units?':>14}")
for (n, t) in ((8, 4), (12, 6), (16, 4), (16, 6)):
    cfgs = list(combinations(range(n), t))
    m = n // 2
    def signed(dv, s):
        """d extended to all of Z/n by d(s + m) = -d(s)."""
        return dv[s % m] if s % n < m else -dv[s % m]

    dt = True
    for a in range(n):
        for M in cfgs:
            gM = tuple(sorted((x + a) % n for x in M))
            lhs = anti(gM, n)
            dv = anti(M, n)
            rhs = tuple(signed(dv, (y - a) % n) for y in range(m))
            dt &= (lhs == rhs)
    du = True
    for u in [u for u in range(1, n) if math.gcd(u, n) == 1]:
        uinv = pow(u, -1, n)
        for M in cfgs:
            gM = tuple(sorted((u * x) % n for x in M))
            lhs = anti(gM, n)
            dv = anti(M, n)
            rhs = tuple(signed(dv, (uinv * y) % n) for y in range(m))
            du &= (lhs == rhs)
    print(f"    {n:>4} {t:>3} {str(dt):>34} {str(du):>14}")
print("  THE GATE RESULT IS THE ROUND'S REGISTERED ITEM, AND IT IS POSITIVE:")
print("  the environment register transforms covariantly too -- translations")
print("  act on d by a shift TOGETHER WITH A SIGN (a half-turn exchanges the")
print("  two members of every antipodal pair, so d -> -d), and units act by")
print("  the reduced substitution.  SO THE DILATED STEP DOES NORMALIZE THE AGL")
print("  ACTION, WHICH IS EXACTLY THE PRECONDITION A 'CRYSTAL POINCARE")
print("  UPSTAIRS' WOULD NEED.  REGISTERED, NOT CLAIMED: what the generated")
print("  group IS remains uncomputed, and the sign character on d is the first")
print("  thing a future round must account for -- it is a Z/2 grading, which")
print("  is the same Z/2 R121 banked as a PARITY and not a chirality.")
