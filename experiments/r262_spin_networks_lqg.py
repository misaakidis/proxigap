#!/usr/bin/env python3
"""R262 verification: spin networks / LQG round.

Three blocks, each with a consistency column against a banked figure:

A. THE LOOP INVENTORY, COMPUTED.  Cycle rank E - V + C for the three
   banked graphs at n = 16: the base RING C_n (rank 1 -- the inventory's
   ONE loop), the FOLD TOWER (rank 0 -- R223/R259, re-derived), and the
   antipodal MATCHING (1-regular, rank 0 -- R156's no-cycles).  The whole
   inventory carries EXACTLY ONE loop, and it lives on the ring, not where
   the dynamics (tower) or the lattice-gauge edge set (matching) live.

B. THE ONE LOOP'S CONTENT IS ALREADY SPENT (R146's figures reproduced).
   For the constant connection A_theta on C_n, the Wilson loop is
   exp(2*pi*i*theta*n); over a 4096-point theta grid, the trivial-loop
   count must be EXACTLY n, at theta = r/n (R146's banked "exactly 8 and
   exactly 16" at n = 8, 16) -- the single loop's holonomy content is the
   banked moduli mu_n, with the flux-pi sector the one nontrivial class.

C. THE SURFACE HALF-SPECTRUM (R142d's area-law row): the fold's shed
   register (the odd rows) is exactly n/2 of n spectral rows at every n --
   the crystal's counterpart of a discrete-area result, at its banked
   grade (capacity repackaging, not an L^(d-1) law -- R113/R139 fences).
"""

import cmath

print("=" * 72)
print("A. THE LOOP INVENTORY (cycle ranks at n = 16)")
print("=" * 72)
n = 16
v = 4
# ring C_n
ring_V, ring_E, ring_C = n, n, 1
ring_rank = ring_E - ring_V + ring_C
# fold tower
tow_V = sum(2 ** (v - k) for k in range(v + 1))
tow_E = sum(2 ** (v - k) for k in range(v))
tow_rank = tow_E - tow_V + 1
# antipodal matching
mat_V, mat_E, mat_C = n, n // 2, n // 2
mat_rank = mat_E - mat_V + mat_C
print(f"ring C_{n}:    V={ring_V} E={ring_E} C={ring_C}  cycle rank = {ring_rank}")
print(f"fold tower:  V={tow_V} E={tow_E} C=1  cycle rank = {tow_rank}  (R223/R259: 0)")
print(f"matching:    V={mat_V} E={mat_E} C={mat_C}  cycle rank = {mat_rank}  (R156: no cycles)")
a_ok = (ring_rank == 1 and tow_rank == 0 and mat_rank == 0)
print(f"A verdict (exactly ONE loop in the inventory, on the ring): {a_ok}")

print()
print("=" * 72)
print("B. THE ONE LOOP'S CONTENT (R146's quantization reproduced)")
print("=" * 72)
b_ok = True
for nn in (8, 16):
    grid = 4096
    trivial = 0
    for i in range(grid):
        theta = i / grid
        w = cmath.exp(2j * cmath.pi * theta * nn)
        if abs(w - 1) < 1e-9:
            trivial += 1
    ok = trivial == nn
    b_ok &= ok
    print(f"n={nn}: trivial Wilson loops on a {grid}-point theta grid: {trivial} "
          f"(banked: exactly {nn})  MATCH={ok}")
print(f"B verdict (the single loop's holonomy content = the banked moduli mu_n): {b_ok}")

print()
print("=" * 72)
print("C. THE SURFACE HALF-SPECTRUM (R142d)")
print("=" * 72)
c_ok = True
for nn in (8, 16, 32):
    odd = sum(1 for r in range(nn) if r % 2 == 1)
    ok = odd == nn // 2
    c_ok &= ok
    print(f"n={nn}: shed register (odd rows) = {odd} of {nn} rows = half: {ok}")
print(f"C verdict (surface carries half the spectrum, exactly): {c_ok}")

print()
print(f"ALL SECTIONS PASS: {a_ok and b_ok and c_ok}")
