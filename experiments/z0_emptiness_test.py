#!/usr/bin/env python3
"""
z0_emptiness_test.py -- the z=0 emptiness lemma (charge item 2).

QUESTION.  Let n = 2^v, p == 1 (mod n) prime, g a fixed element of order n in F_p.
For M subset Z/n (exponents) with |M| = m, power sums  p_j(M) = sum_{a in M} g^{a j} mod p.
z = 0  <=>  p_1(M) == ... == p_w(M) == 0 (mod p)  <=>  e_1(M)==...==e_w(M)==0 (Newton, 2..w inv).
BLOCK-FREE = M contains no full mu_{d0}-coset, d0 = least 2-power > w, B = n/d0,
mu_{d0} = { a + B*t : t=0..d0-1 } (the residues a + B*Z/n).

CLAIM measured at n=32 (blockfree_census_B4.md): G_bf(0) = 0 -- NO block-free M has z=0,
at EVERY band prime including p_min.  Char-0: z=0 forces M = union of full mu_{d0}-cosets
(iterated "vanishing sums of 2-power roots = antipodal unions" + rung descent), so block-free
=> z != 0 unconditionally over C.  This script tests the MOD-p converse: is G_bf(0)=0
unconditional in p (holds down to p_min), or does it need the rigidity threshold?

TESTS.
  n=16 : EXHAUSTIVE over all 2^16 subsets, every p==1 mod 16 up to a cap, w=1..6.
  n=32 : MITM (32 = 16+16 split, additive power sums), every p==1 mod 32 up to a cap, w=2..6.
  n=64 : MITM (64 = 32+32 split, meet on the z=0 target), small w, down to p_min=193.
For each (n,p,w) report: #block-free z=0 subsets found (the census G_bf(0)), and separately
the #condensate (coset-union) z=0 subsets as a sanity anchor (must be nonzero when d0|m possible).

A single block-free z=0 at ANY prime REFUTES unconditionality (would pin the threshold);
zero across all primes incl p_min CORROBORATES unconditional emptiness.
"""
import sys, itertools
from collections import defaultdict
from sympy import isprime, primitive_root

def order_n_element(p, n):
    g = primitive_root(p)
    return pow(g, (p - 1) // n, p)

def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d

def is_block_free(M_set, n, B, d0):
    # M contains a full coset a+B*{0..d0-1} for some a in 0..B-1 ?
    for a in range(B):
        if all(((a + B * t) % n) in M_set for t in range(d0)):
            return False
    return True

# ---------------------------------------------------------------- n=16 exhaustive
def test_exhaustive(n, primes, wlist, mrange=None):
    print(f"\n=== EXHAUSTIVE n={n} ===")
    coords = list(range(n))
    subsets = []  # (frozenset, tuple sorted)
    lo = mrange[0] if mrange else 1     # exclude the trivial empty set (m=0)
    hi = mrange[1] if mrange else n
    for r in range(0, n + 1):
        if r < lo or r > hi:
            continue
        for c in itertools.combinations(coords, r):
            subsets.append(c)
    for p in primes:
        g = order_n_element(p, n)
        gp = [pow(g, a, p) for a in range(n)]  # g^a
        for w in wlist:
            d0 = d0_of(w); B = n // d0
            if B < 1:
                continue
            bf_z0 = 0; cond_z0 = 0; total_z0 = 0
            bf_examples = []
            for c in subsets:
                # power sums p_1..p_w
                ok = True
                for j in range(1, w + 1):
                    s = 0
                    for a in c:
                        s += pow(gp[a], j, p)
                    if s % p != 0:
                        ok = False
                        break
                if not ok:
                    continue
                total_z0 += 1
                Ms = set(c)
                if is_block_free(Ms, n, B, d0):
                    bf_z0 += 1
                    if len(bf_examples) < 3:
                        bf_examples.append(tuple(sorted(c)))
                else:
                    cond_z0 += 1
            flag = "  <-- BLOCK-FREE z=0 FOUND (refutes)" if bf_z0 else ""
            print(f" p={p:6d} w={w} d0={d0} B={B}: z0_total={total_z0:6d} "
                  f"condensate={cond_z0:6d} BLOCKFREE={bf_z0}{flag}")
            if bf_examples:
                print("      examples:", bf_examples)

# ---------------------------------------------------------------- MITM (n=32,64)
def test_mitm(n, primes, wlist, half=None, mrange=None, cap_examples=5):
    print(f"\n=== MITM n={n} ===")
    if half is None:
        half = n // 2
    A = list(range(half))          # first half coords
    Bc = list(range(half, n))      # second half coords
    for p in primes:
        g = order_n_element(p, n)
        gp = [pow(g, a, p) for a in range(n)]
        for w in wlist:
            d0 = d0_of(w); Bsz = n // d0
            if Bsz < 1:
                continue
            # enumerate subsets of each half, key by power-sum vector (p_1..p_w) mod p
            def build(coords):
                table = defaultdict(list)
                # precompute per-coord vector (g^{a}, g^{2a}, ..., g^{wa})
                cvec = {a: tuple(pow(gp[a], j, p) for j in range(1, w + 1)) for a in coords}
                for r in range(0, len(coords) + 1):
                    for c in itertools.combinations(coords, r):
                        v = [0] * w
                        for a in c:
                            ca = cvec[a]
                            for j in range(w):
                                v[j] += ca[j]
                        key = tuple(x % p for x in v)
                        table[key].append(c)
                return table
            tA = build(A)
            tB = build(Bc)
            bf_z0 = 0; cond_z0 = 0; total_z0 = 0
            bf_examples = []
            # match: vA + vB == 0  => vB == (-vA)
            for keyA, listA in tA.items():
                negA = tuple((-x) % p for x in keyA)
                if negA not in tB:
                    continue
                listB = tB[negA]
                for cA in listA:
                    for cB in listB:
                        M = cA + cB
                        m = len(M)
                        lo = mrange[0] if mrange else 1
                        hi = mrange[1] if mrange else n
                        if m < lo or m > hi:
                            continue
                        total_z0 += 1
                        Ms = set(M)
                        if is_block_free(Ms, n, Bsz, d0):
                            bf_z0 += 1
                            if len(bf_examples) < cap_examples:
                                bf_examples.append(tuple(sorted(M)))
                        else:
                            cond_z0 += 1
            flag = "  <-- BLOCK-FREE z=0 FOUND (refutes)" if bf_z0 else ""
            print(f" p={p:6d} w={w} d0={d0} B={Bsz}: z0_total={total_z0:8d} "
                  f"condensate={cond_z0:8d} BLOCKFREE={bf_z0}{flag}")
            if bf_examples:
                print("      examples:", bf_examples)

def primes_1modn(n, cap, count=None):
    out = []
    x = 1
    while True:
        x += n
        if isprime(x):
            out.append(x)
        if x > cap:
            break
        if count and len(out) >= count:
            break
    return out

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"

    if mode in ("all", "n16"):
        pr16 = primes_1modn(16, 2000)   # 17, 97, 113, ...
        test_exhaustive(16, pr16, wlist=[1, 2, 3, 4, 5, 6])

    if mode in ("all", "n32"):
        pr32 = primes_1modn(32, 1300)   # p_min=97 up through the p=1249 outlier
        test_mitm(32, pr32, wlist=[2, 3, 4, 5])

    if mode in ("all", "n64"):
        # 32/32 split is 2^32 per half -- infeasible. Restrict subset sizes per half.
        # We instead do a bounded MITM: cap the weight of each half so total m ~ n/2 window
        # around the interesting region, small w only.
        pr64 = primes_1modn(64, 800, count=6)  # p_min=193 and a few more
        test_mitm(64, pr64, wlist=[2, 3], mrange=(2, 64))
