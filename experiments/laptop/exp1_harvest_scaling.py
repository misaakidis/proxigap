#!/usr/bin/env python3
r"""EXP1 -- HARVEST SCALING.  Decides proof-shape S3 (basin + harvest bound).

QUESTION.  SYMMETRIZATION_ATTACK found that annealing seeded near the skeleton
beats the best monomial pencil by 1.65x at n = 16 (CA 28 vs 17), because
skeleton lines carry COHERENT near-threshold mass.  Does the harvest factor
H(n) := (search max CA) / (skeleton max CA) grow with n, or stay O(1)?

FORK (pre-registered):
  - H(n) flat or shrinking (H(32) <= H(16) ~ 1.6)  =>  S3 viable: safety
    analysis reduces to skeleton counts x O(1); the banked pin survives.
  - H(n) growing  =>  every pure-monomial attack count (ours and KKH26's)
    underestimates the attack's reach; the banked ceiling 0.49608 moves; the
    elegant proof must price the halo, not just the skeleton.
Also measured per cell: point-max list size (cheap search) for EXP4's ratio.

CELLS (k = 2 throughout so distances are exhaustively computable):
    (q=97,  n=8,  mu_8,  t=4)          -- Johnson edge
    (q=97,  n=16, mu_16, t=11)         -- the banked window cell
    (q=97,  n=32, mu_32, t=25 and 26)  -- beyond Johnson (0.75)
    (q=193, n=64, mu_64, t=54)         -- only with --big (hours)

RUN:   python3 exp1_harvest_scaling.py            (~20-40 min)
       python3 exp1_harvest_scaling.py --big      (adds n=64; several hours)
       python3 exp1_harvest_scaling.py --smoke    (~2 min sanity check)
REPORT BACK: every line starting with "REPORT|".
Requires numpy.
"""
import argparse
import math
import random
import sys
import time

import numpy as np


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


class Cell:
    def __init__(self, q, n):
        self.q, self.n = q, n
        assert (q - 1) % n == 0, "need mu_n in F_q"
        w = pow(primitive_root(q), (q - 1) // n, q)
        self.dom = np.array([pow(w, i, q) for i in range(n)], dtype=np.int64)
        assert len(set(self.dom.tolist())) == n
        c0, c1 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
        self.CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * self.dom[None, :])
                   % q).astype(np.int16)
        self.gchunk = max(4, int(6e7 / (self.CW.shape[0] * n)))

    def mono(self, a):
        return np.array([pow(int(x), a, self.q) for x in self.dom],
                        dtype=np.int64)


def line_ca(cell, f1, f2, t):
    q, n = cell.q, cell.n
    L = n - t
    f1 = np.asarray(f1, np.int64) % q
    f2 = np.asarray(f2, np.int64) % q
    best = np.zeros(q, dtype=np.int32)
    for lo in range(0, q, cell.gchunk):
        g = np.arange(lo, min(lo + cell.gchunk, q), dtype=np.int64)
        P = ((f1[None, :] + g[:, None] * f2[None, :]) % q).astype(np.int16)
        agree = (cell.CW[:, None, :] == P[None, :, :]).sum(axis=2)
        best[lo:lo + len(g)] = agree.max(axis=0)
    n_close = int((best >= L).sum())
    if n_close == 0:
        return 0, 0
    a1 = cell.CW == f1.astype(np.int16)[None, :]
    a2 = cell.CW == f2.astype(np.int16)[None, :]
    l1 = np.nonzero(a1.sum(1) >= L)[0]
    l2 = np.nonzero(a2.sum(1) >= L)[0]
    pair = any(int((a1[u] & a2[v]).sum()) >= L for u in l1 for v in l2)
    return n_close, (0 if pair else n_close)


def point_list(cell, u, t):
    L = cell.n - t
    ag = (cell.CW == np.asarray(u, np.int16)[None, :]).sum(1)
    return int((ag >= L).sum())


def anneal_line(cell, t, f1, f2, steps, rng, t0=1.4, t1=0.08):
    cur1 = np.asarray(f1, np.int64).copy() % cell.q
    cur2 = np.asarray(f2, np.int64).copy() % cell.q
    _, cur = line_ca(cell, cur1, cur2, t)
    best, bpair = cur, (cur1.copy(), cur2.copy())
    for s in range(steps):
        Tp = t0 * (t1 / t0) ** (s / steps)
        which, i = rng.randrange(2), rng.randrange(cell.n)
        old = (cur1 if which == 0 else cur2)[i]
        (cur1 if which == 0 else cur2)[i] = rng.randrange(cell.q)
        _, val = line_ca(cell, cur1, cur2, t)
        if val >= cur or rng.random() < math.exp((val - cur) / Tp):
            cur = val
            if val > best:
                best, bpair = val, (cur1.copy(), cur2.copy())
        else:
            (cur1 if which == 0 else cur2)[i] = old
    return best, bpair


def anneal_point(cell, t, steps, rng):
    u = np.array([rng.randrange(cell.q) for _ in range(cell.n)], np.int64)
    cur = point_list(cell, u, t)
    best = cur
    for s in range(steps):
        Tp = 1.2 * (0.05 / 1.2) ** (s / steps)
        i = rng.randrange(cell.n)
        old = u[i]
        u[i] = rng.randrange(cell.q)
        val = point_list(cell, u, t)
        if val >= cur or rng.random() < math.exp((val - cur) / Tp):
            cur = val
            best = max(best, val)
        else:
            u[i] = old
    return best


def run_cell(q, n, t, steps, aruns, rand_lines, rng):
    t_start = time.time()
    cell = Cell(q, n)
    L = n - t
    vol = sum(math.comb(n, i) * (q - 1) ** i for i in range(t + 1))
    annealed = q * vol / q ** (n - 2)
    johnson = 1 - math.sqrt(2 / n)
    print(f"\n--- cell q={q} n={n} t={t} (delta={t / n:.4f},"
          f" Johnson={johnson:.4f}, annealed/line={annealed:.3f}) ---")

    # skeleton: all monomial pencils
    best_sk, best_pair = 0, None
    for a in range(2, n):
        for b in range(2, a):
            nc, ca = line_ca(cell, cell.mono(a), cell.mono(b), t)
            if ca > best_sk:
                best_sk, best_pair = ca, (a, b)
    print(f"  skeleton max CA = {best_sk}  at pencil {best_pair}"
          f"   [{time.time() - t_start:.0f}s]")

    # random baseline
    rmax, rsum = 0, 0
    for _ in range(rand_lines):
        f1 = np.array([rng.randrange(q) for _ in range(n)], np.int64)
        f2 = np.array([rng.randrange(q) for _ in range(n)], np.int64)
        _, ca = line_ca(cell, f1, f2, t)
        rmax, rsum = max(rmax, ca), rsum + ca
    print(f"  random lines ({rand_lines}): max {rmax},"
          f" mean {rsum / rand_lines:.3f}   [{time.time() - t_start:.0f}s]")

    # harvest: anneal from perturbed-skeleton seeds (+1 random seed)
    hbest = best_sk
    for r in range(aruns):
        if r < aruns - 1 and best_pair is not None:
            f1, f2 = cell.mono(best_pair[0]), cell.mono(best_pair[1])
            for _ in range(2):
                which, i = rng.randrange(2), rng.randrange(n)
                (f1 if which == 0 else f2)[i] = rng.randrange(q)
        else:
            f1 = np.array([rng.randrange(q) for _ in range(n)], np.int64)
            f2 = np.array([rng.randrange(q) for _ in range(n)], np.int64)
        b, _ = anneal_line(cell, t, f1, f2, steps, rng)
        hbest = max(hbest, b)
        print(f"    anneal run {r + 1}/{aruns}: best {b}"
              f"   [{time.time() - t_start:.0f}s]")

    # points (cheap)
    pt_sk = max(point_list(cell, cell.mono(a), t) for a in range(2, n))
    pt_an = max(anneal_point(cell, t, min(20000, steps * 12), rng)
                for _ in range(3))
    H = hbest / max(best_sk, 1)
    print(f"  point-max list: skeleton {pt_sk}, annealed {pt_an}")
    print(f"REPORT|exp1|q={q}|n={n}|t={t}|skel={best_sk}|harvest={hbest}"
          f"|H={H:.3f}|randmax={rmax}|randmean={rsum / rand_lines:.3f}"
          f"|annealed={annealed:.3f}|ptskel={pt_sk}|ptanneal={pt_an}")
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--big", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    rng = random.Random(20260814)
    print("EXP1 HARVEST SCALING -- fork: H(n) growing vs flat.")
    Hs = []
    if args.smoke:
        Hs.append(("n=8", run_cell(97, 8, 4, 200, 3, 300, rng)))
        Hs.append(("n=16", run_cell(97, 16, 11, 250, 3, 300, rng)))
    else:
        Hs.append(("n=8", run_cell(97, 8, 4, 1200, 7, 2000, rng)))
        Hs.append(("n=16", run_cell(97, 16, 11, 1500, 7, 2000, rng)))
        Hs.append(("n=32,t=25", run_cell(97, 32, 25, 1200, 6, 1000, rng)))
        Hs.append(("n=32,t=26", run_cell(97, 32, 26, 1200, 6, 1000, rng)))
        if args.big:
            Hs.append(("n=64", run_cell(193, 64, 54, 700, 4, 300, rng)))
    print("\nREPORT|exp1|SUMMARY|" +
          "|".join(f"{k}:H={v:.3f}" for k, v in Hs))
    print("REPORT|exp1|FORK: H growing with n => halo must be priced,"
          " banked ceiling at risk; H flat => S3 (basin + O(1) harvest).")


if __name__ == "__main__":
    sys.exit(main())
