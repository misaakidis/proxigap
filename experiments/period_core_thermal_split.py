#!/usr/bin/env python3
"""Which DIRECTION of the connected period pQ_NP is thermal (cancelling) vs
aligned (coherent)?  Uses the clean slices from period_core_split.py:
  FIXED p=577, vary d  -> pure d-exponent
  FIXED d=24, vary p   -> pure p-exponent
and compares to the two black-hole predictions:
  fully THERMAL (sqrt of #terms):  |pQ| ~ d^2.5 p^3.5
  fully ALIGNED (#terms):          |pQ| ~ d^5   p^4
The measured global fit was d^4.47 p^2.70 (mixed critical band). The question:
is the p-direction (Frobenius/spectral, where C1 lives) thermal or aligned?
"""
import math

# (p, d, s, pQ_NP) transcribed from period_core_split.py run (commit 59c977c)
FIXED_P577 = [  # p=577 fixed, vary d
    (577, 8, 72, -4.4183e12),
    (577, 12, 48, -3.2417e12),
    (577, 16, 36, -1.0221e14),
    (577, 24, 24, -4.5246e14),
    (577, 32, 18, -1.0023e15),
    (577, 48, 12, -6.0963e15),
]
FIXED_D24 = [  # d=24 fixed, vary p
    (241, 24, 10, -3.5493e13),
    (337, 24, 14, -1.0048e14),
    (433, 24, 18, -1.3428e14),
    (577, 24, 24, -4.5246e14),
    (1009, 24, 42, -1.474e15),
    (2161, 24, 90, -3.4597e15),
    (4177, 24, 174, -1.9402e17),
]


def loglog_fit(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    pred = [a + b * x for x in xs]
    ss_res = sum((y - pp) ** 2 for y, pp in zip(ys, pred))
    ss_tot = sum((y - my) ** 2 for y in ys)
    r2 = 1 - ss_res / ss_tot if ss_tot else 1.0
    return b, r2


print("=" * 72)
print("DIRECTION-RESOLVED thermal/aligned test of the connected period pQ_NP")
print("=" * 72)
print("\npredictions:  THERMAL |pQ|~d^2.5 p^3.5   |   ALIGNED |pQ|~d^5 p^4")
print("(these are rough term-count scalings; the QUALITATIVE split is the point)\n")

# pure d-exponent at fixed p=577
xs = [math.log(d) for (_, d, _, _) in FIXED_P577]
ys = [math.log(abs(q)) for (_, _, _, q) in FIXED_P577]
bd, r2d = loglog_fit(xs, ys)
print(f"FIXED p=577, vary d:  pQ ~ d^{bd:.3f}   R^2={r2d:.4f}")
print("  ρ=s/√p runs 3.00→0.50 across this slice (crosses the critical band).")

# pure p-exponent at fixed d=24
xs = [math.log(p) for (p, _, _, _) in FIXED_D24]
ys = [math.log(abs(q)) for (_, _, _, q) in FIXED_D24]
bp, r2p = loglog_fit(xs, ys)
print(f"\nFIXED d=24,  vary p:  pQ ~ p^{bp:.3f}   R^2={r2p:.4f}")
print("  ρ runs 0.64→2.69 across this slice.")

print("\n" + "-" * 72)
print("READING")
print("-" * 72)
print(f"  d-direction exponent {bd:.2f}:  THERMAL={2.5}, ALIGNED={5.0}")
print(f"  p-direction exponent {bp:.2f}:  THERMAL={3.5}, ALIGNED={4.0}")
th_d = "aligned" if bd > 3.75 else "thermal" if bd < 3.0 else "mixed"
th_p = "aligned" if bp > 3.75 else "thermal" if bp < 3.25 else "mixed/thermal"
print(f"  => d-direction is {th_d.upper()}, p-direction is {th_p.upper()}.")
print("\nNOTE: these slices cross ρ, so the exponents are effective not asymptotic;")
print("the decisive qualitative fact is whether p-exponent < 3.5 (Frobenius phase")
print("cancellation present = C1-favorable) or ~4 (aligned = worst-case large).")
