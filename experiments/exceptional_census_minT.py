#!/usr/bin/env python3
"""Re-run the exceptional-prime census under min over 2-subsets, not Exc(1,2).

`keyed_window_measured.md` §8a: for RS_{<k} on mu_n the parity checks are the consecutive run
j = 1..n-k, so ANY 2-subset {1,2u} gives a valid upper bound on the fibre count.  §7b measured
that 53% of the primes that look hot through {1,2} certify Exc = 0 through some twist -- i.e.
they are WINDOW ARTIFACTS, not properties of the code.

The corpus's hot-prime list (PROOF_PATH section 0, and the exceptional families feeding four
retracted patterns) is built on Exc(1,2).  This rebuilds it on min_T.

Usage: python3 experiments/exceptional_census_minT.py [n ...]
"""
import math, sys
import numpy as np
from window_sum_numpy import isprime, mu, R3

def census(n):
    D3 = 6*n**3 - 9*n**2 + 4*n
    bs = [b for b in range(2, n) if math.gcd(b, n) == 2]
    W = [q for q in range(n*n+1, 4*n*n, n) if isprime(q)]
    out = []
    for p in W:
        U = mu(n, p)
        e2 = R3(n, p, U, U[(np.arange(n)*2) % n]) - D3
        if e2 == 0:
            out.append((p, 0, 0)); continue
        mn = min(R3(n, p, U, U[(np.arange(n)*b) % n]) - D3 for b in bs)
        out.append((p, e2, mn))
    return out

if __name__ == "__main__":
    print(f"{'n':>5} {'|W|':>5} | {'hot(1,2)':>9} {'max/n^3':>9} {'sum/n^3':>9} "
          f"| {'hot(minT)':>10} {'max/n^3':>9} {'sum/n^3':>9} | {'artifact%':>9}")
    for n in [int(a) for a in sys.argv[1:]] or [16, 32, 64]:
        c = census(n)
        h2 = [(p, e) for p, e, m in c if e > 0]
        hm = [(p, m) for p, e, m in c if m > 0]
        art = 100*(len(h2)-len(hm))/len(h2) if h2 else 0
        print(f"{n:>5} {len(c):>5} | {len(h2):>9} {max(e for _,e,_ in c)/n**3:>9.4f} "
              f"{sum(e for _,e,_ in c)/n**3:>9.4f} "
              f"| {len(hm):>10} {max(m for _,_,m in c)/n**3:>9.4f} "
              f"{sum(m for _,_,m in c)/n**3:>9.4f} | {art:>8.0f}%", flush=True)
        surv = sorted(hm, key=lambda t: -t[1])[:5]
        print(f"        survivors (top 5 by min_T): {surv}", flush=True)
