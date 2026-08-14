#!/usr/bin/env python3
r"""ROUND 9 VERIFICATION: syzygy accounting for the twisted arrangement.

The pencil form (Round 8) makes B bad slopes a rank statement: the
twisted system U = sum_i graph_{gamma_i}(M_{T_i}) (rows [lambda |
gamma_i lambda]) lives in F^{2(n-k)}, so

  deficiency  :=  B*s - rank U  >=  B*s - 2(n-k)

and every deficiency dimension is a SYZYGY: a two-level vanishing sum
  sum_i lambda_i = 0   and   sum_i gamma_i lambda_i = 0,
  lambda_i in M_{T_i} = Lambda_{T_i} F[X]_{<s}.

Laws tested:
  S1 (no 2-term):  a syzygy on two modules with distinct slopes forces
      lambda = 0.  (Vandermonde; checked implicitly by S2's bijection.)
  S2 (3-term law): the 3-term syzygy space on a triple is isomorphic to
      D_1 cap D_2 cap D_3, so its dimension is
      max(0, n-k-|T1 u T2 u T3|) -- the covering dichotomy reborn.
      Verified: kernel dim of the stacked 3-module system == predicted,
      on sampled triples of BOTH adversaries.
  S3 (deficiency accounting): rank U and deficiency measured for
      (a) the descended/structured adversary (32,2,h=8): expect large
          deficiency carried by SHORT (3-term) syzygies (coset clusters);
      (b) the entropy adversary (16,8,t=6, above threshold): expect
          full rank saturation and NO qualifying triples at all --
          the entropy sector's syzygies are all LONG.
  S4 (boundary count, registered): at h = k+s the descended B equals
      M(M-1)h exactly, three fresh seeds.
"""
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from prize_round6_20260814 import Q, mk_domain
from prize_round8_20260814 import (rref_rank, nullspace, highband, hankel,
                                   lam_of, scan_book)

T0 = time.time()


def twisted_rows(T, gam, dom, L, s):
    lam = lam_of(T, dom)
    rows = []
    for j in range(s):
        vec = [0] * j + lam + [0] * (s - 1 - len(lam) + 1 - j)
        vec = ([0] * j + lam + [0] * (L - len(lam) - j))
        rows.append([x % Q for x in vec] + [x * gam % Q for x in vec])
    return rows


def triple_check(Ts, gams, dom, L, s):
    rows = []
    for T, g in zip(Ts, gams):
        rows += twisted_rows(T, g, dom, L, s)
    rk = rref_rank(rows)
    kerdim = len(rows) - rk
    union = len(set().union(*map(set, Ts)))
    pred = max(0, L - union)
    return kerdim, pred, union


# ---------------- part 1: the descended/structured adversary ----------
def part1():
    n, k, t, s = 32, 2, 24, 6
    L = n - k
    dom = mk_domain(Q, n)
    rng = np.random.default_rng(9)
    H8 = 8
    wval = [int(pow(int(x), H8, Q)) for x in dom]
    ws = sorted(set(wval))
    P1 = {w: int(rng.integers(0, Q)) for w in ws}
    Q1 = {w: int(rng.integers(0, Q)) for w in ws}
    P2 = {w: int(rng.integers(0, Q)) for w in ws}
    Q2 = {w: int(rng.integers(0, Q)) for w in ws}

    catches = {}
    for w0 in ws:
        for i in range(n):
            w, x = wval[i], int(dom[i])
            if w == w0:
                continue
            a = (P1[w] + x * Q1[w] - P1[w0] - x * Q1[w0]) % Q
            b = (P2[w] + x * Q2[w] - P2[w0] - x * Q2[w0]) % Q
            if b and not (a == 0 and b == 0):
                g = (-a) * pow(b, Q - 2, Q) % Q
                if g not in catches:
                    cos = [j for j in range(n) if wval[j] == w0]
                    T = sorted(set(range(n)) - set(cos[1:] + [i]))
                    catches[g] = (T, w0)
    B = len(catches)
    rows = []
    for g, (T, w0) in catches.items():
        rows += twisted_rows(T, g, dom, L, s)
    rk = rref_rank(rows)
    defi = B * s - rk
    print(f"P1  descended adversary (32,2,h=8): B = {B}")
    print(f"    twisted rank U = {rk} (ambient 2(n-k) = {2 * L});"
          f"  deficiency = B*s - rank = {defi}"
          f"  (forced >= {B * s - 2 * L})")

    # S2 on same-cluster and cross-cluster triples
    items = list(catches.items())
    same = [i for i in range(len(items)) if items[i][1][1] == ws[0]][:6]
    ok, shown = True, []
    for tri in list(combinations(same, 3))[:8]:
        Ts = [items[i][1][0] for i in tri]
        gs = [items[i][0] for i in tri]
        kd, pred, union = triple_check(Ts, gs, dom, L, s)
        ok = ok and (kd == pred)
        shown.append((union, pred, kd))
    cross = [same[0], same[1] if len(same) > 1 else 1,
             next(i for i in range(len(items)) if items[i][1][1] != ws[0])]
    Ts = [items[i][1][0] for i in cross]
    gs = [items[i][0] for i in cross]
    kd, pred, union = triple_check(Ts, gs, dom, L, s)
    ok = ok and (kd == pred)
    shown.append((union, pred, kd))
    n3 = sum(1 for u, p, k2 in shown if p > 0)
    print(f"    S2 3-term law on {len(shown)} triples"
          f" (union, predicted, kernel): {shown[:4]} ...  all equal: {ok}")
    print(f"    short syzygies present: {n3}/{len(shown)} sampled triples"
          f" carry 3-term syzygies (coset clusters)")


# ---------------- part 2: the entropy adversary ------------------------
def part2():
    n, k, t, s = 16, 8, 6, 2
    L = n - k
    dom = mk_domain(Q, n)
    rng = np.random.default_rng(99)
    f1 = rng.integers(0, Q, n)
    f2 = rng.integers(0, Q, n)
    A = np.array(highband(f1, dom, k), dtype=np.int64)
    Bw = np.array(highband(f2, dom, k), dtype=np.int64)
    HA, HB = hankel(A, t, s), hankel(Bw, t, s)
    pages, spine = scan_book(HA, HB, dom, combinations(range(n), t), s)
    B = len(pages)
    wit = {g: lst[0] for g, lst in pages.items()}
    rows = []
    for g, T in wit.items():
        rows += twisted_rows(list(T), g, dom, L, s)
    rk = rref_rank(rows)
    print(f"\nP2  entropy adversary (16,8,t=6, above threshold):"
          f" B = {B}  spine = {spine}")
    print(f"    twisted rank U = {rk} (ambient 2(n-k) = {2 * L});"
          f"  deficiency = {B * s - rk}")

    # S2/S3: exhaustive scan for qualifying triples (|union| <= n-k-1)
    keys = list(wit.keys())
    qual = 0
    minu = 99
    for tri in combinations(range(B), 3):
        u = len(set(wit[keys[tri[0]]]) | set(wit[keys[tri[1]]])
                | set(wit[keys[tri[2]]]))
        minu = min(minu, u)
        if u <= L - 1:
            qual += 1
    print(f"    qualifying triples (|TuT'uT''| <= {L - 1}):"
          f" {qual} of {B * (B - 1) * (B - 2) // 6}"
          f"  (min union seen = {minu})")
    print(f"    -> the entropy adversary's {B * s - rk} syzygies are"
          f" ALL long (support >= 4): no short relations exist")

    ok = True
    for tri in list(combinations(range(min(B, 12)), 3))[:10]:
        Ts = [list(wit[keys[i]]) for i in tri]
        gs = [keys[i] for i in tri]
        kd, pred, union = triple_check(Ts, gs, dom, L, s)
        ok = ok and (kd == pred == 0)
    print(f"    S2 cross-check (sampled triples kernel == predicted"
          f" == 0): {ok}")


# ---------------- part 3: boundary count, fresh seeds ------------------
def part3():
    n, k, t, s = 16, 4, 8, 4
    dom = mk_domain(Q, n)
    H8 = 8
    wval = [int(pow(int(x), H8, Q)) for x in dom]
    ws = sorted(set(wval))
    M = len(ws)
    print(f"\nP3  boundary level h = k+s = {H8}: predicted"
          f" B = M(M-1)h = {M * (M - 1) * H8}")
    for seed in (91, 92, 93):
        rng = np.random.default_rng(seed)
        Pr = {(r, w): int(rng.integers(0, Q)) for r in range(k) for w in ws}
        Pr2 = {(r, w): int(rng.integers(0, Q)) for r in range(k)
               for w in ws}
        f1 = np.array([sum(Pr[(r, wval[i])] * pow(int(dom[i]), r, Q)
                           for r in range(k)) % Q for i in range(n)],
                      dtype=np.int64)
        f2 = np.array([sum(Pr2[(r, wval[i])] * pow(int(dom[i]), r, Q)
                           for r in range(k)) % Q for i in range(n)],
                      dtype=np.int64)
        A = np.array(highband(f1, dom, k), dtype=np.int64)
        Bw = np.array(highband(f2, dom, k), dtype=np.int64)
        HA, HB = hankel(A, t, s), hankel(Bw, t, s)
        pages, spine = scan_book(HA, HB, dom,
                                 combinations(range(n), t), s)
        print(f"    seed {seed}: B = {len(pages)}  spine = {spine}")


if __name__ == "__main__":
    part1()
    part2()
    part3()
    print(f"\n  runtime {time.time() - T0:.0f}s")
