"""R115 -- THE RADIAL PROFILE, the measurable DEEP sec.3 registered as the test
that "kills item 3 outright" if sporadics spread through the bulk.

d(c) = min Hamming-half-distance from a weight-t configuration to the CLOSED-SHELL
FAMILY (unions of mu_D-cosets of weight t, D = d0(q) = least power of 2 exceeding q).
For equal-weight sets, |A delta S|/2 = |A \ S|, so d(A) = min_S |A \ S|.

Exact integer arithmetic throughout (syndromes in F_p, distances are integers).
House conventions.  Run: python3 r115_radial.py
"""
import itertools, sys
from collections import defaultdict

def order_n_generator(p, n):
    assert (p-1) % n == 0
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if g == 1: continue
        if all(pow(g, n//r, p) != 1 for r in [2] if n % r == 0):
            return g
    raise RuntimeError

def d0(q):
    D = 1
    while D <= q: D *= 2
    return D

def run(n, t, q, p, verbose=True):
    g = order_n_generator(p, n)
    pw = [[pow(g, (r*x) % n, p) for x in range(n)] for r in range(q+1)]
    D = d0(q)
    assert n % D == 0
    cosets = [frozenset(range(j, n, n//D)) if False else frozenset(range(j, n, D)) for j in range(D)]
    # blocks are the mu_D-cosets: {j, j+D, j+2D, ...}, each of size n/D, and there are D of them
    assert all(len(c) == n//D for c in cosets) and sum(len(c) for c in cosets) == n
    if t % (n//D):
        shells = []
    else:
        k = t // (n//D)
        shells = [set().union(*sel) if sel else set()
                  for sel in itertools.combinations(cosets, k)]
    buckets = defaultdict(list)
    for A in itertools.combinations(range(n), t):
        syn = tuple(sum(pw[r][x] for x in A) % p for r in range(1, q+1))
        buckets[syn].append(A)
    pairs = 0; hist = defaultdict(int); crystal_pairs = 0
    for syn, lst in buckets.items():
        if len(lst) < 2: continue
        for i in range(len(lst)):
            Ai = set(lst[i])
            for j in range(i+1, len(lst)):
                Bj = set(lst[j])
                if Ai & Bj: continue
                pairs += 1
                dA = min((len(Ai - S) for S in shells), default=None)
                dB = min((len(Bj - S) for S in shells), default=None)
                if dA == 0 and dB == 0: crystal_pairs += 1
                hist[dA] += 1; hist[dB] += 1
    if verbose:
        print(f"  n={n} t={t} q={q} p={p} g={g} D=d0({q})={D} "
              f"blocksize={n//D} #shells={len(shells)}")
        print(f"    disjoint syndrome-matching pairs: {pairs}   "
              f"of which BOTH members are closed shells: {crystal_pairs}")
        if pairs:
            tot = sum(hist.values())
            print("    radial histogram of pair MEMBERS by d(c):")
            for dd in sorted(hist):
                print(f"      d={dd}: {hist[dd]:>8}  ({100.0*hist[dd]/tot:5.1f}%)")
            mx = max(len(s) for s in [set(range(t))])
            print(f"    max possible d = t = {t}")
    return pairs, dict(hist), crystal_pairs

print("=== n=16, t=8, q=3 (D=4, blocks of size 4, 6 closed shells) ===")
for p in [17, 97, 113, 193, 241, 257]:
    run(16, 8, 3, p)
