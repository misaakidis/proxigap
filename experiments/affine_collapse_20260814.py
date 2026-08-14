#!/usr/bin/env python3
r"""PUSHING THE COLLAPSE PAST 3t: the covering dichotomy and the triple census.

Theorem III collapsed all divided differences under 3t <= n-k, because a
triple intersection of size >= k forces the second divided difference (a
codeword) to vanish.  Restated contrapositively:

  COVERING DICHOTOMY.  For any three bad slopes, EITHER all three pairwise
  divided differences agree (the triple is "monochromatic", i.e. the three
  slopes lie in one clique) OR the three witness sets COVER at least
  d = n-k+1 coordinates:   |T_i u T_j u T_l| >= d.

3t <= n-k is only the worst case of the second branch.  But the T's live in
[n] and their sizes total <= Bt, so they are forced to overlap: the AVERAGE
union of three of them is at most n(1 - (1-delta)^3), well below 3t.  Markov
then caps the fraction of non-monochromatic triples, and since monochromatic
triples are exactly the within-clique triples (sum_r C(m_r,3)) while pairs
partition exactly (sum_r C(m_r,2) = C(B,2)), a bounded non-mono fraction
bounds B itself.  The range becomes (1-delta)^3 > rho, i.e.

  delta < 1 - rho^(1/3)      instead of      delta <= (1-rho)/3.

REGISTERED PREDICTIONS (before running):
  P1 (THE ENGINE).  Every non-monochromatic triple has |T_i u T_j u T_l| >= d.
     This is an identity; a single counterexample kills the whole route.
  P2 (bookkeeping).  #mono triples = sum_r C(m_r,3) and sum_r C(m_r,2)
     = C(B,2), with cliques as computed by the colour components.
  P3 (the counting step).  mean union over all triples <= n(1 - R), where
     R = y(y-1)(y-2)/(B(B-1)(B-2)) with y = B(1-delta) -- the Jensen bound.
  P4 (the conclusion).  Whenever F := mean_union/d < 1, the derived bound
     B <= 2 + (M-2)/(1-F) holds, M the largest clique.

FORKS: P1 false -> the dichotomy is wrong and the note must be withdrawn.
P3 false -> the Jensen step is misapplied.  P4 vacuous in the far regime is
EXPECTED (F > 1 there) and is the point: it shows the range is real.
"""
import sys
import time
from itertools import combinations
from math import comb

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
from bc_band_census_20260814 import domain

T0 = time.time()


def audit(tag, f1, f2, a, n, k):
    t, d = n - a, n - k + 1
    bad = A.bad_witnesses(f1, f2, a)
    gs = sorted(bad)
    B = len(gs)
    if B < 3:
        return None
    cl, dmap, cliq_ok = A.cliques(bad, None)
    Ts = {g: set(range(n)) - set(bad[g][1].tolist()) for g in gs}
    mono = 0
    tot_u = 0
    worst_nonmono = n + 1          # smallest union over non-mono triples
    for i, j, l in combinations(gs, 3):
        cols = {dmap[(i, j)], dmap[(j, l)], dmap[(i, l)]}
        U = len(Ts[i] | Ts[j] | Ts[l])
        tot_u += U
        if len(cols) == 1:
            mono += 1
        else:
            worst_nonmono = min(worst_nonmono, U)
    ntri = comb(B, 3)
    sizes = [len(c[1]) for c in cl]
    M = max(sizes) if sizes else 0
    mono_pred = sum(comb(m, 3) for m in sizes)
    pair_pred = sum(comb(m, 2) for m in sizes)
    mean_u = tot_u / ntri
    y = B * (1 - t / n)
    R = (y * (y - 1) * (y - 2)) / (B * (B - 1) * (B - 2)) if B > 2 else 0.0
    jensen = n * (1 - R)
    F = mean_u / d
    bound = 2 + (M - 2) / (1 - F) if F < 1 else float("inf")
    return dict(tag=tag, a=a, t=t, B=B, M=M, d=d,
                p1=(worst_nonmono >= d or worst_nonmono == n + 1),
                worst=worst_nonmono,
                p2=(mono == mono_pred and pair_pred == comb(B, 2)),
                mean_u=mean_u, jensen=jensen, p3=(mean_u <= jensen + 1e-9),
                F=F, bound=bound, p4=(F >= 1 or B <= bound + 1e-9),
                cliq=cliq_ok)


def show(r):
    if r is None:
        return
    b = "inf" if r["bound"] == float("inf") else f"{r['bound']:.1f}"
    print(f"  {r['tag']:<14s} a={r['a']:2d} t={r['t']:2d} B={r['B']:3d}"
          f" M={r['M']:3d} | P1={r['p1']!s:5s}(min union {r['worst']:3d}"
          f" vs d={r['d']}) P2={r['p2']!s:5s}"
          f" | mean union {r['mean_u']:5.2f} <= {r['jensen']:5.2f}"
          f" P3={r['p3']!s:5s} | F={r['F']:5.3f} bound={b:>7s}"
          f" P4={r['p4']!s:5s}")


def main():
    q, n, k = A.Q, A.N, A.K
    dom = domain(q, n)
    A.CW = A.codewords(dom, q)
    rho = k / n
    print(f"q={q} n={n} k={k}  rho={rho:.4f}  d=n-k+1={n - k + 1}")
    print(f"  old collapse range : 3t <= n-k        -> t <= {(n - k) // 3}")
    print(f"  new collapse range : (1-d)^3 > (k-1)/n -> t <= "
          f"{int(n * (1 - ((k - 1) / n) ** (1 / 3)))}")
    print(f"  clique bound needs : 2t <= n-k        -> t <= "
          f"{(n - k) // 2}\n")

    rng = np.random.default_rng(4242)
    rows = []

    # (1) the census witness with B = 58, far outside every range
    try:
        vals = {}
        for ln in open("/home/user/proxigap/notes/data_bc_witness.txt"):
            if ln.startswith(("f1", "f2")):
                nm, v = ln.split("=")
                vals[nm.strip()] = np.array(
                    [int(z) for z in v.split(",")], dtype=np.int64)
        rows.append(audit("witness58", vals["f1"], vals["f2"], 8, n, k))
    except FileNotFoundError:
        print("  (witness file absent)")

    # (2) monomial pencils in the far regime
    for (e1, e2) in ((17, 8), (3, 1)):
        f1 = np.array([pow(int(x), e1, q) for x in dom], dtype=np.int64)
        f2 = np.array([pow(int(x), e2, q) for x in dom], dtype=np.int64)
        rows.append(audit(f"mono{e1},{e2}", f1, f2, 8, n, k))

    # (3) the extremizers, INSIDE the new range and past the old one
    for t in (6, 8, 10, 12, 14, 15, 18, 21):
        T = rng.choice(n, size=t + 1, replace=False)
        gam = rng.choice(np.arange(1, q), size=t + 1, replace=False)
        f1 = np.zeros(n, dtype=np.int64)
        f2 = np.zeros(n, dtype=np.int64)
        f1[T] = (-gam) % q
        f2[T] = 1
        rows.append(audit(f"extremal t={t}", f1, f2, n - t, n, k))

    # (4) perturbed extremizers -- push them off the clean family
    for t in (10, 12, 15):
        T = rng.choice(n, size=t + 1, replace=False)
        gam = rng.choice(np.arange(1, q), size=t + 1, replace=False)
        f1 = np.zeros(n, dtype=np.int64)
        f2 = np.zeros(n, dtype=np.int64)
        f1[T] = (-gam) % q
        f2[T] = 1
        for _ in range(3):
            f1[int(rng.integers(0, n))] = int(rng.integers(0, q))
        rows.append(audit(f"perturbed t={t}", f1, f2, n - t, n, k))

    # (5) THE SHARP TEST: hill-climb from the extremizer at radii PAST the
    # old 3t range, then audit.  The extremizers are single-clique, so the
    # counting step is untested until an adversary produces a multi-clique
    # line inside the new range.  Any B above the derived bound refutes it.
    def climb(t, seed, iters):
        r2 = np.random.default_rng(seed)
        T = r2.choice(n, size=t + 1, replace=False)
        gam = r2.choice(np.arange(1, q), size=t + 1, replace=False)
        f1 = np.zeros(n, dtype=np.int64)
        f2 = np.zeros(n, dtype=np.int64)
        f1[T] = (-gam) % q
        f2[T] = 1
        best = len(A.bad_witnesses(f1, f2, n - t))
        for _ in range(iters):
            tgt = f1 if r2.integers(0, 2) == 0 else f2
            pos = int(r2.integers(0, n))
            old = int(tgt[pos])
            tgt[pos] = int(r2.integers(0, q))
            nb = len(A.bad_witnesses(f1, f2, n - t))
            if nb >= best:
                best = nb
            else:
                tgt[pos] = old
        return f1, f2

    for t in (12, 14, 15, 18):
        for seed in (7, 8):
            f1, f2 = climb(t, seed, 150)
            rows.append(audit(f"climb t={t}/s{seed}", f1, f2, n - t, n, k))

    print("  audits")
    for r in rows:
        show(r)
    live = [r for r in rows if r is not None]
    print(f"\n  P1 (the engine)  holds on all {len(live)} audits: "
          f"{all(r['p1'] for r in live)}")
    print(f"  P2 (bookkeeping) holds: {all(r['p2'] for r in live)}")
    print(f"  P3 (Jensen)      holds: {all(r['p3'] for r in live)}")
    print(f"  P4 (conclusion)  holds: {all(r['p4'] for r in live)}"
          f"   [vacuous where F>=1, as expected outside the range]")
    print(f"  clique structure consistent: {all(r['cliq'] for r in live)}")
    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
