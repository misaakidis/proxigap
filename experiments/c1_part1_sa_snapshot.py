#!/usr/bin/env python3
r"""Part I C1 snapshot — Exc(n;p)/n³ on critical windows (Conj:SA native).

Uses R3_excess from excess_measure_fit (exact key-counting).
For each v, sample primes p≡1 (mod n) in [n²,4n²]; report
  mean Exc, max Exc, Exc/n³, hit-rate, max/mean.
Links Soft dens≥6 work as a cousin only — this is the Part I object.
"""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from excess_measure_fit import R3_excess, isp  # noqa: E402
from excess_variance import primes_spread, describe  # noqa: E402


def main() -> None:
    # Small budgets for a fast rethink snapshot; full series = excess_variance.py
    budgets = {4: 40, 5: 40, 6: 40, 7: 30}
    print("=== Part I Conj:SA snapshot — Exc(n;p) at critical window ===")
    print("Exc = Rk3 − Dk3,  Dk3 = 6n³−9n²+4n,  target Exc ≤ C·n³")
    print(f"{'v':>2} {'n':>4} {'#p/av':>8} {'mean':>10} {'max':>10} "
          f"{'mean/n³':>9} {'max/n³':>8} {'relvar':>7} {'hit':>5} {'max/μ':>6}")
    for v in sorted(budgets):
        n = 1 << v
        t0 = time.time()
        ps, avail = primes_spread(n, budgets[v])
        vals = np.array([R3_excess(n, p) for p in ps], dtype=float)
        d = describe(vals, nboot=400)
        n3 = float(n) ** 3
        print(
            f"{v:2d} {n:4d} {f'{len(ps)}/{avail}':>8} {d['mean']:10.1f} {d['mx']:10.1f} "
            f"{d['mean']/n3:9.4f} {d['mx']/n3:8.4f} {d['relvar']:7.3f} "
            f"{d['hit']:5.2f} {d['mx']/d['mean'] if d['mean']>0 else float('nan'):6.2f} "
            f"({time.time()-t0:.0f}s)"
        )
        sys.stdout.flush()

    print("\nREAD: Conj:SA asks max Exc/n³ = O(1). Annealed mean/n³ → 0 (≍1/n).")
    print("Full variance series: experiments/excess_variance.py unbiased")
    print("Soft dens≥6 N̄/pois is a cousin certificate — see c1_rethink_self_averaging.md")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
