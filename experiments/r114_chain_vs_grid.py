"""R114 CHECK -- the chain-vs-grid discriminator, stated and verified.

The builder's #177 item 3 compared composite n (D=2 vs D=3) against 2-power n
(D=2 vs D=3), but at a 2-power D=3 is not a divisor at all, so that control is
TRIVIAL: ONLY_3 is zero by divisibility, not by lattice shape.  The NON-trivial
control is a comparable pair at a 2-power, e.g. (D=2, D=4).

THEOREM (elementary).  For subgroups H1, H2 of a finite abelian G and any weight,
  {c : H1-invariant, NOT H2-invariant}  and  {c : H2-invariant, NOT H1-invariant}
are BOTH nonempty only if H1 and H2 are INCOMPARABLE.  If H2 <= H1 then
H1-invariance implies H2-invariance, so the first class is EMPTY.
In Z/2^k the subgroup lattice is a CHAIN, so every pair is comparable and AT MOST
ONE of the two classes is ever nonempty.  In Z/(2^a 3^b) the 2-part and 3-part
subgroups are incomparable, so both can be nonempty -- which is what the census saw.
Verified exhaustively below.
"""
import itertools

def invariant(S, n, d):
    """S invariant under the subgroup of index d, i.e. a union of cosets of <d>."""
    if n % d: return False
    return all(((x+d) % n) in S for x in S)

def classes(n, t, d1, d2):
    only1 = only2 = both = neither = 0
    for M in itertools.combinations(range(n), t):
        S = set(M)
        a = invariant(S, n, d1); b = invariant(S, n, d2)
        if a and b: both += 1
        elif a: only1 += 1
        elif b: only2 += 1
        else: neither += 1
    return only1, only2, both, neither

print("Legend: subgroup <d> has order n/d; 'block size E' in the census = n/d.")
print("A configuration invariant under <d> is a union of cosets of <d>, i.e. an E-block config.\n")

print("=== 2-POWER, COMPARABLE PAIR (the control the census did NOT run) ===")
for (n,t) in [(16,8),(16,4),(32,8)]:
    # <n/2> has order 2 (E=2 blocks); <n/4> has order 4 (E=4 blocks); <n/4> subset <n/2>
    d_E2, d_E4 = n//2, n//4
    o1,o2,bo,ne = classes(n,t,d_E2,d_E4)
    print(f"  n={n} t={t}: ONLY_E2={o1}  ONLY_E4={o2}  BOTH={bo}  NEITHER={ne}"
          f"   -> ONLY_E4 == 0 ? {o2==0}")
print("  (E4-invariance IMPLIES E2-invariance, so ONLY_E4 is EMPTY BY NESTING --")
print("   not by divisibility.  Exactly one class is ever populated in a chain.)\n")

print("=== COMPOSITE n, INCOMPARABLE PAIR (the grid signature) ===")
for (n,t) in [(12,6),(24,6),(12,4)]:
    d_E2, d_E3 = n//2, n//3
    o1,o2,bo,ne = classes(n,t,d_E2,d_E3)
    print(f"  n={n} t={t}: ONLY_E2={o1}  ONLY_E3={o2}  BOTH={bo}  NEITHER={ne}"
          f"   -> BOTH ONLY-classes nonempty ? {o1>0 and o2>0}")
print("  (E2 and E3 subgroups are INCOMPARABLE, so both classes populate.)\n")

print("=== COMPOSITE n, COMPARABLE PAIR -- the chain behaviour survives inside a grid ===")
for (n,t) in [(24,6),(12,6)]:
    d_E2, d_E4 = n//2, n//4
    if n % 4: continue
    o1,o2,bo,ne = classes(n,t,d_E2,d_E4)
    print(f"  n={n} t={t}: ONLY_E2={o1}  ONLY_E4={o2}  -> ONLY_E4 == 0 ? {o2==0}")
print("\nCONCLUSION: the discriminator is INCOMPARABILITY of the two subgroups, not")
print("compositeness of n per se, and not the existence of two thresholds (a chain has")
print("graded thresholds too -- they are just NESTED).")
