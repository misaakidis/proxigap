"""R76 (task #130) -- the four halves: verify or break the one-cause candidate.

Claims to check (DEEP "The four halves: the one-cause candidate"):
  (1) q/D = 1/2 is LITERALLY the l = log2 q shell occupancy;
  (2) t = n/2 - q exactly, so t/D = 64 - 1/2 = 63.5 -- and the provenance question:
      chain-instance identity or prize-coincidental?
  (3) R34's half-blocks and (4) the radical deficit 1 as the additive faces;
  (5) the FIFTH half (rate k/n = 1/2, self-duality): same cause or independent?
      Does the Schwarzschild identity q*log2 p = n force it?

Stdlib only; exact Fractions.
"""
from fractions import Fraction as F
import math

v, q, t, log2p = 20, 4096, 520192, 256
n = 1 << v
D = 1
while D <= q:
    D *= 2
B = n // D

print("=" * 78)
print("0.  the prize cell, and the Schwarzschild identity")
print("=" * 78)
print("  n = 2^%d = %d ; q = %d ; t = %d ; log2 p = %d ; D = d0(q) = %d ; B = n/D = %d"
      % (v, n, q, t, log2p, D, B))
print("  Schwarzschild / knife-edge:  q * log2 p = %d * %d = %d = n : %s"
      % (q, log2p, q * log2p, q * log2p == n))
print("  and it FORCES q to be a 2-power here: q = n/log2 p = 2^%d / 2^%d = 2^%d,"
      % (v, round(math.log2(log2p)), v - round(math.log2(log2p))))
print("  because both n and log2 p are 2-powers.  Hence d0(q) = 2q, which is the whole")
print("  of the 'half' in items 1, 3 and 4 below.")

print()
print("=" * 78)
print("1.  q/D = 1/2 IS the l = log2 q shell occupancy -- VERIFIED, and it is exactly")
print("    the statement that q is a 2-power")
print("=" * 78)
print("  d0(q) = 2q  <=>  q is a 2-power.  Checked:")
for qq in (4096, 4095, 4097, 2048, 3000, 1024):
    dd = 1
    while dd <= qq:
        dd *= 2
    print("     q = %5d : d0 = %5d , q/d0 = %-8s , 2q = %5d , d0 = 2q : %s"
          % (qq, dd, str(F(qq, dd)), 2 * qq, dd == 2 * qq))
print("  and the shell occupancy g_l = q/2^{l+1} at the deepest band shell")
print("  l = floor(log2 q) = %d is q/2^%d = q/D = %s -- LITERALLY the same ratio."
      % (int(math.log2(q)), int(math.log2(q)) + 1, F(q, D)))
print("  VERDICT: half 1 CONFIRMED, and it is conditional on q being a 2-power, not on")
print("  the prize.  Cause: d0 = 2q.")

print()
print("=" * 78)
print("3-4.  R34's half-block and the radical deficit -- VERIFIED as the additive face")
print("=" * 78)
print("  half-block size            D/2 = %d  = q : %s" % (D // 2, D // 2 == q))
print("  unconditional floor per side  q + 1 = %d   (|M d M'| >= 2q+2)" % (q + 1))
print("  deficit                    (2q + 2 - D)/2 = %d" % ((2 * q + 2 - D) // 2))
print("  ==> deficit = q + 1 - D/2, which is 1 EXACTLY when D = 2q.  So the orchestrator's")
print("  guess is CONFIRMED: the radical deficit is the ADDITIVE face of the same equality,")
print("  and the half-block size being q is its SIZE face.  Checked off the prize too:")
for qq in (1024, 3000, 4095):
    dd = 1
    while dd <= qq:
        dd *= 2
    print("     q = %5d : d0 = %5d , half-block = %5d , deficit = q+1-D/2 = %d"
          % (qq, dd, dd // 2, qq + 1 - dd // 2))
print("  (at q not a 2-power the deficit is NOT 1 -- so the '1' is exactly the 2-power")
print("   condition, seen additively.)")

print()
print("=" * 78)
print("2.  t = n/2 - q and the 63.5 -- CONFIRMED as arithmetic, BROKEN as a one-cause item")
print("=" * 78)
print("  t = %d ; n/2 - q = %d - %d = %d : %s" % (t, n // 2, q, n // 2 - q, t == n // 2 - q))
print("  t = 2^12 * 127 = %d ; v_2(t) = 12 = log2 q, and t/q = 127 is ODD." % (4096 * 127))
print("  t/D = %s = %s = 64 - 1/2 = (B-1)/2 = 127/2" % (F(t, D), float(F(t, D))))
print("  DECOMPOSITION, and this is the round's hinge:")
print("     t/D = n/(2D) - q/D = %d - %s" % (n // (2 * D), F(q, D)))
print("     the .5 comes from q/D = 1/2          -> the Schwarzschild half (d0 = 2q)")
print("     the 64  comes from n/(2D) = B/2      -> and B/2 = n/(4q) needs n/2, i.e. THE RATE")
print("  ==> half 2 does NOT reduce to d0 = 2q alone.  It needs a SECOND input, the n/2,")
print("  and section 5 identifies that input as the self-dual half.  THE FOUR HALVES ARE")
print("  3 + 1, NOT 4.")

print()
print("=" * 78)
print("5.  the FIFTH half: independent, and the challenge document settles it")
print("=" * 78)
print("  ePrint 2026/680, verbatim: 'the rate rho(C) := k/L is one of 1/2, 1/4, 1/8, 1/16'.")
print("  So the rate is a MENU CHOICE, not a forced identity -- the corpus's instance picks")
print("  rho = 1/2, which makes the capacity radius n(1-rho) = n/2 and hence t = n/2 - q.")
print("  Does the Schwarzschild identity force it?  q*log2 p = n involves q, p, n and NOT k.")
print("  ==> NO.  THE PRIZE IS DOUBLY TUNED:")
print("     (a) q * log2 p = n        -- forces q a 2-power, hence D = 2q, hence halves 1,3,4")
print("     (b) rho = k/n = 1/2       -- a CHOICE from a menu of four, giving the n/2 in half 2")
print("  and 63.5 is exactly where the two tunings MEET: 63.5 = n/(4q) - 1/2, the integer")
print("  part from (b) and the half from (a).")
print()
print("  FALSIFIABLE CONSEQUENCE.  At the other three menu rates the '.5' SURVIVES (it is")
print("  (a)) while the integer part TRACKS THE RATE (it is (b)).  With the observed radius")
print("  form t = n(1-rho) - q:")
for rho in (F(1, 2), F(1, 4), F(1, 8), F(1, 16)):
    tt = n * (1 - rho) - q
    print("     rho = %-5s : t = %8d , t/D = %-10s , v_2(t) = %s , D | t : %s"
          % (str(rho), tt, str(F(int(tt), D)), 12 if tt % 4096 == 0 else "?",
             int(tt) % D == 0))
print("  so the half-integrality of t/D -- and with it R71's empty pure branch (D not")
print("  dividing t) -- holds at EVERY menu rate, while 63.5 itself is rho-specific.")
print("  THE SPINE AUDIT'S PROTECTION IS THEREFORE RATE-INDEPENDENT: it comes from (a).")
