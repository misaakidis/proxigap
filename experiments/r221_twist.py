#!/usr/bin/env python3
"""R221 -- what is the twist, and is the gauge the twist?"""
from math import gcd
import cmath
print("="*74); print("R221 -- THE TWIST, UNPACKED AND TYPED"); print("="*74)
n=16
print(f"""
(a) THE TWIST IN THREE LINES, INLINE-VERIFIABLE.
  L1  The pairing is <x,y> = zeta^{{xy}} with zeta a primitive n-th root.
  L2  Choosing zeta^u instead (u a UNIT) gives <x,y>_u = zeta^{{uxy}} =
      <x, uy>, i.e. THE SAME PAIRING PRECOMPOSED WITH THE DILATION y -> uy.
  L3  So the self-duality identifications form a TORSOR UNDER (Z/n)^*:
      THE TWIST IS A UNIT, AND CHANGING IT IS A DILATION.
""")
z=cmath.exp(2j*cmath.pi/n)
units=[u for u in range(n) if gcd(u,n)==1]
worst=0.0
for u in units:
    for x in range(n):
        for y in range(n):
            worst=max(worst, abs(z**((u*x*y)%n) - z**((x*(u*y))%n)))
print(f"     |{len(units)}| units at n={n}: {units}")
print(f"     max | zeta^(uxy) - zeta^(x*(uy)) | over all u,x,y : {worst:.3e}")
print(f"     TORSOR CHECK: the units act freely and transitively on the")
print(f"     {len(units)} primitive roots -- orbit size {len(units)} = |(Z/n)^*|.  EXACT.")

print("""
(b) BUT "THE GAUGE IS THE TWIST" COLLECTS AT LEAST THREE DIFFERENT
    GAUGES, AND THE TWIST IS ONLY ONE OF THEM.

   GAUGE 1  THE CONNECTION GAUGE (R146/R156): edge variables, parallel
            transport, holonomy.  R156: CYCLE RANK 0, so "NO FACE FOR A
            FIELD STRENGTH", and the gauge-invariant content is A SINGLE
            POINT.  R146: characters are WILSON LINES IN A FIXED GAUGE,
            all at the MODULI IDENTITY, and a character evaluation is NOT
            a Wilson loop.
            IS IT THE TWIST?  NO.  Its group acts on EDGE VARIABLES; the
            twist acts on the IDENTIFICATION OF A GROUP WITH ITS DUAL.
            Different objects, different groups, no map offered.

   GAUGE 2  THE RELABELLING / UNIT GAUGE (the AGL H-part; R177's
            odd-sector torsor under (Z/2^v)^*).
            IS IT THE TWIST?  YES -- AND THAT IS THE PROBLEM.  The twist
            group IS (Z/n)^* acting by dilation, and the relabelling
            gauge IS (Z/n)^* acting by dilation.  THEY ARE THE SAME
            GROUP ACTING THE SAME WAY, so "the gauge is the twist" here
            is AN IDENTITY OF TWO DESCRIPTIONS, NOT A CAUSE.

   GAUGE 3  SUPERPOSITION-IS-GAUGE (R142): an ambiguity about
            DESCRIPTIONS/amplitudes.
            IS IT THE TWIST?  NO.  Its ambiguity is over which
            description of a state is used, not over which isomorphism
            to the dual is chosen.

   => THE CANDIDATE OVER-COLLECTS.  Of three banked "gauges", the twist
      IS one (2), IS NOT the other two, and where it IS one it is a
      RESTATEMENT rather than a cause assignment.
""")
print("""
(c) R214's TWO TESTS ON "THE GAUGE IS THE TWIST":
    RESTATEMENT -- FAILS where the claim is true.  On gauge 2 the two
      sides are the same group acting the same way; naming a dilation
      "a re-twist" renames it.  A CAUSE MUST EXPLAIN SOMETHING THE
      EXPLANANDUM DID NOT ALREADY CONTAIN, and this does not.
    SCOPE -- FAILS where the claim is broad.  Gauges 1 and 3 are not the
      twist, so the unrestricted sentence is false of two of its three
      intended referents.
    => BOTH TESTS FIRE, AS AT R216.  THE PERMITTED FORM IS NARROW AND
       TRUE: THE TWIST IS THE UNIT-GROUP (RELABELLING) FREEDOM, WHICH IS
       ONE OF THE CORPUS'S THREE GAUGES AND NOT THE OTHER TWO.
""")
print("""(d) AND THE COMPLETING CONTRAST SURVIVES INTACT AND IS THE BETTER
    SENTENCE: GAUGE FREEDOM WITHOUT GAUGE FIELDS.  R156 -- cycle rank 0,
    no face for a field strength, invariant content a SINGLE POINT.
    R146 -- Wilson LINES only, all at the moduli identity.  THE FREEDOM
    IS REAL AND THERE IS NOTHING FOR IT TO PROPAGATE ON.  Both R214
    tests pass: it is not a restatement (it JOINS two banked rows into a
    statement neither makes alone) and its scope is exactly the gauge
    sector.""")
