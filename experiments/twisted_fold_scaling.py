#!/usr/bin/env python3
"""M8: does the twisted-fold gain persist at larger n?

`keyed_window_measured.md` §4 measured, at n<=64, that the keys b = 2u (u a unit) beat the
deployed b = 2 -- 16x at n=64, and Exc = 0 at (32,2113).  All such b have gcd(b,n)=2, so
x -> x^b is 2-to-1 exactly as for b=2: the comparison is like-for-like.

If the gain persists it is a free constant-factor improvement to the deployed syndrome,
since x -> x^{2u} is the fold composed with an automorphism of mu_n (a relabelling).

Usage: python3 experiments/twisted_fold_scaling.py n [n ...]
"""
import sys, math, numpy as np
from window_sum_numpy import isprime, mu, R3

def exc_key(n, p, U, b, D3):
    V = U[(np.arange(n) * b) % n]
    return R3(n, p, U, V) - D3

if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[1:]] or [128]:
        W = [q for q in range(n*n+1, 4*n*n, n) if isprime(q)]
        D3 = 6*n**3 - 9*n**2 + 4*n
        bs = [b for b in range(2, n) if math.gcd(b, n) == 2]   # same coarseness as b=2
        print(f"=== n={n}  ({len(bs)} like-for-like keys b, gcd(b,n)=2) ===", flush=True)
        print(f"{'p':>8} {'Exc(1,2)':>10} {'min over b':>11} {'gain':>7} {'argmin b (u=b/2)':>34}",
              flush=True)
        hot = 0
        for p in W:
            U = mu(n, p)
            e2 = exc_key(n, p, U, 2, D3)
            if e2 == 0: continue          # nothing to improve
            hot += 1
            vals = {b: exc_key(n, p, U, b, D3) for b in bs}
            mn = min(vals.values())
            arg = sorted(b for b in vals if vals[b] == mn)
            gain = (e2 / mn) if mn else float('inf')
            us = [b//2 for b in arg][:8]
            print(f"{p:>8} {e2:>10} {mn:>11} {gain:>7.1f} "
                  f"  u={us}{'...' if len(arg) > 8 else ''}", flush=True)
            if hot >= 8: break
