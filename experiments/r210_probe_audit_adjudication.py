#!/usr/bin/env python3
"""R210 -- adjudicating the syndrome-probe audit (instrument at 0355dad).

The builder shipped a BOTH-HALVES verdict.  Adjudication re-derives the
arithmetic that ties the two halves together, since the whole verdict turns
on the ratio between what the filter catches and what it costs to defeat.
"""

print("=" * 74)
print("R210 -- INDEPENDENT RE-DERIVATION OF THE AUDIT'S ARITHMETIC")
print("=" * 74)

# tower: log n = 16, rate 1/8, s = 32, 8 syndrome entries per layer
LOGN, ENTRIES, SEEDS = 16, 8, 32
sizes = [1 << k for k in range(LOGN, 2, -1)]
print(f"\n  layer sizes (m):        {sizes}")
print(f"  layer count:            {len(sizes)}   (builder: 14/14 Rust/Python)")
tot = sum(sizes)
print(f"  committed values total: {tot}   (builder: 131 064)  -> "
      f"{tot == 131064}")

PROBES, VIOL_SPLICE = 111, 256
print(f"\n  probes (banked):        {PROBES}")
print(f"  probes x seeds:         {PROBES * SEEDS}   (builder: 3552)  -> "
      f"{PROBES * SEEDS == 3552}")
print(f"  one layer's probes x seeds: {ENTRIES * SEEDS} "
      f"(builder: 256)  -> {ENTRIES * SEEDS == VIOL_SPLICE}")
print(f"  splice violation fraction:  {VIOL_SPLICE/(PROBES*SEEDS):.4f}   "
      f"(builder: 0.0721)")
print(f"  evade patch fraction:       {100*PROBES/tot:.4f}%   "
      f"(builder: 0.0847%)")

print(f"""
  THE TWO HALVES, AND WHY THEY MUST TRAVEL TOGETHER.

  DETECTION SIDE.  A splice at layer L violates EXACTLY the {ENTRIES} probes
  that layer commits -- {VIOL_SPLICE}/{PROBES*SEEDS} = 0.0721 of the probe set, ALL of it at
  one layer.  That is F4's mechanism sentence and it is what gives the
  LOCALIZATION: the first violated layer IS the spliced layer, every seed.
  The query phase returns ONE BIT for the whole tower.

  COST SIDE.  The same {PROBES} numbers are {PROBES} linear conditions, {ENTRIES} per
  layer, solvable by an {ENTRIES}x{ENTRIES} Vandermonde system on freely chosen
  positions.  Patching {PROBES} of {tot} committed values = {100*PROBES/tot:.4f}% of the
  tower drives the audit to 0/{PROBES*SEEDS}.

  SO THE SAME NUMBER {PROBES} IS THE FILTER'S REACH AND ITS PRICE, and that
  identity is the verdict: a test defined by {PROBES} forced equalities costs
  an adversary exactly {PROBES} degrees of freedom to satisfy.  A FILTER WHOSE
  DEFEAT COSTS EXACTLY WHAT THE FILTER MEASURES IS NOT A SOUNDNESS
  IMPROVEMENT -- it is a sanity check.  The builder's verdict is correct
  and its two halves are not independent findings; they are one arithmetic
  fact read twice.
""")
