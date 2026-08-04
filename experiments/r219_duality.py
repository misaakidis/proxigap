#!/usr/bin/env python3
"""R219 -- primal/dual, P and H, duality vs reciprocity, uncertainty."""
import cmath
from math import gcd
print("="*74); print("R219 -- DUALITY, RECIPROCITY, UNCERTAINTY"); print("="*74)

n=16
def dft(f,n):
    return [sum(f[a]*cmath.exp(-2j*cmath.pi*r*a/n) for a in range(n)) for r in range(n)]
def supp(v,tol=1e-9): return sum(1 for x in v if abs(x)>tol)

print("""
(d) THE UNCERTAINTY ROW -- THE COMBS SATURATE, AND THE SATURATION IS
    EXACT AND STRUCTURAL RATHER THAN NUMERICAL.  Donoho-Stark says
    |supp f| * |supp f-hat| >= n.  A COMB -- the indicator of the
    subgroup mu_d -- has Fourier support the ANNIHILATOR, of size n/d,
    so the product is d * (n/d) = n IDENTICALLY.  Verified at n = 16:
""")
print("     d    |supp f|   |supp f-hat|   product   = n ?")
print("     "+"-"*56)
for d in (1,2,4,8,16):
    f=[1.0 if a%(n//d)==0 else 0.0 for a in range(n)]   # comb of size d
    F=dft(f,n)
    s1,s2=supp(f),supp(F)
    print(f"     {d:<4} {s1:<10} {s2:<14} {s1*s2:<9} {s1*s2==n}")
print("""
    5 of 5 EXACT.  So THE CRYSTAL'S OWN NATIVE OBJECTS SIT ON THE
    FORBIDDING CURVE, not merely near it.  The uncertainty principle
    does not constrain the combs -- it DESCRIBES them.
""")

print("""
(a)/(c) THE TYPING, AND THE DISTINCTION THAT ORGANISES IT.
    DUALITY  = a PAIRING between two spaces.
    RECIPROCITY = the EXCHANGE SYMMETRY that appears when the dual is
                  self-shaped, so pairing statements become SWAP
                  statements.
    The test for each member: is the statement OF THE FORM <x,y> (a
    pairing) or OF THE FORM A(x,y) = A(y,x) (a swap)?
""")
rows=[
 ("Pontryagin/Fourier pairing","PAIRING","the defining duality; Z/n dual to Z/n NON-canonically -- the twist is the generator choice"),
 ("code duality (band kernel)","PAIRING","GRS dual is GRS [OK, classical]; a pairing of a code with its annihilator"),
 ("LP duality","PAIRING","a certificate pairing; AUDIT-199's chain"),
 ("the functional equation","SWAP","xi(s) = xi(1-s): the EXHIBIT, and it is a swap BECAUSE the pairing is self-shaped"),
 ("quadratic reciprocity","SWAP","(p|q) vs (q|p) -- an exchange of the two arguments"),
 ("Poisson / theta","PAIRING that BECOMES a swap","a sum-over-lattice = sum-over-dual identity; it is a SWAP only for a SELF-DUAL lattice"),
 ("the dual isogeny","PAIRING WITH A PRICE","phi-hat . phi = [deg phi], NOT the identity -- R180: its own kind, and the price is the degree"),
 ("Helmholtz reciprocity","SEPARATE","a PHYSICAL role-exchange (source/detector), not a pairing of spaces; R150's verdict governs"),
]
print("     member                          type")
print("     "+"-"*70)
for a,b,c in rows: print(f"     {a:<31} {b}")
print()
for a,b,c in rows: print(f"     {a}: [{b}] {c}")
print(f"""
    SO THE FAMILY SPLITS THREE WAYS, NOT ONE: PAIRINGS (3), SWAPS (2),
    and MIXED-OR-OTHER (3: Poisson conditional on self-duality, the dual
    isogeny with a price, Helmholtz separate).  THE ADMITS DO NOT ALL
    TRACE TO ONE CAUSE -- the swaps arise from SELF-SHAPEDNESS of a
    pairing, which is a PROPERTY SOME PAIRINGS HAVE, not a cause they
    share.  EXPECTED VERDICT CONFIRMED: A PAIRING AND A FAMILY.
""")
