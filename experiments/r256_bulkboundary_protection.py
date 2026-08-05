#!/usr/bin/env python3
"""R256 verification: bulk-boundary protection round.

Two measured blocks, each with a consistency column against a banked figure:

A. THE FLAT-BUNDLE HOLONOMY (part c, the AB-shape naming's banked leg).
   chi_m(x + n/2) = (-1)^m chi_m(x) for ALL characters m and ALL points x at
   n = 8, 16, 32 -- R123/R155's banked identity re-verified exhaustively.
   The sigma-odd characters are sections of a flat mu_2 bundle with holonomy
   -1: the connection is FLAT (no local field strength) and the holonomy is
   nontrivial, which is the mathematical content the AB name is minted for.

B. THE PROTECTION ASYMMETRY (part b's measured leg).  At n = 16, for every
   unit u in (Z/16)^*: does u preserve the band {r < D}?  does u preserve
   every dyadic shell {r : v2(r) = j}?  CONSISTENCY: at D = 6 exactly 7 of 8
   units must break the band (R241 item a's banked figure, with u = 3 sending
   in-band indices out), while the shells must be preserved by ALL units at
   every D (R241 item a3: shells twist-invariant, the window moves).
   The invariant object (shells) is the R126-priced kind of protected; the
   band is the UN-protected object -- the asymmetry the sort rests on.
"""

from math import gcd

print("=" * 72)
print("A. FLAT-BUNDLE HOLONOMY: chi_m(x + n/2) = (-1)^m chi_m(x)")
print("=" * 72)
import cmath
a_ok = True
for n in (8, 16, 32):
    bad = 0
    for m in range(n):
        for x in range(n):
            lhs = cmath.exp(2j * cmath.pi * m * (x + n // 2) / n)
            rhs = ((-1) ** m) * cmath.exp(2j * cmath.pi * m * x / n)
            if abs(lhs - rhs) > 1e-9:
                bad += 1
    a_ok &= (bad == 0)
    print(f"n={n}: violations over all {n}x{n} (m,x): {bad}")
print(f"A verdict (flat connection, holonomy -1 on odd characters, exact): {a_ok}")

print()
print("=" * 72)
print("B. PROTECTION ASYMMETRY: band vs shells under twist, n = 16")
print("=" * 72)
n = 16
units = [u for u in range(1, n) if gcd(u, n) == 1]
def v2(x):
    k = 0
    while x % 2 == 0 and x > 0:
        x //= 2
        k += 1
    return k
shells = {}
for r in range(1, n):
    shells.setdefault(v2(r), set()).add(r)
b_ok = True
for D in range(2, 9):
    band = set(range(D))
    breakers = [u for u in units if {(u * r) % n for r in band} != band]
    shell_ok = all(all({(u * r) % n for r in sh} == sh for sh in shells.values())
                   for u in units)
    marker = "  <-- R241's banked 7 of 8" if D == 6 else ""
    if D == 6:
        b_ok &= (len(breakers) == 7) and (1 not in breakers)
    b_ok &= shell_ok
    print(f"D={D}: band-breaking units {len(breakers)}/{len(units)} "
          f"(breakers={breakers})  shells preserved by all units: {shell_ok}{marker}")
u = 3
print(f"witness: u=3 sends band indices {{1,2,3}} to {sorted((3*r)%n for r in (1,2,3))} "
      f"(R241's banked witness)")
print(f"B verdict (band twist-VARIANT at the banked figure; shells twist-INVARIANT): {b_ok}")

print()
print(f"ALL SECTIONS PASS: {a_ok and b_ok}")
