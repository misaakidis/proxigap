#!/usr/bin/env python3
"""Psi_m = max_z #{block-free m-subsets of mu_n with syndrome (p_1,p_2)}.

This is the corpus's object (MILESTONE_B4_FIRST_MEASUREMENT.md): after the block decomposition
M = (full mu_4-cosets) u S with S block-free and blocks core-invisible, the milestone is
Psi <= poly(n) UNIFORMLY IN m.  So the shape of Psi_m in m is the question.

Bitmask implementation: blocks are the n/4 mu_4-cosets; block-free <=> no block mask is contained.
"""
import sys
from collections import defaultdict
from itertools import combinations
from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu

n = int(sys.argv[1]); mmax = int(sys.argv[2]); nprimes = int(sys.argv[3]) if len(sys.argv) > 3 else 2
for p in [q for q in range(n*n+1, 4*n*n, n) if isprime(q)][:nprimes]:
    U = [int(x) for x in mu(n, p)]
    idx = {x: k for k, x in enumerate(U)}
    i4 = next(x for x in U if x*x % p == p-1)
    blocks = set()
    for x in U:
        b = frozenset((x, x*i4 % p, p-x, (p - x*i4 % p) % p))
        if len(b) == 4:
            blocks.add(b)
    bmasks = [sum(1 << idx[y] for y in b) for b in blocks]
    sq = [x*x % p for x in U]
    print(f"n = {n}, p = {p}, {len(bmasks)} blocks (= n/4)")
    for m in range(3, mmax+1):
        best = defaultdict(int); nbf = 0
        for C in combinations(range(n), m):
            mask = 0
            for k in C:
                mask |= 1 << k
            if any(mask & bm == bm for bm in bmasks):
                continue
            nbf += 1
            s1 = 0; s2 = 0
            for k in C:
                s1 += U[k]; s2 += sq[k]
            best[(s1 % p, s2 % p)] += 1
        print(f"   m = {m:2d}   Psi_m = {max(best.values()):4d}   block-free subsets {nbf:12d}"
              f"   syndromes hit {len(best):10d}", flush=True)
