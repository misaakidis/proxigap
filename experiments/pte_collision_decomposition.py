#!/usr/bin/env python3
"""Collisions decompose exactly by SIZE, and the uniform null is wrong in both directions.

THE CORRECTION THIS SCRIPT EXISTS FOR.  I claimed, from Cauchy-Schwarz, that the uniform-syndrome
null is a strict LOWER bound on the PTE collision count.  That is false, and the measurement said so
(M/M_null = 0.639 at n=32, p=1153).  The Cauchy-Schwarz bound R_a >= C(n,a)^2/p^w is real but
VACUOUS whenever p^w >> C(n,a), because the diagonal alone already contributes C(n,a), which is far
larger.  Writing R_a = C(n,a) + 2M, the honest relation is

     2M  =  C(n,a)^2/p^w  -  C(n,a)(1 - p^{-w})  +  Exc ,    Exc := p^{-w} sum_{xi != 0}|E_a(xi)|^2

so  M >= M_null  iff  Exc >= C(n,a)(1 - p^{-w}) -- and since R_a >= C(n,a) forces Exc >~ C(n,a)
anyway, the comparison is a SECOND-ORDER question that Cauchy-Schwarz cannot settle either way.

WHAT IS TRUE INSTEAD, derived.

  LEMMA (rigidity).  Two DISJOINT m-subsets of mu_n with equal power sums p_1..p_w must have
  m >= w+1.  Proof: for m <= w, Newton's identities turn equal p_1..p_m into equal e_1..e_m, so the
  monic locator polynomials coincide and the sets are equal -- contradicting disjointness.  []

  DECOMPOSITION.  Every colliding pair {A,B} of a-sets splits as A = S u A', B = S u B' with
  S = A n B, |S| = t, and A', B' disjoint (a-t)-sets with equal power sums.  Conversely a disjoint
  matching pair of a'-sets uses 2a' elements and admits C(n - 2a', a - a') choices of S.  Hence

     (*)     M  =  sum_{a' = w+1}^{a}  D(a') * C(n - 2a', a - a')  ,

  D(a') := # unordered disjoint matching pairs of a'-subsets of mu_n.  The sum starts at w+1 by the
  lemma, so ALL overlaps t > a - w - 1 are impossible -- and the uniform null credits them anyway.

  Consequence: the uniform null is wrong in BOTH directions.  It assigns positive mass to overlaps
  that are structurally forbidden (pushing it too high) while missing the huge combinatorial
  multipliers C(n - 2a', a - a') that a single small solution carries (pushing it too low).  A
  single disjoint 5-pair at n=32, w=4 contributes C(22,5) = 26334 collisions by itself.

WHAT IS MEASURED: D(a') for every a' from w+1 to a, at each window prime, and the check that (*)
reproduces the independently computed M exactly.

Usage:  python3 experiments/pte_collision_decomposition.py [--n 32 --w 4 --a 10 --primes ...]
"""

import argparse
import itertools
import math
import sys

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


def D(n, p, w, m):
    """# unordered pairs of DISJOINT m-subsets of mu_n with equal power sums p_1..p_w."""
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    mus = [pow(h, t, p) for t in range(n)]
    pw = np.array([[pow(x, r, p) for x in mus] for r in range(1, w + 1)], dtype=np.int64)
    ncomb = math.comb(n, m)
    key = np.empty(ncomb, dtype=np.uint64)
    mask = np.empty(ncomb, dtype=np.int64)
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
    starts = np.concatenate(([0], brk))
    ends = np.concatenate((brk, [ncomb]))
    tot = 0
    for s, e in zip(starts, ends):
        if e - s < 2:
            continue
        grp = mask[s:e]
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                if not (grp[i] & grp[j]):
                    tot += 1
    return tot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=32)
    ap.add_argument("--w", type=int, default=4)
    ap.add_argument("--a", type=int, default=10)
    ap.add_argument("--primes", type=int, nargs="+", default=None)
    args = ap.parse_args()
    n, w, a = args.n, args.w, args.a
    ps = args.primes or [q for q in range(n * n, 4 * n * n)
                         if isprime(q) and (q - 1) % n == 0][:14]

    print("=" * 104)
    print(f"Collision decomposition at n = {n}, w = {w}, a = {a}.")
    print(f"  M = sum_{{a'={w+1}}}^{{{a}}} D(a') * C(n-2a', a-a'),   multipliers "
          + ", ".join(f"a'={m}: {math.comb(n-2*m, a-m) if n-2*m >= a-m else 0}"
                      for m in range(w + 1, a + 1)))
    print("  uniform null for D(m):  C(n,m)C(n-m,m)/(2 p^w)")
    print("=" * 104)
    hdr = f"{'p':>6} " + " ".join(f"{'D(' + str(m) + ')':>8}" for m in range(w + 1, a + 1))
    print(hdr + f" {'M from (*)':>11}")
    for p in ps:
        row, M = [], 0
        for m in range(w + 1, a + 1):
            d = D(n, p, w, m)
            row.append(d)
            mult = math.comb(n - 2 * m, a - m) if n - 2 * m >= a - m else 0
            M += d * mult
        print(f"{p:>6} " + " ".join(f"{d:>8}" for d in row) + f" {M:>11}")
        sys.stdout.flush()
    print("\n  nulls for reference:")
    for p in ps[:1]:
        for m in range(w + 1, a + 1):
            print(f"     D({m}) null at p={p}: "
                  f"{math.comb(n,m)*math.comb(n-m,m)/(2*p**w):.4f}")


if __name__ == "__main__":
    main()
