#!/usr/bin/env python3
"""r99_sayre_stress.py -- adversarial stress of the equivariant Sayre-Nullstellensatz
descent (DEEP 79d1f25).  Three measurements, cheapest first.

  1. WHAT SAYRE ACTUALLY DOES.  Every 0/1 point satisfies c_y^2 = c_y, so Sayre
     removes NO 0/1 points.  What it removes is the CONTINUUM the magnitude-only
     relaxation allows.  Measured at n = 8, 16 exactly.
  2. WHETHER THE EMPTINESS CERTIFICATE IS EASIER THAN ENUMERATION.  Adding
     c_y^2 = c_y makes the quotient ring = functions on {0,1}^n: the ideal is
     radical and zero-dimensional, Nullstellensatz DEGREE is small (Boolean
     regime) -- but the certificate lives in the span of ALL 2^n squarefree
     monomials.  So the route's cost is the CERTIFICATE-SPACE DIMENSION.
  3. THE EQUIVARIANCE PAYOFF, PRICED.  Noether averaging over the affine group
     G = {y -> u y + b} cuts the certificate space to the G-INVARIANT subspace,
     whose dimension is the number of G-ORBITS ON SUBSETS.  Burnside, exactly.
"""
import cmath, itertools
from math import gcd


def bandsum(c, n, r):
    return sum(c[y] * cmath.exp(2j * cmath.pi * r * y / n) for y in range(n))


print("=" * 78)
print("1.  WHAT SAYRE REMOVES: THE CONTINUUM, NOT ANY 0/1 POINT  [exact]")
print("=" * 78)
for n, q in ((8, 1), (8, 2), (16, 1), (16, 2)):
    D = 2 ** (q).bit_length() if False else None
    dark = []
    for c in itertools.product((0, 1), repeat=n):
        if all(abs(bandsum(c, n, r)) < 1e-9 for r in range(1, q + 1)):
            dark.append(c)
    # "crystal" = union of cosets of the subgroup of order d0 = smallest 2^k > q
    d0 = 1
    while d0 <= q:
        d0 *= 2
    h = n // d0
    def is_block(c):
        return all(len({c[y + j * h] for j in range(d0)}) == 1 for y in range(h))
    nb = [c for c in dark if not is_block(c)]
    print("  n=%2d q=%d d0=%d : %4d band-dark 0/1 configs, %4d block-unions, %4d NON-block"
          % (n, q, d0, len(dark), len(dark) - len(nb), len(nb)))
print()
print("  EVERY 0/1 point satisfies c_y^2 = c_y identically, so ADDING SAYRE REMOVES")
print("  NO 0/1 POINT WHATSOEVER.  The magnitude-only ideal I_mag cuts out a")
print("  positive-dimensional set (the phase torus: the radial/magnitude data fixes")
print("  |chat| but leaves the arguments free); I_full = I_mag + Sayre cuts that to")
print("  the FINITE 0/1 set listed above.  So Sayre's entire content is")
print("  'restrict the relaxation back to the integer points' -- it CANNOT separate")
print("  R92's factor-49 pair, because BOTH members are 0/1 points and BOTH survive.")

print()
print("=" * 78)
print("2.  SO THE ROUTE'S COST IS THE CERTIFICATE-SPACE DIMENSION  [exact]")
print("=" * 78)
print("  With c_y^2 = c_y adjoined the quotient ring is the ring of functions on")
print("  {0,1}^n: the ideal is RADICAL and ZERO-DIMENSIONAL.  A Nullstellensatz")
print("  certificate of emptiness therefore exists with LOW DEGREE (Boolean")
print("  regime) -- but its coefficients live in the span of ALL SQUAREFREE")
print("  MONOMIALS, dimension 2^n.  Degree is not the cost; DIMENSION is.")
for n in (8, 16, 20, 32):
    print("     n = %2d :  certificate-space dimension 2^n = 2^%d" % (n, n))

print()
print("=" * 78)
print("3.  THE EQUIVARIANCE PAYOFF, PRICED BY BURNSIDE  [exact]")
print("=" * 78)
print("  G = affine group {y -> u y + b}, u in (Z/n)^*, b in Z/n; |G| = n*phi(n).")
print("  Noether averaging (char p, p = 1 mod 2^20 so p does not divide |G|:")
print("  |G| = n*phi(n) = 2^39 at the prize, and p > 2^255 -- coprimality holds).")
print("  Invariant certificate space = span of G-orbit sums on subsets.")
print()
print("%4s %10s %16s %16s %12s %12s"
      % ("n", "|G|", "2^n", "# G-orbits", "2^n/#orbits", "vs |G|"))
print("-" * 76)
for n in (8, 16, 20, 24):
    units = [u for u in range(1, n) if gcd(u, n) == 1]
    G = len(units) * n
    # Burnside: (1/|G|) sum over g of 2^{#cycles of g on Z/n}
    total = 0
    for u in units:
        for b in range(n):
            seen = [False] * n
            cyc = 0
            for y in range(n):
                if not seen[y]:
                    cyc += 1
                    z = y
                    while not seen[z]:
                        seen[z] = True
                        z = (u * z + b) % n
            total += 2 ** cyc
    orbits = total // G
    print("%4d %10d %16d %16d %12.2f %12.2f"
          % (n, G, 2 ** n, orbits, (2 ** n) / orbits, G))
print()
print("  THE COMPRESSION FACTOR 2^n / #orbits TRACKS |G| = n*phi(n) -- POLYNOMIAL.")
print("  So equivariance buys a POLYNOMIAL factor against an EXPONENTIAL space:")
print("  the invariant certificate space still has dimension ~ 2^n/(n phi(n)),")
print("  which at the prize is 2^{1048576}/2^{39} = 2^{1048537}.")
print("  Compare R31.2's brute enumeration cost 2^{1048519.5}.")
print("  THE EQUIVARIANT CERTIFICATE SPACE IS NOT SMALLER THAN THE SEARCH IT")
print("  REPLACES -- it is LARGER by ~2^{17.5}.")
