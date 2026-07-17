"""Gas-aware Cond at (32,5,1): predict-then-run on accident-light p.

Model [CONJ] after n=32 blind fail (verify_linkA_n32_sectors.py):
  At g=1, n=32, fiber maxima are NOT p-independent condensate.
  Working decomposition:
      Λ_max(p) ≈ Even(p) + Gas(p),
      Even(p) = O(C(16,3)) ∈ [400,500] empirically,
      Gas(p)  ≈ θ(p) · C(32,6)/p    with θ≈1 on "clean" primes,
                θ≈0.82 on the p=97 outlier.

Prior [FACT-C]:
  p=97:  max=7636, ann=9342, θ=0.82, Even~404..464
  p=193: max=4616, ann=4695, θ=0.98, Even~440..476

Literature pointer: Jo ePrint 2026/1432 gives MCA beyond Johnson by O(1/n)
with poly(K)/q gas-scale errors — same 1/q bookkeeping as annealed Gas here;
KKH 2026/782 is the condensate ceiling near capacity (different regime).

PREDICTION (written before run) for p=353 (≡1 mod 32, v2=5, T-B
accident-free archetype at n=16 — NOT the p=97 outlier):
  ann = C(32,6)/353 ≈ 2567
  max ∈ [0.90·ann, 1.08·ann] = [2310, 2772]   (clean-gas law, θ≈1)
  Even ∈ [380, 500]
  Fail: max > 4500 (97-like elevation) or max < 1800 or Even > 600.

NW=3, seed=7, fiber words r=f∘x^8.
"""
from __future__ import annotations

from math import comb
import time

import numpy as np

from verify_linkA_n32_sectors import dissect, is_even_codeword
from verify_linkA_recursion import v2


def main():
    n, m, g = 32, 5, 1
    a = m + g
    ann_fn = lambda p: comb(n, a) / p

    print("=== Gas-aware Cond blind @ p=353 ===\n", flush=True)
    print("MODEL: Λ_max ≈ Even + θ·C(32,6)/p; clean θ≈1; p=97 θ≈0.82\n",
          flush=True)

    # Record priors
    for p, mx, ev in ((97, 7636, 440), (193, 4616, 460)):
        ann = ann_fn(p)
        print(f"  prior p={p}: max={mx} ann={ann:.0f} θ={mx/ann:.3f} "
              f"Even~{ev}", flush=True)

    p = 353
    assert (p - 1) % 32 == 0
    ann = ann_fn(p)
    lo, hi = 0.90 * ann, 1.08 * ann
    print(f"\nPREDICTION p={p} (v2={v2(p-1)}):", flush=True)
    print(f"  ann={ann:.1f}; max ∈ [{lo:.0f}, {hi:.0f}]; Even ∈ [380,500]",
          flush=True)
    print("  Running NW=3...\n", flush=True)

    st = dissect(p, n, m, g, nw=3, seed=7)
    lams = [r["lam"] for r in st["rows"]]
    evens = [r["even"] for r in st["rows"]]
    nons = [r["non_even"] for r in st["rows"]]
    mx = max(lams)
    theta = mx / ann

    print(f"[FACT-C] p={p}: Λ={lams} max={mx} Even={evens} nonE={nons} "
          f"({st['sec']:.0f}s)", flush=True)
    print(f"[FACT-C] θ=max/ann={theta:.3f}", flush=True)
    for i, row in enumerate(st["rows"]):
        print(f"  word{i}: top_Z={row['profiles'].most_common(3)}", flush=True)

    ok_max = lo <= mx <= hi
    ok_even = all(380 <= e <= 500 for e in evens)
    print("\n=== VERDICT ===", flush=True)
    if ok_max and ok_even:
        print(f"  PASS: max={mx} in [{lo:.0f},{hi:.0f}]; Even OK — "
              f"clean-gas law holds at p=353.", flush=True)
        return 0
    reasons = []
    if not ok_max:
        reasons.append(f"max={mx} outside [{lo:.0f},{hi:.0f}]")
    if not ok_even:
        reasons.append(f"Even={evens} outside [380,500]")
    print(f"  FAIL: {'; '.join(reasons)} — HEADLINE", flush=True)
    # Classify failure mode
    if mx > 4500:
        print("  mode: 97-like condensate elevation despite accident-free "
              "n=16 reputation", flush=True)
    elif mx < 1800:
        print("  mode: below-gas suppression", flush=True)
    else:
        print("  mode: mild deviation from θ≈1 band", flush=True)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
