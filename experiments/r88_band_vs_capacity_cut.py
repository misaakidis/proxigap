#!/usr/bin/env python3
"""r88_band_vs_capacity_cut.py -- R88 PART 1.

Adjudicates the deployment observation "for STARKs there is no problem if we
simply use capacity up to the band (the last orbit)".

FOUR radii on one axis, all written as capacity MINUS a backoff `g` (so the
radius is `delta = 1 - rho - g`, and per-query soundness is `-log2(rho + g)`):

  g = gamma_J   = sqrt(rho) - rho              JOHNSON.  Unconditional [THM].
                                               (1 - rho - gamma_J = 1 - sqrt(rho))
  g = gamma_*   = (1 + log2 n) / (2 log2 p)    COVERED STRIP (norm-per-rung THM,
                                               fri_deployment_benchmark.md).
                                               [THM] for scalar / near-codeword /
                                               low-degree lines; OPEN (Conj:SA)
                                               for FRI fold lines.
  g = gamma_band = q/n, q = n / log2 p         THE BAND EDGE = the last orbit.
                                               This is the PRIZE radius:
                                               t = n/2 - q, t/n = 1 - rho - q/n
                                               at rho = 1/2.  Reaching it is
                                               exactly `harith` (Lambda < 2^128).
  g = 0                                        CAPACITY.  The deployed conjecture.

Everything below is exact rational except the final log2 conversions.
Pure stdlib.  Run: python3 experiments/r88_band_vs_capacity_cut.py
"""

from fractions import Fraction as F
from math import log2, sqrt

# ---------------------------------------------------------------------------
# 0. the prize cell: verify the band edge IS the prize radius, exactly
# ---------------------------------------------------------------------------

n = 2 ** 20
q = 4096
t = 520192
log2p = 256

print("=" * 78)
print("0. THE PRIZE CELL IS A CAPACITY-MINUS-BAND RADIUS  [exact]")
print("=" * 78)
print("  n = %d, q = %d, t = %d, log2 p = %d" % (n, q, t, log2p))
print("  knife-edge  q * log2 p == n            : %s   (%d vs %d)"
      % (q * log2p == n, q * log2p, n))
print("  t == n/2 - q                           : %s   (%d vs %d)"
      % (t == n // 2 - q, t, n // 2 - q))
print("  t/n = 1 - rho - q/n at rho = 1/2       : %s" % (F(t, n) == F(1, 2) - F(q, n)))
print("  t/n                                    = %s = %.6f" % (F(t, n), t / n))
print("  gamma_band = q/n                       = %s = %.6f" % (F(q, n), q / n))
print("  gamma_band = 1/log2 p (from knife-edge) : %s" % (F(q, n) == F(1, log2p)))

# ---------------------------------------------------------------------------
# 1. the exact ratio gamma_* / gamma_band
# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("1. gamma_* / gamma_band = (1 + log2 n)/2  EXACTLY, at any p on the")
print("   knife-edge q log2 p = n   [exact, p-independent]")
print("=" * 78)
for ln in (16, 20, 24):
    for lp in (31, 61, 62, 64, 128, 256):
        g_star = F(1 + ln, 2 * lp)
        g_band = F(1, lp)
        assert g_star / g_band == F(1 + ln, 2)
    print("   log2 n = %2d  ->  gamma_*/gamma_band = (1+%d)/2 = %s   (all p checked)"
          % (ln, ln, F(1 + ln, 2)))

# ---------------------------------------------------------------------------
# 2. the four-radius ladder at deployed cells
# ---------------------------------------------------------------------------


def bpq(rho, g):
    """bits per FRI query at backoff g: -log2(rho + g)."""
    return -log2(rho + g)


CELLS = [
    # label, rho, log2 n, log2 p (base, effective), s queries, zeta grinding
    ("ethSTARK  p=2^61+20*2^32+1", F(1, 4), 20, 61.0, 41, 20),
    ("Plonky3 Goldilocks        ", F(1, 2), 20, 64.0, 100, 16),
    ("Stone/Cairo Goldilocks    ", F(1, 16), 20, 64.0, 24, 24),
    ("Plonky3 KoalaBear (bench) ", F(1, 2), 20, 31.0, 100, 16),
    ("Stwo M31-circle (f=2)     ", F(1, 2), 20, 62.0, 70, 26),
    ("PRIZE CELL (log2 p = 256) ", F(1, 2), 20, 256.0, 100, 0),
]

print()
print("=" * 78)
print("2. THE FOUR-RADIUS LADDER  (backoff g; radius = 1-rho-g; bits/query")
print("   = -log2(rho+g)).  'daylight' = band edge minus covered-strip edge.")
print("=" * 78)
hdr = ("%-28s %6s | %8s %8s %8s | %7s %7s %7s %7s"
       % ("cell", "rho", "g_J", "g_*", "g_band", "John", "strip", "band", "cap"))
print(hdr)
print("-" * len(hdr))

rows = []
for label, rho, ln, lp, s, zeta in CELLS:
    r = float(rho)
    g_J = sqrt(r) - r
    g_star = (1.0 + ln) / (2.0 * lp)
    g_band = 1.0 / lp
    b_J = bpq(r, g_J)
    b_star = bpq(r, g_star)
    b_band = bpq(r, g_band)
    b_cap = bpq(r, 0.0)
    strip_nonempty = g_star < g_J
    rows.append((label, rho, ln, lp, s, zeta, g_J, g_star, g_band,
                 b_J, b_star, b_band, b_cap, strip_nonempty))
    print("%-28s %6s | %8.5f %8.5f %8.5f | %7.4f %7.4f %7.4f %7.4f"
          % (label, str(rho), g_J, g_star, g_band, b_J, b_star, b_band, b_cap))

print()
print("  (bits/query must be MONOTONE: John <= strip <= band <= cap; a strip")
print("   entry ABOVE the band entry would mean gamma_* < gamma_band, i.e. the")
print("   proved strip already reaches past the band -- checked below.)")
for row in rows:
    label, rho, ln, lp, s, zeta = row[:6]
    g_J, g_star, g_band = row[6:9]
    b_J, b_star, b_band, b_cap = row[9:13]
    assert b_J <= b_star + 1e-12 or not (g_star < g_J), label
    assert g_band < g_star, label  # the band is ALWAYS strictly inside the strip
print("  ALL CELLS: gamma_band < gamma_*  -- the band edge is strictly CLOSER")
print("  to capacity than the covered-strip edge, at every cell.  [exact: the")
print("  ratio is (1+log2 n)/2 > 1 whenever n > 2.]")

# ---------------------------------------------------------------------------
# 3. the daylight, priced in bits at deployed query counts
# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("3. THE DAYLIGHT, PRICED  (query-phase bits = s * bits/query + zeta)")
print("=" * 78)
hdr2 = ("%-28s %4s %4s | %8s %8s %8s %8s | %9s %9s"
        % ("cell", "s", "zeta", "Johnson", "strip", "band", "capacity",
           "DAYLIGHT", "overdraft"))
print(hdr2)
print("-" * len(hdr2))
for row in rows:
    label, rho, ln, lp, s, zeta = row[:6]
    g_J, g_star, g_band = row[6:9]
    b_J, b_star, b_band, b_cap = row[9:13]
    strip_nonempty = row[13]
    B_J = s * b_J + zeta
    B_star = (s * b_star + zeta) if strip_nonempty else B_J
    B_band = s * b_band + zeta
    B_cap = s * b_cap + zeta
    daylight = B_band - B_star          # what harith buys
    overdraft = B_cap - B_band          # what stays conjectural AFTER harith
    print("%-28s %4d %4d | %8.2f %8.2f %8.2f %8.2f | %9.2f %9.2f%s"
          % (label, s, zeta, B_J, B_star, B_band, B_cap, daylight, overdraft,
             "" if strip_nonempty else "   (strip EMPTY: strip:=Johnson)"))

print()
print("  DAYLIGHT   = band-edge bits  -  best currently-proved bits")
print("             = exactly what `harith` (Lambda < 2^128 at t = n/2 - q) buys.")
print("  OVERDRAFT  = capacity bits   -  band-edge bits")
print("             = what the deployed conjecture still asks for even AFTER harith.")

# ---------------------------------------------------------------------------
# 4. the ratio: is harith's practical content 'only the overdraft'?
# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("4. VERDICT ARITHMETIC: daylight / overdraft")
print("=" * 78)
for row in rows:
    label, rho, ln, lp, s, zeta = row[:6]
    g_J, g_star, g_band = row[6:9]
    b_J, b_star, b_band, b_cap = row[9:13]
    strip_nonempty = row[13]
    b_best = b_star if strip_nonempty else b_J
    daylight = s * (b_band - b_best)
    overdraft = s * (b_cap - b_band)
    ratio = daylight / overdraft if overdraft > 0 else float("inf")
    print("%-28s daylight %7.2f b   overdraft %6.2f b   ratio %6.2fx"
          % (label, daylight, overdraft, ratio))

# ---------------------------------------------------------------------------
# 5. cross-check against the corpus's banked numbers
# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("5. CROSS-CHECKS against banked numbers")
print("=" * 78)
# stark_improvements_measured.md sec 1, Plonky3 Goldilocks s=100 zeta=16 rho=1/2
b = 16 + 100 * bpq(0.5, 0.0)
print("  Plonky3 Goldilocks capacity  16 + 100*1.0        = %.1f  (banked 116.0)" % b)
b = 16 + 100 * bpq(0.5, sqrt(0.5) - 0.5)
print("  Plonky3 Goldilocks Johnson   16 + 100*0.5        = %.1f  (banked  66.0)" % b)
b = 16 + 100 * bpq(0.5, 21.0 / 128.0)
print("  Plonky3 Goldilocks strip     16 + 100*%.4f    = %.1f  (banked  75.1)"
      % (bpq(0.5, 21.0 / 128.0), b))
# ethSTARK conj s=41 zeta=20 rho=1/4
print("  ethSTARK conj capacity       20 + 41*2.0         = %.1f  (banked 102.0)"
      % (20 + 41 * bpq(0.25, 0.0)))
print("  ethSTARK conj Johnson        20 + 41*1.0         = %.1f  (banked  61.0)"
      % (20 + 41 * bpq(0.25, sqrt(0.25) - 0.25)))
# 31-bit emptiness
g_star31 = 21.0 / 62.0
print("  KoalaBear gamma_* = 21/62 = %.5f  vs  max_rho gamma_J = 0.25"
      % g_star31)
print("  31-bit strip empty at EVERY rho: %s"
      % all((21.0 / 62.0) >= (sqrt(r) - r) for r in
            (1.0 / 2, 1.0 / 4, 1.0 / 8, 1.0 / 16)))
# Plonky3 CapacityBound eta = rho/20 vs the band
print()
print("  Plonky3 SecurityAssumption::CapacityBound ships  delta = 1 - rho - eta,")
print("  eta = rho/20.  That is EXACTLY the shape 'capacity up to a band'.")
for r in (0.5, 0.25, 0.125, 0.0625):
    eta = r / 20.0
    print("    rho=%-7s eta=rho/20=%.6f   gamma_band(p=2^64)=%.6f   eta/gamma_band=%6.2fx"
          % (r, eta, 1.0 / 64, eta / (1.0 / 64)))
print()
print("  -> the DEPLOYED backoff eta = rho/20 is the parameter that plays the")
print("     role of 'the band'; at Goldilocks it is 1.6x (rho=1/2) to 0.2x")
print("     (rho=1/16) the harith band width q/n = 1/log2 p.")

# ---------------------------------------------------------------------------
# 6. TWO SHARP CONSEQUENCES
# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("6a. THE DEPLOYED BACKOFF eta = rho/20 IS BELOW THE BAND AT LOW RATE")
print("=" * 78)
print("  eta = rho/20 >= gamma_band = 1/log2 p   <=>   rho >= 20/log2 p")
for lp in (31.0, 61.0, 62.0, 64.0, 256.0):
    print("    log2 p = %5.0f  ->  crossover rho = 20/log2p = %.4f ; deployed rates"
          " clearing it: %s"
          % (lp, 20.0 / lp,
             [str(F(1, k)) for k in (2, 4, 8, 16) if 1.0 / k >= 20.0 / lp] or "NONE"))
print("  -> the deployed backoff SHRINKS with rho while the band width q/n =")
print("     1/log2 p is RATE-INDEPENDENT, so at rho <= 1/4 (Goldilocks) the")
print("     shipped CapacityBound sits STRICTLY INSIDE the band edge: harith")
print("     would not license it even if proved.")

print()
print("=" * 78)
print("6b. AT KOALABEAR THE BAND EDGE IS ABOVE #125's PROVEN CEILING")
print("=" * 78)
rho_k, s_k, z_k = 0.5, 100, 16
delta_ceil = 0.4375                 # #125: no list bound at budget 2^-116 |F| above this
g_ceil = 1.0 - rho_k - delta_ceil
print("  #125 ceiling radius delta = %.4f  ->  backoff g_ceil = %.6f" % (delta_ceil, g_ceil))
print("  ceiling bits = %d + %d * -log2(%.4f) = %.2f   (#125 banked 99.01)"
      % (z_k, s_k, rho_k + g_ceil, z_k + s_k * bpq(rho_k, g_ceil)))
print("  gamma_band(KoalaBear) = 1/31 = %.6f  <  g_ceil = %.6f : %s"
      % (1.0 / 31, g_ceil, (1.0 / 31) < g_ceil))
print("  band-edge bits = %.2f  >  ceiling %.2f  by %.2f bits"
      % (z_k + s_k * bpq(rho_k, 1.0 / 31), z_k + s_k * bpq(rho_k, g_ceil),
         s_k * (bpq(rho_k, 1.0 / 31) - bpq(rho_k, g_ceil))))
print("  -> at 31-bit bases the band edge is UNREACHABLE by any list-based")
print("     argument; harith does not rescue KoalaBear.  The covered strip is")
print("     empty there too.  The band cut is a LARGE-FIELD statement.")
