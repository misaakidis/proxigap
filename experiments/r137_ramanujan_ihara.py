#!/usr/bin/env python3
"""R137 (task #202) -- the Ramanujan / Ihara round.

Adjudicates notes/kneser_darkstate_ramanujan_ihara_scan.md items 3 and 4.

  A. PRECONDITION TEST ON "OUR TREE".  The Ihara zeta is an Euler product over
     PRIME CLOSED GEODESICS.  A tree has none.  So the fold tower's zeta is
     identically 1 and the graph-RH is VACUOUS on it -- we have the tree and
     not the quotient.
  B. THE CRYSTAL'S OWN 3-REGULAR GRAPH, which IS a legitimate finite object:
     Cay(Z/n, {+1, -1, n/2}) -- the n-cycle plus the ANTIPODAL chords, i.e.
     the domain's cyclic structure plus the fold.  Spectrum in closed form,
     Ramanujan test, Ihara zeta by Ihara's formula (sourced), and the
     Alon-Boppana behaviour as n grows.
  C. THE GRAPH-RH VERIFIED ON OUR OWN GRAPHS: Ramanujan <=> the nontrivial
     spectral factors 1 - lambda u + q u^2 have their roots on |u| = 1/sqrt(q).
  D. THE SQUARE-ROOT CEILING PLACEMENT: 2 sqrt(d-1) against |G| = sqrt(p).
"""
import cmath, math
from fractions import Fraction as F

print("=" * 78)
print("A. PRECONDITION TEST -- THE FOLD TOWER IS A TREE, AND A TREE HAS NO ZETA")
print("=" * 78)
print("  Sourced definition: zeta_G(u) = prod over PRIME CLOSED GEODESICS")
print("  (backtrackless, tailless, reduced closed walks) of (1 - u^L(p))^{-1}.")
print("  A TREE HAS NO CLOSED WALK THAT IS BACKTRACKLESS: any closed walk in a")
print("  tree must retrace an edge.  So the Euler product is EMPTY and")
print("  zeta_tree(u) = 1 IDENTICALLY.  Cycle rank confirms it:")
for v in range(2, 7):
    leaves = 2 ** v
    V = 2 ** (v + 1) - 1                     # full binary tree with 2^v leaves
    E = V - 1
    print(f"    fold tower v = {v}: leaves {leaves:3d}, |V| = {V:3d}, |E| = {E:3d}, "
          f"cycle rank r = |E| - |V| + 1 = {E - V + 1}")
print("  r = 0 at every level, so there is nothing for Ihara's formula to")
print("  compute and the graph-RH is VACUOUSLY true on the tower.")
print()
print("  THE PLACEMENT THAT FOLLOWS: the Ramanujan property is a property of")
print("  FINITE QUOTIENTS Gamma \\ T of the (q+1)-regular tree, not of the tree.")
print("  WE HAVE THE TREE AND WE DO NOT HAVE THE LATTICE Gamma.  Ihara's own")
print("  origin is sourced and is our home -- 'discrete subgroups of the")
print("  two-by-two p-adic special linear group' -- but a discrete subgroup is")
print("  exactly the structure the corpus does not have.")

print()
print("=" * 78)
print("B. THE CRYSTAL'S OWN 3-REGULAR GRAPH: CYCLE PLUS ANTIPODAL CHORDS")
print("=" * 78)
print("  Cay(Z/n, S) with S = {+1, -1, n/2} -- the domain's cyclic structure")
print("  plus THE FOLD.  Symmetric (n/2 is its own inverse), so 3-regular, and")
print("  it is the natural finite 3-regular object the corpus actually owns.")
print("  SPECTRUM IN CLOSED FORM: chi_k(x) = omega^{kx} gives")
print("      lambda_k = 2 cos(2 pi k / n) + (-1)^k .")
print()
d, q = 3, 2
ram = 2 * math.sqrt(q)
print(f"  Ramanujan bound at d = {d}: 2 sqrt(d-1) = 2 sqrt(2) = {ram:.6f}")
print(f"  {'n':>6} {'lambda_1 (trivial)':>19} {'max |lambda| nontrivial':>25} "
      f"{'Ramanujan?':>12}")
for v in range(3, 12):
    n = 2 ** v
    lam = [2 * math.cos(2 * math.pi * k / n) + (-1) ** k for k in range(n)]
    triv = lam[0]
    nontriv = max(abs(x) for x in lam[1:])
    print(f"  {n:>6} {triv:>19.6f} {nontriv:>25.6f} "
          f"{'YES' if nontriv <= ram + 1e-12 else 'no':>12}")
print()
print("  SO THE CRYSTAL'S OWN 3-REGULAR GRAPH IS RAMANUJAN AT n = 8 ONLY AND")
print("  FAILS FROM n = 16 ON, WITH max|lambda| -> 3 = d.  That is textbook")
print("  Alon-Boppana behaviour for a NON-EXPANDING family: a cycle with chords")
print("  has polynomial growth, and expanders need exponential growth.")
print("  AND THE CORPUS ALREADY BANKED THE REASON: R76/R81's CAT(0) FLAT -- the")
print("  crystal's symmetry group is a Bieberbach space group on a nonpositively")
print("  curved space sitting at the FLAT/parabolic locus, i.e. POLYNOMIAL")
print("  growth.  A flat object cannot be an expander.  R135 said the same thing")
print("  from the other side: the crystal has NO SPHERICAL LEG.")
print()
print("  the second eigenvalue's approach to d, quantified:")
for v in (3, 4, 5, 6, 8, 10, 12, 14, 16, 20):
    n = 2 ** v
    lam2 = 2 * math.cos(2 * math.pi * 2 / n) + 1
    print(f"    n = 2^{v:<2d}: lambda_2 = 2cos(4 pi/n) + 1 = {lam2:.9f}  "
          f"(d - lambda_2 = {3 - lam2:.3e})")

print()
print("=" * 78)
print("C. THE GRAPH-RH, VERIFIED ON OUR OWN GRAPHS")
print("=" * 78)
print("  Sourced (doubly): 'a regular graph is Ramanujan if and only if its")
print("  Ihara zeta function satisfies an analog of the Riemann hypothesis'")
print("  (Sunada).  Ihara's formula, sourced: zeta_G(u)^{-1} =")
print("  (1-u^2)^{r-1} det(I - A u + q u^2 I) for (q+1)-regular G.")
print("  So the spectral factors are 1 - lambda u + q u^2, and:")
print("    lambda^2 <= 4q  =>  roots complex conjugate with |u|^2 = 1/q")
print("                        (product of roots = 1/q) -- ON the critical")
print("                        circle |u| = 1/sqrt(q);")
print("    lambda^2 >  4q  =>  roots REAL and off it.")
print("  THAT IS THE EQUIVALENCE, and it is one line.  MEASURED on our graphs:")
print(f"  {'n':>6} {'r = |E|-|V|+1':>14} {'roots off |u|=1/sqrt q':>24} "
      f"{'RH holds?':>11}")
for v in range(3, 9):
    n = 2 ** v
    lam = [2 * math.cos(2 * math.pi * k / n) + (-1) ** k for k in range(n)]
    r = (3 * n // 2) - n + 1
    off = 0
    for x in lam[1:]:
        disc = x * x - 4 * q
        if disc > 1e-12:
            off += 1
        else:
            u = (x + cmath.sqrt(complex(disc))) / (2 * q)
            assert abs(abs(u) - 1 / math.sqrt(q)) < 1e-9
    print(f"  {n:>6} {r:>14} {off:>24} {'YES' if off == 0 else 'NO':>11}")
print()
print("  AND THE ZETA ITSELF, EXACTLY, AT n = 8 (integer coefficients):")
n = 8
lam = [2 * math.cos(2 * math.pi * k / n) + (-1) ** k for k in range(n)]
print(f"    spectrum: {[round(x, 6) for x in lam]}")
print(f"    r = {(3*n//2) - n + 1}, so zeta^-1(u) = (1-u^2)^{(3*n//2)-n} * "
      f"prod_k (1 - lambda_k u + 2u^2)")
# exact: lambda values at n=8 are 3, -1+sqrt2... compute exactly via integer poly
# det(I - Au + 2u^2 I) = prod_k (1 - lam_k u + 2u^2); expand numerically then round
poly = [1.0]
for x in lam:
    fac = [1.0, -x, 2.0]
    new = [0.0] * (len(poly) + 2)
    for i, a in enumerate(poly):
        for j, b in enumerate(fac):
            new[i + j] += a * b
    poly = new
print("    det(I - Au + 2u^2 I) coefficients (u^0 .. u^16), rounded:")
print("      ", [int(round(c)) for c in poly])
print(f"    check: constant term = 1 -> {int(round(poly[0]))}, and the")
print(f"    leading term = 2^n = {2**n} -> {int(round(poly[-1]))}")

print()
print("=" * 78)
print("D. THE SQUARE-ROOT CEILING PLACEMENT")
print("=" * 78)
print("  RAMANUJAN:   |lambda_nontrivial| <= 2 sqrt(d-1)   against the trivial d")
print("  GAUSS SUM:   |G(chi,psi)| = sqrt(p)               against the trivial p")
print("  Both are SQUARE-ROOT-OF-THE-TRIVIAL-SCALE ceilings, i.e. square-root")
print("  cancellation, i.e. 'RH at the relevant place'.  Ratios:")
for dd in (3, 4, 5, 8, 17, 100):
    print(f"    d = {dd:4d}: 2 sqrt(d-1)/d = {2*math.sqrt(dd-1)/dd:.6f}")
for pp in (97, 193, 1153, 65537):
    print(f"    p = {pp:6d}: sqrt(p)/p     = {math.sqrt(pp)/pp:.6f}")
print("  The shapes agree; the constants differ (2 sqrt(d-1) vs sqrt(p)) because")
print("  the trivial scale is a DEGREE in one case and a FIELD SIZE in the other.")
print("  R125 banked |G| = sqrt(p) as TOTAL-type -- the magnitude of a COMPLETE")
print("  character sum, provable and blind.  THE GRAPH CASE IS THE SAME TYPE:")
print("  a bound on a COMPLETE spectral invariant, provable and blind to which")
print("  configuration.  So the graph-RH is a THIRD member of the")
print("  provable-critical-line family and it sorts the same way.")
print()
print("  DOES THE GRAPH CASE ADD ANYTHING THE OTHER TWO LACK?  Its distinctive")
print("  feature is the SPECTRAL GAP = COMBINATORIAL EXPANSION equivalence, via")
print("  the expander mixing lemma:")
print("      | e(S,T) - d|S||T|/N |  <=  lambda sqrt(|S||T|).")
print("  THAT IS A BOUND WITH A NONZERO ERROR TERM, and harith needs an EXACT")
print("  sector count (zero collisions).  A statement with an error term can")
print("  never certify a zero.  SO THE EXPANSION EQUIVALENCE IS ALSO TOTAL-TYPE")
print("  AND NOTHING ESCAPES THE DIAGNOSTIC.  Sized at the prize for the record:")
N = 2 ** 20
for lam_ in (2 * math.sqrt(2), 3.0):
    S = T = 2 ** 19
    err = lam_ * math.sqrt(S * T)
    print(f"    lambda = {lam_:.4f}: mixing-lemma error term on |S|=|T|=2^19 is "
          f"{err:.4g} = 2^{math.log2(err):.1f}")
print("  -- against a target of EXACTLY ZERO collisions.  The error term alone")
print("  is 2^19-ish while the quantity to be certified is 0.  Not close.")
