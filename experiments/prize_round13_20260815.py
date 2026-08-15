#!/usr/bin/env python3
r"""ROUND 13 (deep reasoning) VERIFICATION: the line-list reduction and
the max-vs-mean detachment diagnostic across the radius sweep.

The safe half reduces (this round) to the LINE-LIST bound:
    B(f1,f2) <= #{codewords c : c is t-close to the affine line
                 L = {f1 + gamma f2}}  --  minus the mutual ones.
We test, at n = 16 across k and the full radius sweep t:

  M1 (codeword-distinctness): distinct bad slopes carry distinct caught
     codewords (so B <= line-list), except on degenerate f2.
  M2 (the detachment curve): E[B], max B over a large adversarial search
     (random + long hill-climb + annealing + structured seeds), and the
     ratio max/mean, as t crosses Johnson / GV / capacity. THE question:
     does max B stay within a bounded factor of the mean at GV, or does
     it detach (which would mean delta* != GV) -- measured per rate.
  M3 (the non-mutuality gap): line-list count vs B -- how much does the
     C^{=2} refinement remove? (the mechanism, if any, that saves the
     bound where raw list-decoding beyond Johnson does not).
"""
import math
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from prize_overnight_20260814 import (Q, mk_domain, line_scan, arr_pow,
                                      fam_random, fam_planted,
                                      fam_halfcircle, fam_descended)

T0 = time.time()


def hq(delta, q):
    if delta <= 0:
        return 0.0
    if delta >= 1:
        return math.log(q - 1, q)
    return (delta * math.log(q - 1, q) - delta * math.log(delta, q)
            - (1 - delta) * math.log(1 - delta, q))


def gv_frac(rho, q):
    # largest delta with H_q(delta) <= 1 - rho
    lo, hi = 0.0, 1 - 1.0 / q
    for _ in range(60):
        mid = (lo + hi) / 2
        if hq(mid, q) <= 1 - rho:
            lo = mid
        else:
            hi = mid
    return lo


def line_list_and_B(f1, f2, dom, k, s, want_codewords=False):
    """B (pages) and the distinct caught codewords, via the syndrome
    engine returning one witness per page."""
    pages, spine, wit = line_scan(f1, f2, dom, k, s, want_wit=True)
    if not want_codewords:
        return len(pages), spine, None
    n = len(dom)
    cws = set()
    for g, S in wit.items():
        val = (f1 + g * f2) % Q
        x1, x2 = S[0], S[1]
        den = (int(dom[x1]) - int(dom[x2])) % Q
        c1 = (int(val[x1]) - int(val[x2])) * pow(den, Q - 2, Q) % Q
        c0 = (int(val[x1]) - c1 * int(dom[x1])) % Q
        # canonical codeword key: full evaluation on domain (k=2 form)
        cws.add(tuple(int((c0 + c1 * int(x)) % Q) for x in dom))
    return len(pages), spine, cws


def adversarial_max(rng, n, k, s, dom, budget_lines=4000, hc_steps=400):
    best = 0
    # random ensemble
    for _ in range(budget_lines):
        f1, f2 = fam_random(rng, n)
        b, _, _ = line_list_and_B(f1, f2, dom, k, s)
        best = max(best, b)
    # structured seeds
    t = n - k - s
    seeds = [fam_planted(rng, n, t), fam_halfcircle(rng, n, k, dom)]
    for h in (4, 8, 16):
        r = fam_descended(rng, n, k, h, dom)
        if r is not None:
            seeds.append(r)
    for sd in seeds:
        b, _, _ = line_list_and_B(*sd, dom, k, s)
        best = max(best, b)
    # hill-climb + light annealing from best structured seed
    f1, f2 = seeds[0]
    cur, _, _ = line_list_and_B(f1, f2, dom, k, s)
    T = 3.0
    for step in range(hc_steps):
        g1, g2 = f1.copy(), f2.copy()
        for _ in range(1 + int(rng.integers(0, 2))):
            (g1 if rng.integers(0, 2) else g2)[int(rng.integers(0, n))] \
                = int(rng.integers(0, Q))
        b, _, _ = line_list_and_B(g1, g2, dom, k, s)
        if b >= cur or rng.random() < math.exp((b - cur) / max(T, 1e-3)):
            f1, f2, cur = g1, g2, b
            best = max(best, cur)
        T *= 0.997
    return best


def main():
    n = 16
    dom = mk_domain(Q, n)
    print(f"n={n} q={Q}.  Radius markers per rate (fractions of n):")
    print("  rate  k   Johnson=1-sqrt(rho)  GV   capacity=1-rho"
          "   t_John t_GV t_cap")
    rate_k = [(2, "1/8"), (4, "1/4"), (8, "1/2"), (12, "3/4")]
    markers = {}
    for k, lbl in rate_k:
        rho = k / n
        J = 1 - math.sqrt(rho)
        gv = gv_frac(rho, Q)
        cap = 1 - rho
        markers[k] = (J, gv, cap)
        print(f"  {lbl:>4} {k:2d}   {J:.3f}              {gv:.3f}"
              f" {cap:.3f}      {round(J*n):3d}   {round(gv*n):3d}"
              f"  {round(cap*n):3d}")

    print("\nM1  codeword-distinctness (B == # distinct caught"
          " codewords?)")
    rng = np.random.default_rng(13)
    for k in (2, 4):
        for s in (2, 3):
            t = n - k - s
            f1, f2 = fam_descended(rng, n, k, 8, dom) or fam_random(rng, n)
            b, spine, cws = line_list_and_B(f1, f2, dom, k, s,
                                            want_codewords=True)
            print(f"    k={k} s={s} t={t}: B={b}  distinct codewords="
                  f"{len(cws) if cws else 0}  equal:"
                  f" {b == (len(cws) if cws else 0)}")

    print("\nM2  detachment curve: E[B], maxB, max/mean vs radius"
          " (t rising = radius rising)")
    print("    marks: [J]ohnson [G]V [C]apacity boundary crossed")
    for k, lbl in rate_k:
        J, gv, cap = markers[k]
        print(f"  --- rate {lbl} (k={k}): "
              f"J~t{round(J*n)} G~t{round(gv*n)} C~t{round(cap*n)} ---")
        for s in range(1, min(7, n - k)):
            t = n - k - s
            if t < 1:
                continue
            frac = t / n
            mu = math.comb(n, t) / Q ** s
            rng = np.random.default_rng(1000 * k + s)
            Bs = []
            for _ in range(1500):
                f1, f2 = fam_random(rng, n)
                b, _, _ = line_list_and_B(f1, f2, dom, k, s)
                Bs.append(b)
            mean = float(np.mean(Bs)) if Bs else 0.0
            mx = adversarial_max(rng, n, k, s, dom,
                                 budget_lines=1500, hc_steps=300)
            zone = ("C" if frac > cap else "G" if frac > gv
                    else "J" if frac > J else ".")
            ratio = mx / mean if mean > 1e-9 else float('inf')
            floor = Q * (1 - math.exp(-mu))
            print(f"    s={s} t={t} d={frac:.3f}[{zone}]"
                  f"  mu={mu:.2e} floor={floor:6.2f}"
                  f"  E[B]={mean:6.2f}  maxB={mx:3d}"
                  f"  max/mean={ratio:6.1f}")

    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
