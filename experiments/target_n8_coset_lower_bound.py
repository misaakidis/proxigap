#!/usr/bin/env python3
"""TARGET.N8 has a derived Omega(n) lower bound, and it is the coset construction.

THE TARGET.  TARGET.N8 asks for  max_z N_8(z) <= poly(n)  where N_8(z) counts BLOCK-FREE 8-subsets of
mu_{2^v} with prescribed (e_1, p_2) -- i.e. w = 2 conditions, m = 8, blocks excluded.  It is the
correctly-typed next rung above the closed j=1 case N_4 <= (n-3)/12.

THE LOWER BOUND, DERIVED.  By PTE.COSET.FAMILY every coset of mu_{d_0} has p_1 = p_2 = 0, where
d_0 = 4 is the least power of two exceeding w = 2, so the cosets are the residue classes mod
B = n/4 and there are B of them.  Hence for any seed S,

     S u C_j   has the same syndrome as S,   for every class C_j disjoint from S.

Take |S| = 4 with S NOT a full class.  Then |S u C_j| = 8, the union is BLOCK-FREE (S occupies its
classes partially), and every such set carries the syndrome of S.  A 4-element seed meets at most 4
classes, so

     max_z N_8(z)  >=  B - 4  =  n/4 - 4  =  Omega(n)    on block-free 8-subsets.

This is exactly the condensate value C(B - occ, t) at t = 1 (PTE.CENSUS.IS.LAMBDA).  Superlinear
would need t >= 2, i.e. two full cosets and no seed -- which is block-GENERATED and excluded.  So
within the coset construction, block-free m = 8 gives Theta(n) and no more.

CONSEQUENCE FOR THE TARGET.  poly(n) is not a formality: any proof must survive an Omega(n)
construction, so the exponent to be proved is C >= 1 and the question is whether it is bounded at
all.  The conic method that closed N_4 is recorded as provably vacuous for every m >= 5, so this
lower bound is what a new method has to beat.

WHAT IS MEASURED.  max_z N_8(z) exactly over block-free 8-subsets, against the predicted B - occ, to
see whether the coset construction is EXTREMAL here as it was at (n,w,a) = (32,4,10).

Usage:  python3 experiments/target_n8_coset_lower_bound.py [--n 16 32]
"""

import argparse
import itertools
import math
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from pte_on_mu_n import primitive_root  # noqa: E402


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def blockgen(mask, n, B, d0):
    return all(sum(1 for i in range(n) if i % B == j and mask >> i & 1) in (0, d0)
               for j in range(B))


def measure(n, p, w=2, m=8):
    d0, B = 4, n // 4
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    mus = [pow(h, t, p) for t in range(n)]
    pw = np.array([[pow(x, r, p) for x in mus] for r in range(1, w + 1)], dtype=np.int64)
    C = math.comb(n, m)
    key = np.empty(C, dtype=np.uint64)
    mask = np.empty(C, dtype=np.int64)
    bit = np.int64(1) << np.arange(n, dtype=np.int64)
    pos, it, CH = 0, itertools.combinations(range(n), m), 1 << 20
    while True:
        blk = list(itertools.islice(it, CH))
        if not blk:
            break
        idx = np.array(blk, dtype=np.int64)
        acc = np.zeros(len(idx), dtype=np.int64)
        for r in range(w):
            acc = acc * p + pw[r][idx].sum(axis=1) % p
        key[pos:pos + len(idx)] = acc.astype(np.uint64)
        mask[pos:pos + len(idx)] = bit[idx].sum(axis=1)
        pos += len(idx)
        del idx, acc
    order = np.argsort(key, kind="stable")
    key, mask = key[order], mask[order]
    brk = np.flatnonzero(np.diff(key)) + 1
    st = np.concatenate(([0], brk))
    en = np.concatenate((brk, [C]))
    best_all, best_free, arg = 0, 0, None
    for s, e in zip(st, en):
        sz = e - s
        if sz < 2:
            continue
        best_all = max(best_all, sz)
        free = sum(1 for t in range(s, e) if not blockgen(int(mask[t]), n, B, d0))
        if free > best_free:
            best_free = free
            arg = (int(key[s]), [int(mask[t]) for t in range(s, e)][:3])
    return best_all, best_free, B, arg


def bits(x, n):
    return [i for i in range(n) if x >> i & 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[16, 32])
    args = ap.parse_args()
    print("=" * 100)
    print("TARGET.N8: max_z N_8(z) on BLOCK-FREE 8-subsets, measured vs the coset lower bound.")
    print("Coset bound: a 4-element seed S meets occ classes; every class disjoint from S extends S")
    print("to an 8-set of the same syndrome, so max >= B - occ with B = n/4.  occ >= 2 for a")
    print("block-free result (occ = 1 means S is a full class and S u C_j is block-generated).")
    print("=" * 100)
    print(f"{'n':>4} {'p':>7} {'B = n/4':>8} {'predicted B-2':>14} {'measured (block-free)':>22} "
          f"{'measured (all)':>15}")
    for n in args.n:
        p = next(q for q in range(n * n, 6 * n * n) if isprime(q) and (q - 1) % n == 0)
        ba, bf, B, arg = measure(n, p)
        print(f"{n:>4} {p:>7} {B:>8} {B-2:>14} {bf:>22} {ba:>15}")
        if arg:
            print(f"        witness syndrome {arg[0]}, first members: "
                  + "; ".join(str(bits(x, n)) for x in arg[1]))
        sys.stdout.flush()
    print()
    print("READ: if measured(block-free) == B - 2 the coset construction is EXTREMAL at m = 8, as it")
    print("was at (n,w,a) = (32,4,10) where max N(s) = 3 = C(B-occ,t) exactly.  A larger measured")
    print("value would mean a second mechanism exists at this rung.")


if __name__ == "__main__":
    main()
