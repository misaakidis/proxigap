#!/usr/bin/env python3
"""Is the syndrome window {1,2} exceptional among frequency pairs?

Keying the exponent pair gives Sigma_{a,b}(A) = (sum x^a, sum x^b), and a collision is
        hat d(a) = hat d(b) = 0 ,      d = 1_A - 1_B,  wt(d) <= 6 ,
i.e. the DFT of the weight-6 difference vanishes at two prescribed frequencies.  The
deployed object is the pair {1,2}.  This measures R_3(a,b) over ALL pairs and reports
where {1,2} sits in the distribution -- a direct test of the worst-case-over-keys gap
(GAP_LEDGER G1').

Note the Galois action: x -> x^k for k a unit permutes mu_n, so R_3(ka, kb) = R_3(a,b).
Orbits of (Z/n)^x on pairs therefore collapse the family to ~2n genuine keys.

Usage: python3 experiments/keyed_frequency_pairs.py [n p ...]
"""
import math, sys
from collections import defaultdict, Counter
from itertools import combinations_with_replacement

def mu(n, p):
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if pow(g, n//2, p) != 1 and pow(g, n, p) == 1:
            return [pow(g, i, p) for i in range(n)]

def R3_pair(U, p, a, b, D3):
    d = defaultdict(int)
    for A in combinations_with_replacement(range(len(U)), 3):
        i, j, k = A
        o = 1 if i == j == k else (3 if (i == j or j == k or i == k) else 6)
        key = ((U[i*a % len(U)] + U[j*a % len(U)] + U[k*a % len(U)]) % p,
               (U[i*b % len(U)] + U[j*b % len(U)] + U[k*b % len(U)]) % p)
        d[key] += o
    return sum(v*v for v in d.values()) - D3

if __name__ == "__main__":
    args = sys.argv[1:] or ["16", "337", "16", "257", "32", "1217"]
    for t in range(0, len(args), 2):
        n, p = int(args[t]), int(args[t+1])
        U = mu(n, p); D3 = 6*n**3 - 9*n**2 + 4*n
        res = {}
        for a in range(1, n):
            for b in range(a+1, n):
                res[(a, b)] = R3_pair(U, p, a, b, D3)
        vals = sorted(res.values())
        ours = res[(1, 2)]
        rank = sum(1 for v in vals if v < ours)
        units = [k for k in range(1, n) if math.gcd(k, n) == 1]
        orbit = sorted({tuple(sorted((a*k % n, b*k % n))) for k in units for (a, b) in [(1, 2)]})
        print(f"=== n={n} p={p} ===  {len(res)} frequency pairs")
        print(f"  Exc(1,2) = {ours}   rank {rank}/{len(vals)} (0 = smallest)")
        print(f"  distribution: min {vals[0]}  median {vals[len(vals)//2]}  "
              f"mean {sum(vals)/len(vals):.0f}  max {vals[-1]}")
        print(f"  zero fraction: {sum(1 for v in vals if v == 0)}/{len(vals)}")
        print(f"  Galois orbit of (1,2) under (Z/n)^x: {orbit}")
        print(f"    Exc on that orbit: {sorted(res[o] for o in orbit if o in res)}")
        top = sorted(res.items(), key=lambda kv: -kv[1])[:6]
        print(f"  worst pairs: {[(k, v) for k, v in top]}")
