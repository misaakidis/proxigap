#!/usr/bin/env python3
"""Decode the non-block PTE pairs: is there a SECOND structured family, or are they generic?

The census (pte_on_mu_n.py) found 32 non-block disjoint PTE pairs at n=32, p=1153, w=4, a=10.
The milestone rests on "the blocks are the only structured family", and the Kurlberg-Rudnick
cat-map precedent says extra symmetry is exactly how random-wave statistics fail. So: do these 32
carry structure, or are they arithmetic accidents?

Memory-safe: reuses the census's chunked/lexsort path rather than a dict of lists (the first
attempt at this was OOM-killed).
"""
import itertools, math, sys
from collections import Counter, defaultdict
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from pte_on_mu_n import primitive_root, d0_of

def find(n, p, w, a):
    d0, B = d0_of(w, n)
    g = primitive_root(p); h = pow(g, (p - 1) // n, p)
    mu = [pow(h, t, p) for t in range(n)]
    pw = np.array([[pow(x, r, p) for x in mu] for r in range(1, w + 1)], dtype=np.int64)
    half = (w + 1) // 2
    ncomb = math.comb(n, a)
    e1 = np.empty(ncomb, dtype=np.int64); e2 = np.empty(ncomb, dtype=np.int64)
    masks = np.empty(ncomb, dtype=np.int64)
    pos, it, CH = 0, itertools.combinations(range(n), a), 1 << 20
    bit = np.int64(1) << np.arange(n, dtype=np.int64)
    while True:
        blk = list(itertools.islice(it, CH))
        if not blk: break
        idx = np.array(blk, dtype=np.int64)
        masks[pos:pos+len(idx)] = bit[idx].sum(axis=1)
        A1 = np.zeros(len(idx), dtype=np.int64)
        for r in range(half): A1 = A1 * p + pw[r][idx].sum(axis=1) % p
        A2 = np.zeros(len(idx), dtype=np.int64)
        for r in range(half, w): A2 = A2 * p + pw[r][idx].sum(axis=1) % p
        e1[pos:pos+len(idx)] = A1; e2[pos:pos+len(idx)] = A2; pos += len(idx)
    order = np.lexsort((e2, e1))
    e1s, e2s, ms = e1[order], e2[order], masks[order]
    brk = np.flatnonzero(~((np.diff(e1s) == 0) & (np.diff(e2s) == 0))) + 1
    starts = np.concatenate(([0], brk)); ends = np.concatenate((brk, [ncomb]))
    out = []
    for s, e in zip(starts, ends):
        if e - s < 2: continue
        grp = ms[s:e]
        for i in range(len(grp)):
            for j in range(i+1, len(grp)):
                if grp[i] & grp[j]: continue
                if not blockgen(int(grp[i]), n, B, d0) or not blockgen(int(grp[j]), n, B, d0):
                    out.append((int(grp[i]), int(grp[j])))
    return out, d0, B, mu

def blockgen(m, n, B, d0):
    return all(sum(1 for i in range(n) if i % B == j and m >> i & 1) in (0, d0) for j in range(B))

def bits(m, n): return [i for i in range(n) if m >> i & 1]

def main():
    n, p, w, a = 32, 1153, 4, 10
    pairs, d0, B, mu = find(n, p, w, a)
    print(f"n={n} p={p} w={w} a={a}: {len(pairs)} non-block disjoint PTE pairs, d0={d0}, B={B}\n")
    # dilation orbits: shift both exponent sets by t mod n
    def canon(pr):
        best = None
        for t in range(n):
            x = tuple(sorted((i+t) % n for i in bits(pr[0], n)))
            y = tuple(sorted((i+t) % n for i in bits(pr[1], n)))
            c = min((x, y), (y, x))
            if best is None or c < best: best = c
        return best
    orb = defaultdict(list)
    for pr in pairs: orb[canon(pr)].append(pr)
    print(f"DILATION ORBITS: {len(orb)}, sizes {sorted(len(v) for v in orb.values())}")
    # negation x -> -x is exponent i -> i + n/2
    def negclosed(S): return set((i + n//2) % n for i in S) == set(S)
    for rep, v in list(orb.items())[:4]:
        A, Bs = list(rep[0]), list(rep[1])
        print(f"\n  ORBIT rep (size {len(v)}):")
        print(f"    A exps = {A}")
        print(f"    B exps = {Bs}")
        print(f"    A mod {B} = {sorted(Counter(i % B for i in A).items())}")
        print(f"    B mod {B} = {sorted(Counter(i % B for i in Bs).items())}")
        print(f"    A mod 2  = {sorted(Counter(i % 2 for i in A).items())}   "
              f"B mod 2 = {sorted(Counter(i % 2 for i in Bs).items())}")
        print(f"    A negation-closed? {negclosed(A)}   B negation-closed? {negclosed(Bs)}")
        print(f"    B = -A ? {sorted((i+n//2)%n for i in A) == sorted(Bs)}")
        print(f"    B = A + c for some c? "
              f"{[c for c in range(1,n) if sorted((i+c)%n for i in A)==sorted(Bs)]}")
        AB = sorted(set(A) | set(Bs))
        print(f"    |A u B| = {len(AB)}, complement = {sorted(set(range(n))-set(AB))}")
        # does A contain a full block or a coset of a subgroup?
        for m2 in (2,4,8,16):
            cos = [c for c in range(m2) if all(((i-c) % m2)==0 for i in A)]
            if cos: print(f"    A inside coset {cos} of the index-{m2} subgroup")
        # differences
        print(f"    A difference multiset mod n: "
              f"{sorted(Counter((x-y)%n for x in A for y in A if x!=y).items())[:8]} ...")
    print("\nVERDICT INPUTS: one orbit of size n means a single structural family;")
    print("many small orbits or n distinct orbits means arithmetic accidents.")

if __name__ == "__main__":
    main()
