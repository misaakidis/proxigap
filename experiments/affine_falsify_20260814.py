#!/usr/bin/env python3
r"""FALSIFICATION RUN: start the adversary AT the extremal pair and try to
break B <= t + 1 inside the hypothesis 3t <= n - k.

The survey's hill-climb started from monomial pencils and never found a
single bad slope inside the hypothesis, so it tested nothing.  The extremal
construction (affine_extremal) shows where the bad slopes actually live:
localized pairs, whose bad set is the set of coordinate ratios and whose
size is exactly t.  That is one below the proved ceiling t+1.

So the sharp test is to seed the adversary at B = t and let it search for
the missing +1 -- or for anything above it.  Any line with B > t+1 inside
the hypothesis REFUTES Theorems I-III.  Reaching exactly t+1 would show the
proved constant is attained; never exceeding t would suggest the truth is
t and the proof loses 1 in Lemma 4's integer rounding.

Moves are single-coordinate rewrites of f1 or f2 (not restricted to the
support, so the search can leave the localized family entirely).
"""
import sys
import time

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
from affine_extremal_20260814 import build
from bc_band_census_20260814 import domain

T0 = time.time()


def climb_from_extremal(dom, q, n, k, t, seed, iters):
    rng = np.random.default_rng(seed)
    f1, f2, _ = build(dom, q, n, t, rng)
    a = n - t
    best = len(A.bad_witnesses(f1, f2, a))
    start = best
    for _ in range(iters):
        tgt = f1 if rng.integers(0, 2) == 0 else f2
        pos = int(rng.integers(0, n))
        old = int(tgt[pos])
        tgt[pos] = int(rng.integers(0, q))
        nb = len(A.bad_witnesses(f1, f2, a))
        if nb >= best:
            best = nb
        else:
            tgt[pos] = old
    return start, best, f1, f2


def main():
    q, n, k = A.Q, A.N, A.K
    dom = domain(q, n)
    A.CW = A.codewords(dom, q)
    print(f"q={q} n={n} k={k};  hypothesis 3t <= n-k = {n - k}"
          f"  <=>  t <= {(n - k) // 3}\n")
    print("    t   ceiling t+1   start B   best B after climb   verdict")
    worst = None
    for t in (4, 6, 8, 10, 12):
        inside = 3 * t <= n - k
        res = []
        for seed in (41, 42, 43):
            s, b, f1, f2 = climb_from_extremal(dom, q, n, k, t, seed, 200)
            res.append((s, b, f1, f2))
            if inside and b > t + 1 and worst is None:
                worst = (t, b, f1.copy(), f2.copy())
        s0 = max(r[0] for r in res)
        b0 = max(r[1] for r in res)
        if not inside:
            verdict = "(outside hypothesis)"
        elif b0 > t + 1:
            verdict = "*** REFUTED ***"
        elif b0 == t + 1:
            verdict = "ceiling attained"
        else:
            verdict = "ok, ceiling not attained"
        print(f"  {t:3d}   {t + 1:11d}   {s0:7d}   {b0:18d}   {verdict}"
              f"   ({time.time() - T0:.0f}s)")

    if worst is not None:
        t, b, f1, f2 = worst
        p = "/home/user/proxigap/notes/data_affine_counterexample.txt"
        with open(p, "w") as fh:
            fh.write(f"# REFUTATION of B <= t+1 at q={q} n={n} k={k} t={t}\n")
            fh.write(f"# measured B = {b}, ceiling was {t + 1}\n")
            fh.write("f1 = " + ",".join(str(int(x)) for x in f1) + "\n")
            fh.write("f2 = " + ",".join(str(int(x)) for x in f2) + "\n")
        print(f"\n  counterexample written to {p}")
    else:
        print("\n  no line inside the hypothesis exceeded t+1")
    print(f"  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
