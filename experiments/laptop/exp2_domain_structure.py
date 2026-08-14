#!/usr/bin/env python3
r"""EXP2 -- DOMAIN STRUCTURE.  Decides proof-shape S4 (genericity default +
subgroup ledger).

QUESTION.  The from-scratch frame says: the marks of the secant arrangement
are a 2-POWER TORSION PACKET, and all excess line-richness (above the annealed
budget) is manufactured by its subgroup structure.  Random-position marks are
budget-capped -- which is the toy-scale face of the random-domain capacity
theorems (AGL24 Thm 1.1, GG25 Thm 5.15).  Test by swapping ONLY the domain at
the fixed cell (q=97, n=16, k=2, t=11) and re-measuring max line richness:

  D1 mu16          the torsion packet (banked: skeleton 17, harvest 28)
  D2 c*mu16        a coset of it (must match D1 exactly -- gauge check)
  D3 mu8 + random  half packet, half glass
  D4 random x6     six iid 16-subsets of F_97^*
  D5 AP x4         arithmetic progressions (additive structure control)
  D6 two mu8-cosets  a "bicrystal" (subgroup structure, not a subgroup)
  D7 GP in mu48    geometric progression of length 16, ratio of order 48 --
                   multiplicative structure WITHOUT being (near) a subgroup

FORK (pre-registered):
  - D1 = D2 >> D3 > D4 ~ annealed, and D7 well below D1  =>  S4 confirmed:
    excess <= subgroup structure; the elegant proof should prove the generic
    cap elementarily and enumerate the subgroup ledger.
  - D4 or D5 or D7 rivals D1  =>  the excess is NOT a subgroup phenomenon;
    S4 dies and the arrangement is rich for a deeper reason.
Also: histogram of random-line CA at each domain vs Poisson(annealed) -- the
two-population (gas + crystal) check at the line level.

RUN:   python3 exp2_domain_structure.py           (~30-60 min)
       python3 exp2_domain_structure.py --smoke   (~3 min)
REPORT BACK: lines starting with "REPORT|".
"""
import argparse
import math
import random
import sys
import time

import numpy as np

Q = 97
N, T = 16, 11
L = N - T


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
    def __init__(self, dom, q=Q):
        self.q = q
        self.dom = np.asarray(dom, dtype=np.int64)
        assert len(set(self.dom.tolist())) == N and 0 not in dom
        c0, c1 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
        self.CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * self.dom[None, :])
                   % q).astype(np.int16)

    def mono(self, a):
        return np.array([pow(int(x), a, self.q) for x in self.dom],
                        dtype=np.int64)


def line_ca(cell, f1, f2):
    q = cell.q
    f1 = np.asarray(f1, np.int64) % q
    f2 = np.asarray(f2, np.int64) % q
    g = np.arange(q, dtype=np.int64)
    P = ((f1[None, :] + g[:, None] * f2[None, :]) % q).astype(np.int16)
    agree = (cell.CW[:, None, :] == P[None, :, :]).sum(axis=2)
    n_close = int((agree.max(axis=0) >= L).sum())
    if n_close == 0:
        return 0, 0
    a1 = cell.CW == f1.astype(np.int16)[None, :]
    a2 = cell.CW == f2.astype(np.int16)[None, :]
    l1 = np.nonzero(a1.sum(1) >= L)[0]
    l2 = np.nonzero(a2.sum(1) >= L)[0]
    pair = any(int((a1[u] & a2[v]).sum()) >= L for u in l1 for v in l2)
    return n_close, (0 if pair else n_close)


def anneal(cell, f1, f2, steps, rng, t0=1.4, t1=0.08):
    cur1 = np.asarray(f1, np.int64).copy() % cell.q
    cur2 = np.asarray(f2, np.int64).copy() % cell.q
    _, cur = line_ca(cell, cur1, cur2)
    best = cur
    for s in range(steps):
        Tp = t0 * (t1 / t0) ** (s / steps)
        which, i = rng.randrange(2), rng.randrange(N)
        old = (cur1 if which == 0 else cur2)[i]
        (cur1 if which == 0 else cur2)[i] = rng.randrange(cell.q)
        _, val = line_ca(cell, cur1, cur2)
        if val >= cur or rng.random() < math.exp((val - cur) / Tp):
            cur = val
            best = max(best, val)
        else:
            (cur1 if which == 0 else cur2)[i] = old
    return best


def measure(tag, dom, rng, steps, aruns, rand_lines, q=Q):
    t0 = time.time()
    cell = Cell(dom, q)
    # skeleton family: powers of x evaluated on this domain
    best_sk, best_pair = 0, (2, 3)
    for a in range(2, N):
        for b in range(2, a):
            _, ca = line_ca(cell, cell.mono(a), cell.mono(b))
            if ca > best_sk:
                best_sk, best_pair = ca, (a, b)
    hist = {}
    rmax = 0
    for _ in range(rand_lines):
        f1 = np.array([rng.randrange(q) for _ in range(N)], np.int64)
        f2 = np.array([rng.randrange(q) for _ in range(N)], np.int64)
        _, ca = line_ca(cell, f1, f2)
        hist[ca] = hist.get(ca, 0) + 1
        rmax = max(rmax, ca)
    hbest = best_sk
    for r in range(aruns):
        if r % 2 == 0:
            f1, f2 = cell.mono(best_pair[0]), cell.mono(best_pair[1])
            for _ in range(2):
                which, i = rng.randrange(2), rng.randrange(N)
                (f1 if which == 0 else f2)[i] = rng.randrange(q)
        else:
            f1 = np.array([rng.randrange(q) for _ in range(N)], np.int64)
            f2 = np.array([rng.randrange(q) for _ in range(N)], np.int64)
        hbest = max(hbest, anneal(cell, f1, f2, steps, rng))
    tail = {c: hist.get(c, 0) for c in range(3, max(hist) + 1) if hist.get(c, 0)}
    print(f"  {tag:>14}: skeleton {best_sk} (pencil {best_pair}), harvest"
          f" {hbest}, random max {rmax}, tail>=3 {tail}"
          f"   [{time.time() - t0:.0f}s]")
    print(f"REPORT|exp2|{tag}|skel={best_sk}|harvest={hbest}|randmax={rmax}"
          f"|tail={tail}")
    return best_sk, hbest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    rng = random.Random(31)
    steps = 300 if args.smoke else 1400
    aruns = 2 if args.smoke else 6
    rand_lines = 200 if args.smoke else 1500
    g = primitive_root(Q)                      # 5 for q = 97
    vol = sum(math.comb(N, i) * (Q - 1) ** i for i in range(T + 1))
    print(f"EXP2 DOMAIN STRUCTURE at (q={Q}, n={N}, k=2, t={T});"
          f" annealed/line = {Q * vol / Q ** (N - 2):.3f}")

    w16 = pow(g, (Q - 1) // 16, Q)
    mu16 = [pow(w16, i, Q) for i in range(16)]
    w8 = pow(g, (Q - 1) // 8, Q)
    mu8 = [pow(w8, i, Q) for i in range(8)]

    doms = [("D1 mu16", mu16)]
    c = pow(g, 5, Q)                            # not in mu16
    doms.append(("D2 coset", [(c * x) % Q for x in mu16]))
    others = [x for x in range(1, Q) if x not in mu8]
    doms.append(("D3 half", mu8 + rng.sample(others, 8)))
    nd4 = 2 if args.smoke else 6
    for i in range(nd4):
        doms.append((f"D4 rand{i}", rng.sample(range(1, Q), 16)))
    nd5 = 1 if args.smoke else 4
    for i in range(nd5):
        while True:
            a0, d = rng.randrange(1, Q), rng.randrange(1, Q)
            ap_ = [(a0 + j * d) % Q for j in range(16)]
            if 0 not in ap_ and len(set(ap_)) == 16:
                break
        doms.append((f"D5 AP{i}", ap_))
    c2 = pow(g, 3, Q)
    doms.append(("D6 bicrystal", mu8 + [(c2 * x) % Q for x in mu8]))
    r48 = pow(g, 2, Q)                          # order 48
    doms.append(("D7 GP48", [pow(r48, i, Q) for i in range(16)]))
    doms = [(t, d, Q) for t, d in doms]

    # CLEAN-FIELD CONTROLS.  At q = 97, q-1 = 96 is smooth, so power maps on
    # ANY domain leak the ambient C_96 subgroup structure (x^48 = +-1 etc.):
    # the D4/D5/D7 controls above are contaminated.  q = 107 has
    # q-1 = 2*53, so F_107^* has no small subgroups beyond +-1 -- the honest
    # random-position control lives there.
    Q2 = 107
    nd8 = 1 if args.smoke else 5
    for i in range(nd8):
        doms.append((f"D8 rand107-{i}", rng.sample(range(1, Q2), 16), Q2))
    if not args.smoke:
        for i in range(2):
            while True:
                a0, d = rng.randrange(1, Q2), rng.randrange(1, Q2)
                ap2 = [(a0 + j * d) % Q2 for j in range(16)]
                if 0 not in ap2 and len(set(ap2)) == 16:
                    break
            doms.append((f"D9 AP107-{i}", ap2, Q2))

    if args.smoke:
        keep = ("D1", "D4 rand0", "D6", "D8")
        doms = [d for d in doms if d[0].startswith(keep)]
    res = {}
    for tag, dom, qq in doms:
        res[tag] = measure(tag, dom, rng, steps, aruns, rand_lines, q=qq)
    print("\nREPORT|exp2|SUMMARY|" +
          "|".join(f"{k}:{v[0]}/{v[1]}" for k, v in res.items())
          + "   (skeleton/harvest per domain)")
    print("REPORT|exp2|FORK: the DECISIVE random control is D8 (q=107,"
          " q-1 = 2*53, no subgroup leakage).  D1=D2 >> D8 => S4 (excess <="
          " multiplicative structure, incl. the ambient C_(q-1)); D8 rivaling"
          " D1 kills S4.  D6 bicrystal >> D1 (seen in smoke) says coset UNIONS"
          " out-richen the subgroup itself -- report its full-scale value.")


if __name__ == "__main__":
    sys.exit(main())
