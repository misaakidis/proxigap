#!/usr/bin/env python3
r"""BC's REGISTERED PREDICTIONS + the secant readout.

BC_GEOMETRY registered the sharp form  B_max = (n+1) + (n-a) = 2n-a+1,
fitted at (n=16,a=5) -> 28 (measured ceiling) and PREDICTED, unverified:
    (n= 8, a=4) -> 9 + 4  = 13
    (n=32, a=8) -> 33 + 24 = 57
PANEL A tests both.  Reading rules, fixed in advance:
    best > prediction  =>  REFUTED (decisive; the decomposition is wrong)
    best = prediction  =>  CONFIRMED
    best < prediction  =>  INCONCLUSIVE (hill-climbing is heuristic; a
                           miss can be search failure, not law failure)

PANEL B -- the secant readout (https://en.wikipedia.org/wiki/Secant).
A codeword agreeing with u on A means the syndrome of u lies in the span
of the columns OFF A, i.e. on the r-SECANT FLAT of the rational normal
curve spanned by the r = n-|A| error columns.  So every bad slope NAMES a
secant flat, and Mann's classification predicts WHICH: the agreement sets
should be one mu_g-coset plus O(1) extra points.  Panel B enumerates the
witnesses of the extremal structured lines at n = 8, 16, 32 and reports
the (largest contained coset, #extra points) histogram -- testing the
n+1 = n*(coset+point) + 1*(pure coset) decomposition STRUCTURALLY, not
just by its arithmetic.

Runtime-bounded; prints partial results as it goes.
"""
import sys
import time

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from bc_band_census_20260814 import (bad_count, domain, fits_line, m2_of,
                                     mono)

BUDGET = float(sys.argv[1]) if len(sys.argv) > 1 else 520.0
T0 = time.time()


def left():
    return BUDGET - (time.time() - T0)


def bad_witnesses(f1, f2, dom, q, a):
    """All (slope, agreement set) pairs that make the slope MCA-bad."""
    n = len(dom)
    inv = np.array([pow(int(x), q - 2, q) for x in dom], dtype=np.int64)
    u = np.arange(q, dtype=np.int64)
    out = []
    for g in range(q):
        val = (f1 + g * f2) % q
        keys = np.concatenate(
            [u * q + ((val[x] - u) * inv[x]) % q for x in range(n)])
        uniq, cnt = np.unique(keys, return_counts=True)
        for key in uniq[cnt >= a]:
            uu, vv = int(key) // q, int(key) % q
            A = np.nonzero(((uu + vv * dom) % q) == val)[0]
            if len(A) < a:
                continue
            if not (fits_line(f1, A, dom, q) and fits_line(f2, A, dom, q)):
                out.append((g, tuple(int(x) for x in A)))
                break
    return out


def coset_profile(A, n):
    """(largest g with a full size-g coset inside A, #points outside it)."""
    best, g = 1, 1
    while g <= n:
        step = n // g
        for r in range(step):
            if set(range(r, n, step)) <= set(A):
                best = max(best, g)
        g *= 2
    return best, len(A) - best


def climb(f1, f2, dom, q, a, iters, rng, cap_time):
    b = bad_count(f1, f2, dom, q, a)
    n = len(dom)
    for _ in range(iters):
        if left() < cap_time:
            break
        tgt = f1 if rng.integers(0, 2) == 0 else f2
        pos = int(rng.integers(0, n))
        old = int(tgt[pos])
        tgt[pos] = int(rng.integers(0, q))
        nb = bad_count(f1, f2, dom, q, a)
        if nb >= b:
            b = nb
        else:
            tgt[pos] = old
    return b


def main():
    q = 97
    print("=" * 104)
    print("(B) SECANT READOUT: which secant flats do the extremal"
          " structured lines hit?  (Mann: coset + O(1) points)")
    print("=" * 104)
    hdr = (f"    {'n':>4} {'a':>3} {'pencil':>10} {'#bad':>5}"
           f" {'(coset,extra) histogram':>40} {'n+1':>5} {'matches':>8}")
    print(hdr)
    for n_, a_, ea, eb in ((8, 4, 5, 2), (16, 5, 9, 4), (32, 8, 17, 8)):
        dom_ = domain(q, n_)
        W = bad_witnesses(mono(ea, dom_, q), mono(eb, dom_, q), dom_, q, a_)
        hist = {}
        for _, A in W:
            key = coset_profile(A, n_)
            hist[key] = hist.get(key, 0) + 1
        pure = sum(v for (g, e), v in hist.items() if e == 0 and g > 1)
        cosetplus = sum(v for (g, e), v in hist.items() if g > 1 and e >= 1)
        print(f"    {n_:>4} {a_:>3} {f'({ea},{eb})':>10} {len(W):>5}"
              f" {str(dict(sorted(hist.items()))):>40} {n_ + 1:>5}"
              f" {str(len(W) == n_ + 1):>8}")
        print(f"         -> pure cosets: {pure},  coset+extra:"
              f" {cosetplus},  Mann decomposition"
              f" {'HOLDS' if pure >= 1 and cosetplus == len(W) - pure else 'DIFFERS'}")

    print()
    print("=" * 104)
    print("(A) THE REGISTERED PREDICTIONS:  B_max = 2n - a + 1")
    print("=" * 104)
    print(f"    {'n':>4} {'a':>3} {'structured':>11} {'predicted':>10}"
          f" {'best found':>11} {'verdict':>13} {'iters':>7}")
    rng = np.random.default_rng(101)

    # n = 8 first (cheap), generous iterations + restarts
    n_, a_, ea, eb = 8, 4, 5, 2
    dom_ = domain(q, n_)
    struct = bad_count(mono(ea, dom_, q), mono(eb, dom_, q), dom_, q, a_)
    best, total = struct, 0
    for seed in range(6):
        if left() < 220:
            break
        r2 = np.random.default_rng(200 + seed)
        f1 = mono(ea, dom_, q).copy()
        f2 = mono(eb, dom_, q).copy()
        if seed >= 3:                       # half the restarts jittered
            f1 = (f1 + r2.integers(0, 3, n_)) % q
        b = climb(f1, f2, dom_, q, a_, 4000, r2, 200)
        best = max(best, b)
        total += 4000
    pred = 2 * n_ - a_ + 1
    verdict = ("REFUTED" if best > pred else
               "CONFIRMED" if best == pred else "inconclusive")
    print(f"    {n_:>4} {a_:>3} {struct:>11} {pred:>10} {best:>11}"
          f" {verdict:>13} {total:>7}")

    # n = 32 (expensive): as many iterations as the budget allows
    n_, a_, ea, eb = 32, 8, 17, 8
    dom_ = domain(q, n_)
    struct = bad_count(mono(ea, dom_, q), mono(eb, dom_, q), dom_, q, a_)
    best, total = struct, 0
    for seed in range(3):
        if left() < 60:
            break
        r2 = np.random.default_rng(300 + seed)
        f1 = mono(ea, dom_, q).copy()
        f2 = mono(eb, dom_, q).copy()
        b = climb(f1, f2, dom_, q, a_, 3000, r2, 45)
        best = max(best, b)
        total += 3000
    pred = 2 * n_ - a_ + 1
    verdict = ("REFUTED" if best > pred else
               "CONFIRMED" if best == pred else "inconclusive")
    print(f"    {n_:>4} {a_:>3} {struct:>11} {pred:>10} {best:>11}"
          f" {verdict:>13} {total:>7}  (budget-limited)")
    print(f"\n  runtime {time.time() - T0:.0f}s of {BUDGET:.0f}s budget")


if __name__ == "__main__":
    main()
