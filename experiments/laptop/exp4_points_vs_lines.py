#!/usr/bin/env python3
r"""EXP4 -- POINTS VS LINES.  Decides proof-shape S2 (points before lines).

QUESTION.  In the secant-arrangement frame the two grand challenges are the
rich-POINTS question (list size = number of t-secant flats through a syndrome)
and the rich-LINES question (MCA).  Theorem 5.2 / the DEEP quotient say rich
lines need rich points.  If, measured across scales,

        (line max CA)  ~  c * (point max list),   c = O(1),

then the geometric proof should be fought at POINTS -- "how many t-secant
flats of a 2-power torsion packet pass through one point of P^(n-k-1)" -- a
classical-flavoured projective question -- and transferred to lines at an O(1)
price.  Point search is ~100x cheaper than line search, so this also unlocks
larger-n scaling runs.

MEASURED per cell: max list over monomial centers / annealed centers / random
centers; max CA over pencils / harvest (short); the ratio line/point; the
COMPOSITION of rich lines (are their close points rich or poor?); and the
Lemma-3 aggregation constant E_alpha|L(alpha)| vs (1/2)min(l, n/A) for the
best center (A = max pairwise agreement, = 1 for k = 2).

FORK (pre-registered):
  - ratio line/point stable O(1) across n = 8, 16, 32, and rich lines are made
    of MANY POOR points (list ~ 1-2 each)  =>  S2 viable only through the
    aggregation lemma; the point problem alone under-prices lines; the proof
    must couple point counts ACROSS the pencil (this is what MCA really is).
  - rich lines pass through rich points (lists >> 1)  =>  S2 in its naive
    form: bound points, transfer, done.
  - point-max scaling with n much slower than line-max  =>  lines are the
    fundamental object and the list challenge is strictly easier than MCA.

RUN:   python3 exp4_points_vs_lines.py            (~15-30 min)
       python3 exp4_points_vs_lines.py --smoke    (~2 min)
REPORT BACK: lines starting with "REPORT|".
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
        w = pow(primitive_root(q), (q - 1) // n, q)
        self.dom = np.array([pow(w, i, q) for i in range(n)], dtype=np.int64)
        c0, c1 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
        self.CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * self.dom[None, :])
                   % q).astype(np.int16)
        self.gchunk = max(4, int(6e7 / (self.CW.shape[0] * n)))

    def mono(self, a):
        return np.array([pow(int(x), a, self.q) for x in self.dom],
                        dtype=np.int64)


def list_size(cell, u, t):
    ag = (cell.CW == np.asarray(u, np.int16)[None, :]).sum(1)
    return int((ag >= cell.n - t).sum())


def list_rows(cell, u, t):
    ag = (cell.CW == np.asarray(u, np.int16)[None, :]).sum(1)
    return np.nonzero(ag >= cell.n - t)[0]


def line_stats(cell, f1, f2, t):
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
    close = np.nonzero(best >= L)[0]
    if len(close) == 0:
        return 0, 0, close
    a1 = cell.CW == f1.astype(np.int16)[None, :]
    a2 = cell.CW == f2.astype(np.int16)[None, :]
    l1 = np.nonzero(a1.sum(1) >= L)[0]
    l2 = np.nonzero(a2.sum(1) >= L)[0]
    pair = any(int((a1[u] & a2[v]).sum()) >= L for u in l1 for v in l2)
    return len(close), (0 if pair else len(close)), close


def anneal_point(cell, t, steps, rng):
    u = np.array([rng.randrange(cell.q) for _ in range(cell.n)], np.int64)
    cur = list_size(cell, u, t)
    best, bu = cur, u.copy()
    for s in range(steps):
        Tp = 1.2 * (0.05 / 1.2) ** (s / steps)
        i = rng.randrange(cell.n)
        old = u[i]
        u[i] = rng.randrange(cell.q)
        val = list_size(cell, u, t)
        if val >= cur or rng.random() < math.exp((val - cur) / Tp):
            cur = val
            if val > best:
                best, bu = val, u.copy()
        else:
            u[i] = old
    return best, bu


def anneal_line(cell, t, f1, f2, steps, rng):
    cur1 = np.asarray(f1, np.int64).copy()
    cur2 = np.asarray(f2, np.int64).copy()
    _, cur, _ = line_stats(cell, cur1, cur2, t)
    best = cur
    for s in range(steps):
        Tp = 1.4 * (0.08 / 1.4) ** (s / steps)
        which, i = rng.randrange(2), rng.randrange(cell.n)
        old = (cur1 if which == 0 else cur2)[i]
        (cur1 if which == 0 else cur2)[i] = rng.randrange(cell.q)
        _, val, _ = line_stats(cell, cur1, cur2, t)
        if val >= cur or rng.random() < math.exp((val - cur) / Tp):
            cur = val
            best = max(best, val)
        else:
            (cur1 if which == 0 else cur2)[i] = old
    return best


def run_cell(q, n, t, rng, psteps, lsteps, lruns):
    t0 = time.time()
    cell = Cell(q, n)
    print(f"\n--- cell q={q} n={n} k=2 t={t} ---")
    # points
    pt_mono, best_a = 0, 2
    for a in range(2, n):
        v = list_size(cell, cell.mono(a), t)
        if v > pt_mono:
            pt_mono, best_a = v, a
    pt_ann, bu = 0, None
    for _ in range(4):
        b, u = anneal_point(cell, t, psteps, rng)
        if b > pt_ann:
            pt_ann, bu = b, u
    pt_rand = max(list_size(cell, np.array([rng.randrange(q)
                                            for _ in range(n)]), t)
                  for _ in range(2000))
    pt_max = max(pt_mono, pt_ann)
    print(f"  points: monomial max {pt_mono} (x^{best_a}), annealed {pt_ann},"
          f" random {pt_rand}   [{time.time() - t0:.0f}s]")

    # Lemma-3 aggregation constant at the best centre
    centre = bu if pt_ann >= pt_mono else cell.mono(best_a)
    rows = list_rows(cell, centre, t)
    if len(rows) >= 2:
        V = cell.CW[rows]                       # (l, n)
        A = max(int((V[i] == V[j]).sum())
                for i in range(len(rows)) for j in range(i))
        spread = float(np.mean([len(set(V[:, c].tolist()))
                                for c in range(n)]))
        bound = 0.5 * min(len(rows), n / max(A, 1))
        print(f"  Lemma-3 at best centre: list {len(rows)}, max pairwise"
              f" agreement A = {A}, measured E|L(alpha)| = {spread:.2f}"
              f" vs bound {bound:.2f}")
    else:
        A, spread, bound = 0, 0.0, 0.0

    # lines: skeleton + short harvest
    sk, skp = 0, (2, 3)
    for a in range(2, n):
        for b in range(2, a):
            _, ca, _ = line_stats(cell, cell.mono(a), cell.mono(b), t)
            if ca > sk:
                sk, skp = ca, (a, b)
    hv = sk
    comp = []
    for r in range(lruns):
        f1, f2 = cell.mono(skp[0]).copy(), cell.mono(skp[1]).copy()
        for _ in range(2):
            which, i = rng.randrange(2), rng.randrange(n)
            (f1 if which == 0 else f2)[i] = rng.randrange(q)
        hv = max(hv, anneal_line(cell, t, f1, f2, lsteps, rng))
    # composition of the skeleton champion: list sizes of its close points
    f1, f2 = cell.mono(skp[0]), cell.mono(skp[1])
    _, _, close = line_stats(cell, f1, f2, t)
    for g in close:
        P = (f1 + int(g) * f2) % q
        comp.append(list_size(cell, P, t))
    comp_mean = float(np.mean(comp)) if comp else 0.0
    comp_max = max(comp) if comp else 0
    ratio = hv / max(pt_max, 1)
    print(f"  lines: skeleton {sk} {skp}, harvest {hv};  line/point ratio"
          f" {ratio:.2f}")
    print(f"  composition of skeleton champion: close-point lists mean"
          f" {comp_mean:.2f}, max {comp_max}   [{time.time() - t0:.0f}s]")
    print(f"REPORT|exp4|q={q}|n={n}|t={t}|ptmono={pt_mono}|ptanneal={pt_ann}"
          f"|ptrand={pt_rand}|lineskel={sk}|lineharvest={hv}"
          f"|ratio={ratio:.3f}|A={A}|spread={spread:.2f}"
          f"|compmean={comp_mean:.2f}|compmax={comp_max}")
    return ratio


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    rng = random.Random(7)
    print("EXP4 POINTS VS LINES -- is MCA an O(1) transfer away from the"
          " list-decoding geometry?")
    rs = []
    if args.smoke:
        rs.append(run_cell(97, 16, 11, rng, 2000, 250, 2))
    else:
        rs.append(run_cell(97, 8, 4, rng, 8000, 1200, 4))
        rs.append(run_cell(97, 16, 11, rng, 20000, 1500, 5))
        rs.append(run_cell(97, 32, 25, rng, 12000, 1200, 4))
        rs.append(run_cell(97, 32, 26, rng, 12000, 1200, 4))
    print("\nREPORT|exp4|SUMMARY|ratios=" +
          ",".join(f"{r:.2f}" for r in rs))
    print("REPORT|exp4|FORK: stable O(1) ratio + poor-point composition =>"
          " prove points, transfer with the aggregation lemma; rich-point"
          " composition => naive S2; drifting ratio => lines fundamental.")


if __name__ == "__main__":
    sys.exit(main())
