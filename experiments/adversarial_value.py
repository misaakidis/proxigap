#!/usr/bin/env python3
"""
adversarial_value.py -- what does a mined defect actually BUY an adversary?
(2026-07-22, adversarial-parameter agent.)

The worst-case list size Lambda_max is the security-relevant quantity (soundness scales
with the list size, not the pair count).  Prior finding (blockfree_census_B4.md): the
exceptional-prime effect is BOUNDED, Lambda_max stays 2.  This script tests whether the
bound COMPOUNDS with m (the pair count at p=1249 explodes 608 -> 30432 from m=8 -> m=10):
does that explosion inflate the worst-case FIBRE (Lambda_max), or does it spread across
many distinct fibres (padding) leaving Lambda_max = 2?

Reuses the census block-free memmaps (SCRATCH/bf_combos_n32_m{8,10}.npy) built by
experiments/blockfree_census_B4.py.  For a prime p it computes the w=4 syndrome of every
block-free subset, groups by syndrome, and reports:
  - Lambda_max = max fibre size (worst-case list size on the block-free stratum),
  - the fibre-size histogram (how the colliding mass distributes),
  - total colliding pairs and distinct occupied colliding fibres.

Usage: python3 experiments/adversarial_value.py [p1 p2 ...]   (default: 1249 2273 97 3169)
All rows [MEASURED].
"""
import sys, os, json, time, math, itertools
from collections import Counter
import numpy as np
from sympy import primitive_root

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")
N, B, D0 = 32, 4, 8
CHUNK = 4_000_000

def nbf_of(m):
    total = math.comb(N, m); bad = 0
    for j in range(1, B + 1):
        if j * D0 > m: break
        bad += (-1) ** (j + 1) * math.comb(B, j) * math.comb(N - j * D0, m - j * D0)
    return total - bad

def load_bf(m):
    path = os.path.join(SCRATCH, f"bf_combos_n32_m{m}.npy")
    nbf = nbf_of(m)
    return np.memmap(path, dtype=np.int8, mode="r", shape=(nbf, m)), nbf

def h_of(p):
    g = primitive_root(p); h = pow(g, (p - 1) // N, p); return h

def w4_keys(bf, nbf, p, h):
    Hs = np.array([pow(h, e, p) for e in range(N)], dtype=np.int64)
    key = np.empty(nbf, dtype=np.int64)
    for a in range(0, nbf, CHUNK):
        b = min(a + CHUNK, nbf)
        X0 = Hs[bf[a:b].astype(np.intp)]
        k = X0.sum(axis=1) % p
        Y = X0.copy()
        for _ in range(3):
            Y = (Y * X0) % p
            k = k * p + (Y.sum(axis=1) % p)
        key[a:b] = k
    return key

def analyze(p, m):
    t0 = time.time()
    bf, nbf = load_bf(m)
    h = h_of(p)
    key = w4_keys(bf, nbf, p, h)
    order = np.argsort(key, kind="stable")
    ks = key[order]
    bnd = np.flatnonzero(np.diff(ks)) + 1
    groups = np.split(order, bnd)
    fib_hist = Counter()
    lam = 1; pairs = 0; colliding_fibres = 0
    for g in groups:
        s = len(g)
        if s >= 2:
            fib_hist[s] += 1
            colliding_fibres += 1
            pairs += s * (s - 1) // 2
            lam = max(lam, s)
    EU = (nbf * (nbf - 1) // 2) / p ** 4
    return {"p": p, "m": m, "N_bf": nbf, "Lambda_max": int(lam),
            "colliding_pairs": int(pairs), "colliding_fibres": int(colliding_fibres),
            "fibre_size_hist": {int(k): int(v) for k, v in sorted(fib_hist.items())},
            "E_U_pairs": round(EU, 3), "ratio_r": round(pairs / EU, 2) if EU > 0 else None,
            "secs": round(time.time() - t0, 1)}

if __name__ == "__main__":
    args = sys.argv[1:]
    ms = (8, 10)
    if args and args[0].startswith("m="):
        ms = tuple(int(x) for x in args[0][2:].split(","))
        args = args[1:]
    primes = [int(x) for x in args] or [1249, 2273, 97, 3169]
    results = []
    for p in primes:
        for m in ms:
            r = analyze(p, m)
            results.append(r)
            print(f"p={p} m={m}: Lambda_max={r['Lambda_max']} pairs={r['colliding_pairs']} "
                  f"fibres={r['colliding_fibres']} r={r['ratio_r']} "
                  f"fib_hist={r['fibre_size_hist']} [{r['secs']}s]", flush=True)
    with open(os.path.join(SCRATCH, "adversarial_value.json"), "w") as f:
        json.dump(results, f, indent=1)
    print("\nVERDICT: Lambda_max (worst-case list size) at each prime/m above.")
