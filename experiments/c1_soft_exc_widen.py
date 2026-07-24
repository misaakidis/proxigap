#!/usr/bin/env python3
r"""Widen Soft Exc uniqueness to ops≤5e8; probe why (24,73) is special.

1. cool_k census at ops_max=5e8 (certificate band).
2. Among index∈{2,3}, compare cool_k vs min dens≥6 m.
3. Structural probes for (24,73): |μ_n|=24, index=3, p=73 —
   π₁ moments, support of large |π₁|, dual-orbit count.
"""
from __future__ import annotations

import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import p_max_for_dens, primes_upto, mu_n
from c1_gauss_e4_pi1 import E4_pi1_power, pi1_field, pi1_stats
from c1_soft_arith_close import cool_k_of


def eligible_np(ops_max: float, dens_min: float = 6.0):
    out = []
    for n in range(12, 33, 2):
        for m in range(max(1, n // 4), n // 2 + 1):
            C = math.comb(n, m)
            if C < 100:
                continue
            for p in primes_upto(p_max_for_dens(C, dens_min)):
                if p <= n or (p - 1) % n:
                    continue
                dens = (C / (p * p)) / (2 * math.log(p))
                if dens < dens_min - 0.5:
                    continue
                if n * m * p * p > ops_max:
                    continue
                out.append((n, m, p, dens))
    g = defaultdict(list)
    for n, m, p, dens in out:
        g[(n, p)].append((m, dens))
    return g


def min_dens6_m(ms: list[tuple[int, float]], dens_min: float = 6.0) -> int | None:
    good = [m for m, d in ms if d >= dens_min - 1e-12]
    return min(good) if good else None


def main() -> None:
    # Skip ops=2e9 (too many large-p pairs); cert band is 5e8.
    for ops in (2e8, 5e8):
        g = eligible_np(ops)
        soft_cand = []
        hot8 = []
        for (n, p), ms in g.items():
            ck, _ = cool_k_of(p, n)
            m6 = min_dens6_m(ms)
            below = [m for m, d in ms if d >= 5.5 and m < ck]
            if ck >= 8:
                hot8.append((n, p, ck, (p - 1) // n, m6, below))
            for m, d in ms:
                if d >= 5.5 and m < ck:
                    soft_cand.append((n, m, p, d, ck, (p - 1) // n))
        print(f"=== ops≤{ops:.0e}: {len(g)} (n,p); soft-cand={len(soft_cand)}; cool_k≥8={len(hot8)} ===")
        for t in soft_cand:
            print(f"  SOFT-shaped {t}")
        if not soft_cand:
            print("  (none)")
        nonempty = [h for h in hot8 if h[5]]
        print(f"  cool_k≥8 with below≠∅: {len(nonempty)}")
        for h in sorted(nonempty, key=lambda z: (z[0], z[1])):
            print(f"    ({h[0]},{h[1]}) ck={h[2]} idx={h[3]} m6min={h[4]} below={h[5]}")

    print("\n=== index 2/3 danger class (ops≤5e8): cool_k vs m6min ===")
    g = eligible_np(5e8)
    danger = []
    for (n, p), ms in sorted(g.items()):
        idx = (p - 1) // n
        if idx not in (2, 3):
            continue
        ck, curve = cool_k_of(p, n)
        m6 = min_dens6_m(ms)
        gap = (ck - m6) if m6 is not None else None
        danger.append(dict(n=n, p=p, idx=idx, cool_k=ck, m6=m6, gap=gap,
                           W7=curve.get(7, float("nan")), W8=curve.get(8, float("nan"))))
    print(f"{'(n,p)':12} {'idx':>3} {'ck':>3} {'m6':>3} {'gap':>4} {'W7':>6} {'W8':>6}")
    for r in sorted(danger, key=lambda z: -(z["gap"] or -99)):
        print(
            f"({r['n']},{r['p']})".ljust(12),
            f"{r['idx']:3} {r['cool_k']:3} {str(r['m6']):>3} "
            f"{str(r['gap']):>4} {r['W7']:6.2f} {r['W8']:6.2f}"
        )

    print("\n=== (24,73) vs other idx=3 structural ===")
    for n, p, tag in [(24, 73, "SOFT_np"), (22, 67, "idx3"), (26, 79, "idx3"),
                      (32, 97, "idx3"), (20, 61, "idx3"), (24, 97, "idx4")]:
        if (p - 1) % n:
            continue
        p1 = pi1_field(p, n)
        st = pi1_stats(p1, p)
        ck, curve = cool_k_of(p, n)
        # fraction of M with |π1| > c√p
        M = np.ones_like(p1, dtype=bool)
        M[0, :] = False
        M[:, 0] = False
        z = np.abs(p1[M]) / math.sqrt(p)
        print(
            f"  {tag:8} ({n},{p}) idx={(p-1)//n} ck={ck} "
            f"zmean={st['mean']:.3f} zmax={st['max']:.3f} "
            f"frac>0.8={np.mean(z>0.8):.3f} W6={curve.get(6,float('nan')):.2f} "
            f"W7={curve.get(7,float('nan')):.2f}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
