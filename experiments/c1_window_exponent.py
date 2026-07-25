#!/usr/bin/env python3
"""Window-exponent test: does the crossover location move with k as predicted?

The criticality claim (PROOF_PATH_conj_SA.md 4d/4e) is that the window-both
phenomenon switches on where the typical norm exp(0.152 n) crosses the prime size
q ~ n^k.  With the window [n^k, 4n^k]:

    0.152 n = k ln n     =>     n_c(k) = k ln(n) / 0.152 .

k=2 gives n_c = 52 (peak observed at n=64, the first 2-power above).
Raising k should MOVE the peak right.  If instead the peak stays pinned at n=64
for every k, the crossover story is wrong.

Controls: (a) fixed number of primes sampled per (n,k), since max over more primes
is larger for free; (b) CLUSTERING ratio, not raw Exc, since Exc ~ baseline/p^2 and
p ~ n^k makes raw values incomparable across k.
"""
import sys, math, time
from math import comb
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from excess_measure_fit import R3_excess, isp

BUDGET = int(sys.argv[1]) if len(sys.argv) > 1 else 30

def window_primes(n, k, budget):
    lo, hi = int(n**k), int(4 * n**k)
    out = []
    p = lo - (lo % n) + 1
    while p <= hi:
        if p >= lo and isp(p): out.append(p)
        p += n
    if len(out) <= budget: return out, len(out)
    idx = np.unique(np.linspace(0, len(out)-1, budget).round().astype(int))
    return [out[i] for i in idx], len(out)

def n_crit(k):
    f = lambda x: 0.152*x - k*math.log(x)
    lo, hi = 5.0, 5000.0
    for _ in range(200):
        mid = (lo+hi)/2
        if f(mid) < 0: lo = mid
        else: hi = mid
    return (lo+hi)/2

print(f"budget = {BUDGET} primes per (n,k); comparing MAX CLUSTERING ratio\n")
for k in (2.0, 3.0, 4.0):
    print(f"k = {k}:   predicted n_c = {n_crit(k):.0f}  ->  peak expected at the "
          f"first 2-power above it")
    best = None
    for n in (16, 32, 64, 128):
        M = comb(n+2, 3); pairs = M*(M-1)/2
        ps, avail = window_primes(n, k, BUDGET)
        if not ps: print(f"    n={n:>4}: no primes"); continue
        t0 = time.time(); rows = []
        for p in ps:
            e = R3_excess(n, p)
            if e > 0: rows.append((e/(2.25*n)/(pairs/p**2), p, e))
        if not rows:
            print(f"    n={n:>4}: {len(ps)}/{avail} primes, 0 hot ({time.time()-t0:.0f}s)")
            continue
        c, p, e = max(rows)
        hot = len(rows)/len(ps)
        print(f"    n={n:>4}: {len(ps):>3}/{avail:<5} primes  hot {hot:4.2f}   "
              f"MAX CLUSTERING {c:8.2f}  at p={p}   ({time.time()-t0:.0f}s)")
        if best is None or c > best[0]: best = (c, n)
    print(f"    -> peak at n = {best[1]}   (predicted first 2-power above "
          f"{n_crit(k):.0f} = {1<<max(4,math.ceil(math.log2(n_crit(k)))):d})\n", flush=True)
