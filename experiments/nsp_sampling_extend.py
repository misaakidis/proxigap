#!/usr/bin/env python3
"""
Is N_sp <= 2 at m=5,6 a genuine cap or a small-sample maximum (the rs-mca k3 mirage)?
N_sp(n,m,p) = #{M subset mu_n : |M|=m, p_1(M)=p_2(M)=0 mod p} / n   (char0 = 0 for m=5,6).
Sweep MANY primes (the rs-mca mirage variable was the field, not the length).
Meet-in-the-middle on (p_1, p_2) for speed.
"""
import itertools, sys
import numpy as np
from collections import Counter

def primes_1_mod_n(n, count):
    out, k = [], 1
    while len(out) < count and k < 500000:
        p = k*n + 1
        if p > 2 and all(p % d for d in range(2, int(p**0.5)+1)):
            out.append(p)
        k += 1
    return out

def gen(p, n):
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if pow(g, n//2, p) != 1:
            return g
    raise RuntimeError

def count_zero_fibre(n, m, p):
    """# m-subsets of mu_n with p_1 = p_2 = 0 mod p, via meet-in-the-middle."""
    g = gen(p, n)
    P1 = [pow(g, i, p) for i in range(n)]
    P2 = [pow(g, (2*i) % n, p) for i in range(n)]
    L = list(range(0, n//2)); R = list(range(n//2, n))
    total = 0
    for a in range(0, m+1):
        b = m - a
        if a > len(L) or b > len(R):
            continue
        # right side table: (s2,q2) -> count
        tab = Counter()
        for c in itertools.combinations(R, b):
            s = sum(P1[i] for i in c) % p
            q = sum(P2[i] for i in c) % p
            tab[(s, q)] += 1
        if not tab:
            if b == 0:
                tab[(0, 0)] = 1
            else:
                continue
        for c in itertools.combinations(L, a):
            s = sum(P1[i] for i in c) % p
            q = sum(P2[i] for i in c) % p
            total += tab.get(((-s) % p, (-q) % p), 0)
    return total

def sweep(n, m, nprimes):
    ps = primes_1_mod_n(n, nprimes + 3)
    ps = [p for p in ps if p >= 32]          # skip tiny p (char0 contamination regime)
    print(f"  --- n={n}, m={m} ---")
    print("      p      #zero-fibre sets   N_sp = #/n")
    worst = 0
    for p in ps[:nprimes]:
        c = count_zero_fibre(n, m, p)
        nsp = c // n
        worst = max(worst, nsp)
        flag = "  <== N_sp > 2" if nsp > 2 else ""
        print(f"   {p:7d}   {c:14d}   {nsp:6d}{flag}")
    print(f"    worst N_sp over {min(nprimes,len(ps))} primes: {worst}")
    return worst

if __name__ == "__main__":
    print("=== N_sp sampling extension (m=5,6), sweeping the prime hard ===")
    results = {}
    for n in (16, 32):
        for m in (5, 6):
            results[(n, m)] = sweep(n, m, 40)
    # n=64 a few primes (costlier)
    for m in (5, 6):
        results[(64, m)] = sweep(64, m, 8)
    print("\n=== SUMMARY: worst N_sp seen ===")
    for k, v in sorted(results.items()):
        print(f"  n={k[0]:3d} m={k[1]}: worst N_sp = {v}")
