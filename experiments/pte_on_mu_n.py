#!/usr/bin/env python3
"""The milestone is a PROUHET-TARRY-ESCOTT problem on mu_n. Census of the minimal solutions.

REDUCTION.  Two distinct m-subsets M != M' lie in the same E_w-fibre iff, with
A = M \\ M' and B = M' \\ M (disjoint, |A| = |B| =: a),

        p_r(A) = p_r(B)   for r = 1, ..., w .                                        (PTE)

That is exactly a Prouhet-Tarry-Escott pair of degree w, with both sides constrained to lie
in the multiplicative subgroup mu_n and to be DISJOINT SETS (not multisets).

Two immediate facts:

  * a >= w+1.  If a <= w then p_1..p_a determine e_1..e_a hence sigma_A, so A = B -- but
    A and B are disjoint and nonempty. Contradiction.

  * The BLOCKS are solutions of size d_0.  p_r(g^j mu_{d_0}) = g^{jr} * Sum_{y in mu_{d_0}} y^r
    = 0 for every r not divisible by d_0, and w < d_0. So any two distinct full blocks form a
    PTE pair with a = d_0 -- and d_0 <= 2w, so the blocks sit just above the floor w+1.

THE MILESTONE, RESTATED.  Lambda_max = Lambda_0^gen at (m,w) iff every PTE pair on mu_n of
degree w that is realisable inside an m-subset is block-generated. So the whole question is:

        ARE THERE PTE PAIRS ON mu_n OF DEGREE w THAT ARE NOT BUILT FROM BLOCKS?

and the sharpest sub-question, decidable by a small search, is whether any exist BELOW the
block size, i.e. with w+1 <= a < d_0. This script does that census exactly.

Usage:
    python3 experiments/pte_on_mu_n.py --n 16
    python3 experiments/pte_on_mu_n.py --n 32 --amax 11
"""

import argparse
import itertools
import math
import sys

import numpy as np


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def d0_of(w, n):
    d0 = 1
    while d0 <= w:
        d0 *= 2
    return d0, n // d0


def census(n, p, w, amax, verbose=True):
    """All disjoint PTE pairs (A,B) with |A|=|B|=a, p_r(A)=p_r(B) for r<=w, a <= amax."""
    d0, B = d0_of(w, n)
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    mu = [pow(h, t, p) for t in range(n)]
    # exponent coordinates: block of index i is i mod B
    pw = np.array([[pow(x, r, p) for x in mu] for r in range(1, w + 1)], dtype=np.int64)
    half = (w + 1) // 2                      # two-word exact packing: no hash, no collisions
    print(f"\n  n = {n}, p = {p}, w = {w}  ->  d_0 = {d0}, B = {B};  PTE floor a >= {w+1}, "
          f"blocks give a = {d0}")
    print(f"  {'a':>4} {'#a-subsets':>12} {'#colliding pairs':>17} {'#disjoint (PTE)':>16} "
          f"{'#block-generated':>17} {'#NON-block':>11}")
    first_non_block = None
    for a in range(w + 1, amax + 1):
        ncomb = math.comb(n, a)
        e1 = np.empty(ncomb, dtype=np.int64)
        e2 = np.empty(ncomb, dtype=np.int64)
        masks = np.empty(ncomb, dtype=np.int64)
        pos, it, CH = 0, itertools.combinations(range(n), a), 1 << 20
        bit = (np.int64(1) << np.arange(n, dtype=np.int64))
        while True:
            blk = list(itertools.islice(it, CH))
            if not blk:
                break
            idx = np.array(blk, dtype=np.int64)                       # (chunk, a)
            masks[pos:pos + len(idx)] = bit[idx].sum(axis=1)
            acc1 = np.zeros(len(idx), dtype=np.int64)
            for r in range(half):
                acc1 = acc1 * p + pw[r][idx].sum(axis=1) % p
            acc2 = np.zeros(len(idx), dtype=np.int64)
            for r in range(half, w):
                acc2 = acc2 * p + pw[r][idx].sum(axis=1) % p
            e1[pos:pos + len(idx)] = acc1
            e2[pos:pos + len(idx)] = acc2
            pos += len(idx)
        order = np.lexsort((e2, e1))
        e1s, e2s, mask_s = e1[order], e2[order], masks[order]
        same = (np.diff(e1s) == 0) & (np.diff(e2s) == 0)
        brk = np.flatnonzero(~same) + 1
        starts = np.concatenate(([0], brk))
        ends = np.concatenate((brk, [ncomb]))
        npair = ndis = nblk = 0
        bad = []
        for s, e in zip(starts, ends):
            if e - s < 2:
                continue
            grp = mask_s[s:e]
            for i in range(len(grp)):
                for j in range(i + 1, len(grp)):
                    npair += 1
                    if grp[i] & grp[j]:
                        continue                      # not disjoint: not a PTE pair
                    ndis += 1
                    if block_generated(int(grp[i]), int(grp[j]), n, B, d0):
                        nblk += 1
                    else:
                        bad.append((int(grp[i]), int(grp[j])))
        if bad and first_non_block is None:
            first_non_block = (a, bad[0])
        print(f"  {a:>4} {ncomb:>12} {npair:>17} {ndis:>16} {nblk:>17} "
              f"{len(bad):>11}" + ("   <== NON-BLOCK PTE PAIR" if bad else ""))
        sys.stdout.flush()
    return first_non_block, d0


def block_generated(ma, mb, n, B, d0):
    """Is each of A, B a union of full blocks?  (block j = {i : i = j mod B})"""
    for m in (ma, mb):
        for j in range(B):
            bits = [i for i in range(n) if i % B == j]
            cnt = sum(1 for i in bits if m >> i & 1)
            if cnt not in (0, d0):
                return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--amax", type=int, default=None)
    ap.add_argument("--w", type=int, nargs="*", default=None)
    args = ap.parse_args()
    n = args.n
    p = next(p for p in range(n * n, 4 * n * n + 1) if isprime(p) and (p - 1) % n == 0)
    ws = args.w or [w for w in range(1, n) if d0_of(w, n)[1] == 4]
    print("=" * 100)
    print("PTE on mu_n: disjoint A, B with equal power sums p_1..p_w.  a >= w+1; blocks give d_0.")
    print("The milestone at B = 4 is: are there PTE pairs that are NOT built from blocks?")
    print("=" * 100)
    for w in ws:
        d0, B = d0_of(w, n)
        amax = args.amax if args.amax else min(d0 + 2, n // 2)
        h = (w + 1) // 2
        if p ** h >= 2 ** 62 or p ** (w - h) >= 2 ** 62:
            print(f"\n  (w = {w} skipped: two-word packing would overflow)")
            continue
        fnb, d0 = census(n, p, w, amax)
        if fnb:
            print(f"    FIRST non-block PTE pair at a = {fnb[0]} "
                  f"(block size d_0 = {d0}): masks {fnb[1]}")
        else:
            print(f"    no non-block PTE pair with a <= {amax}")


if __name__ == "__main__":
    main()
