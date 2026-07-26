#!/usr/bin/env python3
"""Verify / refute Lemma M and the corrected Lemma M◦.

Lemma M (FALSE at n=64): every odd prime factor of M_n is < n²,
where M_n = lcm odd_part(G_△) over ALL triangles of 3-subsets.

Lemma M◦ (open; empirically true): same claim restricted to pairwise-DISJOINT
triangles.  This is the only case needed for H_dist, since h≥3 fibres of φ
are automatically pairwise disjoint.

Usage:
  python3 experiments/verify_lemma_M_circ.py           # n=16 complete + n=32/64 samples
  python3 experiments/verify_lemma_M_circ.py 64
"""
from __future__ import annotations

import math
import random
import sys
import time
from collections import defaultdict
from itertools import combinations

from obstruction_M_n import G_of, factor_primes, odd_part


def refute_lemma_M_at_64() -> None:
    """Explicit counterexample: disjointness dropped, 65537 | G_△ at n=64."""
    n = 64
    A, B, C = (0, 1, 2), (0, 17, 35), (2, 16, 34)
    gAB, gAC, gBC = G_of(A, B, n), G_of(A, C, n), G_of(B, C, n)
    gt = math.gcd(math.gcd(gAB, gAC), gBC)
    fac = sorted(factor_primes(gt))
    print("Lemma M COUNTEREXAMPLE at n=64:")
    print(f"  triangle {A}, {B}, {C}")
    print(f"  intersections: AB={len(set(A)&set(B))} AC={len(set(A)&set(C))} BC={len(set(B)&set(C))}")
    print(f"  odd(G_△) factors = {fac}")
    assert 65537 in fac, fac
    assert 65537 >= n * n
    print(f"  65537 ≥ n²={n*n}: Lemma M is FALSE")
    print(f"  (note: triples are NOT pairwise disjoint; H_dist unaffected)")


def census_M_circ(n: int, n_seeds: int = 10, seed: int = 0) -> set[int]:
    random.seed(seed)
    triples = list(combinations(range(n), 3))
    N = len(triples)
    primes: set[int] = set()
    max_mo = 1
    special = 0
    t0 = time.time()
    for s in range(n_seeds):
        i = random.randrange(N)
        A = set(triples[i])
        partners: list[tuple[int, int]] = []
        for j in range(N):
            if j == i:
                continue
            if A & set(triples[j]):
                continue
            g = G_of(triples[i], triples[j], n)
            if odd_part(g) > 1:
                partners.append((j, g))
        for a in range(len(partners)):
            Ba = set(triples[partners[a][0]])
            for b in range(a + 1, len(partners)):
                Bb = set(triples[partners[b][0]])
                if Ba & Bb:
                    continue
                ja, ga = partners[a]
                jb, gb = partners[b]
                gab = G_of(triples[ja], triples[jb], n)
                m = math.gcd(math.gcd(ga, gb), gab)
                mo = odd_part(m)
                if mo > 1:
                    special += 1
                    max_mo = max(max_mo, mo)
                    primes |= factor_primes(m)
        print(
            f"  seed {s}: partners={len(partners)} primes={sorted(primes)} "
            f"maxMo={max_mo} t={time.time()-t0:.0f}s",
            flush=True,
        )
    ok = all(q < n * n for q in primes)
    print(
        f"n={n} M◦: special={special} maxMo={max_mo} primes={sorted(primes)} "
        f"all<n²? {ok}"
    )
    return primes


def complete_M_circ_16() -> set[int]:
    n = 16
    triples = list(combinations(range(n), 3))
    N = len(triples)
    edges: dict[tuple[int, int], int] = {}
    for i in range(N):
        Ai = set(triples[i])
        for j in range(i + 1, N):
            if Ai & set(triples[j]):
                continue
            g = G_of(triples[i], triples[j], n)
            if odd_part(g) > 1:
                edges[(i, j)] = g
    adj: dict[int, dict[int, int]] = defaultdict(dict)
    for (i, j), g in edges.items():
        adj[i][j] = g
        adj[j][i] = g
    primes: set[int] = set()
    max_mo = 1
    special = 0
    for i in adj:
        for j in adj[i]:
            if j <= i:
                continue
            if set(triples[i]) & set(triples[j]):
                continue
            for k in set(adj[i]) & set(adj[j]):
                if k <= j:
                    continue
                if set(triples[i]) & set(triples[k]):
                    continue
                if set(triples[j]) & set(triples[k]):
                    continue
                m = math.gcd(math.gcd(adj[i][j], adj[i][k]), adj[j][k])
                mo = odd_part(m)
                if mo > 1:
                    special += 1
                    max_mo = max(max_mo, mo)
                    primes |= factor_primes(m)
    print(
        f"n=16 M◦ COMPLETE: special={special} maxMo={max_mo} primes={sorted(primes)} "
        f"all<n²? {all(q < n * n for q in primes)}"
    )
    return primes


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "refute":
        refute_lemma_M_at_64()
        return
    ns = [int(sys.argv[1])] if len(sys.argv) > 1 else None
    refute_lemma_M_at_64()
    print()
    if ns is None or 16 in ns:
        complete_M_circ_16()
    if ns is None or 32 in ns:
        census_M_circ(32, n_seeds=8)
    if ns is None or 64 in ns:
        census_M_circ(64, n_seeds=4)


if __name__ == "__main__":
    main()
