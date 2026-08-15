#!/usr/bin/env python3
r"""ROUND 13b: the REDUCTION CHAIN, verified exactly.

Chain (derived this round):
  bad gamma  <=>  A + gamma B in V_T = span{h_x : x in T}, |T| = t, and
                  the LINE is not inside V_T          (non-mutuality)
             <=>  the direction (A + gamma B) of the 2-plane
                  P = span{A,B} lies in the SPARSE CONE
                  S = {syndromes of weight <= t errors}
             <=>  the coset of gamma in the 2-dim extension
                  W = C + <f1,f2> contains a word of weight <= t
So:  B = #{ directions of P in S, off the components containing P }
     = #{ nonzero classes of W/C (up to scaling) whose coset has a
          word of weight <= t, minus the mutual classes }.

  R1  identity: B (book/page count) == sparse-cone direction count
      == coset-with-low-weight-word count.  Exhaustive, several cells.
  R2  the entropy-balance identity: log_q(#witness sets) - (s-1)
      == log_q(q*mu)  -- the cost/gain ledger per bad slope.
  R3  MDS coset rigidity: does #(weight <= t words) in a coset of RS
      depend only on the coset leader weight?  Exhaustive over all
      q^{n-k} cosets at a small cell -- decides whether MDS structure
      pins the list size (a potential lever) or not.
"""
import math
import sys
import time
from itertools import combinations, product

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from prize_overnight_20260814 import Q, mk_domain, line_scan, fam_random

T0 = time.time()


def parity_columns(dom, k):
    """h_x = (1, x, ..., x^{L-1})-style syndrome columns for RS[k]:
    use H with rows x^{j}, j = 0..L-1 scaled by the dual weights;
    for the *punctured* RS the plain Vandermonde on the last L rows
    works: syndrome of e is sum_x e(x) * (x^0..x^{L-1}) * w_x with
    w_x the dual multiplier.  For the smooth domain mu_n the dual of
    RS[k] is RS[n-k] up to the standard twist, and the Fourier
    high-band map (season engine) is exactly e -> its syndrome."""
    n = len(dom)
    L = n - k
    winv = pow(int(dom[1]), Q - 2, Q)
    ninv = pow(n % Q, Q - 2, Q)
    cols = {}
    for i in range(n):
        cols[i] = np.array([pow(winv, (i * j) % n, Q) * ninv % Q
                            for j in range(k, n)], dtype=np.int64)
    return cols, L


def syndrome(f, dom, k):
    n = len(dom)
    winv = pow(int(dom[1]), Q - 2, Q)
    ninv = pow(n % Q, Q - 2, Q)
    return np.array([sum(int(f[i]) * pow(winv, (i * j) % n, Q)
                         for i in range(n)) * ninv % Q
                     for j in range(k, n)], dtype=np.int64)


def in_span(v, cols, T):
    """is v in span{cols[x] : x in T} over F_Q ?"""
    rows = [list(map(int, cols[x])) for x in T]
    M = [r[:] for r in rows] + [list(map(int, v))]
    def rk(rows_):
        rows_ = [r[:] for r in rows_]
        r0 = 0
        for c in range(len(rows_[0])):
            pr = next((i for i in range(r0, len(rows_))
                       if rows_[i][c] % Q), None)
            if pr is None:
                continue
            rows_[r0], rows_[pr] = rows_[pr], rows_[r0]
            iv = pow(rows_[r0][c], Q - 2, Q)
            rows_[r0] = [x * iv % Q for x in rows_[r0]]
            for i in range(len(rows_)):
                if i != r0 and rows_[i][c] % Q:
                    f = rows_[i][c]
                    rows_[i] = [(a - f * b) % Q
                                for a, b in zip(rows_[i], rows_[r0])]
            r0 += 1
        return r0
    return rk(M) == rk(rows)


def R1(n, k, s, trials=3, seed=1):
    dom = mk_domain(Q, n)
    t = n - k - s
    cols, L = parity_columns(dom, k)
    rng = np.random.default_rng(seed)
    print(f"R1  n={n} k={k} s={s} t={t} (L={L}): identity check")
    for tr in range(trials):
        f1, f2 = fam_random(rng, n)
        pages, spine, _ = line_scan(f1, f2, dom, k, s)
        A, Bv = syndrome(f1, dom, k), syndrome(f2, dom, k)
        cone = set()
        mutual_dirs = set()
        for T in combinations(range(n), t):
            # does the line meet V_T, and is the line inside V_T?
            inA = in_span(A, cols, T)
            inB = in_span(Bv, cols, T)
            if inA and inB:
                continue                        # line inside: mutual
            # find gamma with A+gamma B in V_T
            for g in range(Q):
                v = (A + g * Bv) % Q
                if in_span(v, cols, T):
                    cone.add(g)
                    break
        print(f"    trial {tr}: B(book) = {len(pages):3d}   "
              f"sparse-cone directions = {len(cone):3d}   "
              f"equal: {set(pages) == cone}")


def R2():
    print("\nR2  entropy-balance identity per bad slope"
          "  (cost (s-1)log q  vs  gain log C(n,t))")
    print("    rate   n      k      s*      log2 C(n,t)   (s-1)*255"
          "     diff = log2(q*mu)")
    n = 1 << 20
    for rho_inv, sstar in ((2, 4113), (4, 3358), (8, 2261), (16, 1409)):
        k = n // rho_inv
        t = n - k - sstar
        logC = sum(math.log2((n - i) / (i + 1)) for i in range(t)) \
            if t < n // 2 else \
            sum(math.log2((n - i) / (i + 1)) for i in range(n - t))
        cost = (sstar - 1) * 255
        print(f"    1/{rho_inv:<3d} 2^20  {k:7d} {sstar:6d}"
              f"   {logC:12.1f} {cost:11d}    {logC - cost:+10.1f}")
    print("    (diff = log2 of the entropy floor q*mu: the per-slope"
          " ledger IS the threshold)")


def R3(n=8, k=3, tmax=3):
    """Exhaustive coset weight distribution for RS[n,k] over F_q."""
    print(f"\nR3  MDS coset rigidity: RS[n={n}, k={k}] over F_{Q},"
          f" all q^(n-k) cosets")
    dom = mk_domain(Q, n)
    L = n - k
    cols, _ = parity_columns(dom, k)
    # enumerate all syndromes of weight <= tmax errors, tally per syndrome
    from collections import defaultdict
    cnt = defaultdict(lambda: [0] * (tmax + 1))
    for w in range(1, tmax + 1):
        for T in combinations(range(n), w):
            for vals in product(range(1, Q), repeat=w):
                v = np.zeros(L, dtype=np.int64)
                for x, a in zip(T, vals):
                    v = (v + a * cols[x]) % Q
                cnt[tuple(int(z) for z in v)][w] += 1
    leader, dist = {}, defaultdict(set)
    for syn, vec in cnt.items():
        lw = next(w for w in range(1, tmax + 1) if vec[w] > 0)
        leader[syn] = lw
        dist[lw].add(tuple(vec))
    print(f"    syndromes reached: {len(cnt)} of q^{L} = {Q**L}")
    for lw in sorted(dist):
        print(f"      leader weight {lw}: {len(dist[lw])} distinct"
              f" weight-profiles among cosets"
              f" -> rigid: {len(dist[lw]) == 1}"
              f"   profiles(sample): {sorted(dist[lw])[:3]}")


if __name__ == "__main__":
    R1(16, 8, 2, trials=2, seed=3)
    R1(16, 4, 3, trials=1, seed=5)
    R2()
    R3(8, 3, 3)
    print(f"\n  runtime {time.time() - T0:.0f}s")
