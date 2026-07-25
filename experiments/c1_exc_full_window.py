#!/usr/bin/env python3
"""Exc(p) over the FULL window at a given n -- no prime budget.

c1_chebotarev_exc.md's n=64 row covers 30 of 49 available window primes, and
Exc/n^3 jumped 9/64 -> 9/32 there (c1_pi_newton_identity.md 2n). Since Exc is
Theta(n^3) rather than o(n^3), the constant is the whole content of Conj:SA, so
it must be measured on the complete window, not a spread sample.

usage: c1_exc_full_window.py N
"""
import sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from excess_measure_fit import R3_excess, primes_in

n = int(sys.argv[1]) if len(sys.argv) > 1 else 64
ps = primes_in(n, 10**9)
print(f"n={n}  window [{n*n}, {4*n*n}]  primes = 1 mod {n}: {len(ps)}")
print(f"{'p':>8} {'Exc':>12} {'Exc/n^3':>10} {'K_orb=Exc/n':>12}")
t0 = time.time(); rows = []
for p in ps:
    e = R3_excess(n, p)
    rows.append((p, e))
    print(f"{p:>8} {e:>12} {e/n**3:>10.4f} {e//n:>12}", flush=True)
es = np.array([e for _, e in rows], dtype=float)
print(f"\n({time.time()-t0:.0f}s)  primes {len(ps)}")
print(f"  mean Exc      = {es.mean():.1f}      mean Exc/n^3 = {es.mean()/n**3:.4f}")
print(f"  MAX  Exc      = {es.max():.0f}  at p={rows[int(es.argmax())][0]}"
      f"   max Exc/n^3 = {es.max()/n**3:.4f}")
print(f"  median Exc/n^3= {np.median(es)/n**3:.4f}   min = {es.min()/n**3:.4f}")
print(f"  hot (Exc>0)   = {(es>0).sum()}/{len(es)}")
print(f"\n  Conj:SA is about the MAX over the window, not the mean.")
print(f"  reference: 9/64 = {9/64:.4f}, 9/32 = {9/32:.4f}, 9/16 = {9/16:.4f}")
