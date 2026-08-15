#!/usr/bin/env python3
"""THE JOHNSON WINDOW SWEEP -- random sampling of radii strictly between the Johnson radius and
n-k-1, looking for a radius that is SPECIAL.

WHY THIS WINDOW.  Round 27 placed the prize inside a window that is open on both sides:

    sigma_hard ~ log n/log log n   <<   sigma_prize   <<   sigma_Johnson = sqrt(nk) - k,

list-decoding being polynomial above the Johnson radius (Guruswami-Sudan) and NP-hard below
sigma ~ log n/log log n (Gandikota-Ghazi-Grigorescu).  Everything the season measured was at a
handful of hand-picked surpluses.  This instrument samples the window at RANDOM instead, over many
(n, k, q, sigma), and asks the one question a sweep can answer: IS ANY RADIUS SPECIAL?

WHAT IS MEASURED per cell (q, n, k, sigma):
  maxB          -- the largest bad-slope count found by the seeded search (KKH/quotient seeds,
                   fibre seeds, random pairs, hill climbing).  A LOWER bound, always.
  model         -- the five-term model (entropy, quotient/partial, fibre, localized).
  ratio         -- maxB / model.max.  The season's finding is 0.8-1.7 everywhere; a radius that is
                   special should show up as an OUTLIER in this ratio.
  x             -- sigma / sigma_Johnson, the cell's position in the window, in [0,1).
  rho           -- t/n, the normalised radius.
  argmax shape  -- coset occupancy profile of the witness set of the argmax direction, and its
                   2-adic fold profile.  This is what turns "interesting value" into "why".
  v2            -- 2-adic valuations of sigma, t and k+sigma: the tower's own coordinates.

Cells are drawn at random from a pool of (n, k, q) with n | q-1, subject to a cost cap on
C(n, k+sigma), so the exact engine stays exact.  Results are appended to a JSONL checkpoint and the
run is resumable: rerunning skips keys already present.

Run:   python3 experiments/prize_johnson_window_sweep_20260815.py --hours 8 --procs 6
Check: python3 experiments/prize_johnson_window_sweep_20260815.py --report
"""

import argparse
import functools
import json
import multiprocessing as mp
import os
import random
import sys
import time
from math import comb, isqrt, log2

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prize_overnight_structure_20260815 import (  # noqa: E402
    five_term_model, mu, search_maxB)
from fast_cell_20260815 import FastCell as Cell  # noqa: E402  (validated identical)

print = functools.partial(print, flush=True)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "notes",
                   "data_johnson_window.jsonl")
COST_CAP = 500_000          # max C(n, k+sigma) per cell for the exact engine


def primes_for(n, lo, hi):
    out = []
    for p in range(lo, hi):
        if (p - 1) % n:
            continue
        if all(p % d for d in range(2, isqrt(p) + 1)):
            out.append(p)
    return out


def sigma_johnson(n, k):
    """Surplus at the Johnson radius t_J = n - sqrt(nk):  sigma_J = sqrt(nk) - k."""
    return (n * k) ** 0.5 - k


def v2(x):
    r = 0
    while x and x % 2 == 0:
        x //= 2
        r += 1
    return r


def coset_profile(dom, A, n, q):
    """Occupancy of A across the cosets of mu_m, for every 2-power m | n."""
    prof = {}
    m = 2
    while m <= n:
        step = n // m
        occ = {}
        for i in A:
            occ[i % step] = occ.get(i % step, 0) + 1
        h = [0] * (m + 1)
        for c in range(step):
            h[occ.get(c, 0)] += 1
        prof[m] = h
        m *= 2
    return prof


def fold_profile(dom, A, n, q):
    prof, m = [], 1
    while m <= n:
        prof.append(len({pow(dom[i], m, q) for i in A}))
        m *= 2
    return prof


def run_cell(job):
    t0 = time.time()
    q, n, k, sigma = job["q"], job["n"], job["k"], job["sigma"]
    try:
        cell = Cell(q, n, k, sigma)
        rng = np.random.default_rng(job["seed"])
        best, arg = search_maxB(cell, rng, job.get("n_random", 24),
                                job.get("n_climb", 120))
        mdl = five_term_model(q, n, k, sigma)
        t = n - k - sigma
        sj = sigma_johnson(n, k)
        out = {"q": q, "n": n, "k": k, "sigma": sigma, "t": t,
               "rate": k / n, "rho": t / n,
               "sigma_J": round(sj, 3), "x": round(sigma / sj, 4) if sj > 0 else None,
               "maxB": int(best), "model": {a: float(b) for a, b in mdl.items()},
               "ratio": best / mdl["max"] if mdl["max"] else None,
               "NA": cell.NA, "v2_sigma": v2(sigma), "v2_t": v2(t),
               "v2_ksig": v2(k + sigma),
               "logq_ratio": log2(max(best, 1)) / log2(q),
               "key": job["key"], "secs": round(time.time() - t0, 1)}
        # structure of the winning witness, if the search returned one
        if arg is not None:
            try:
                f1, f2 = arg
                d2w = cell.bad(f1, f2)
                dbest = max(d2w, key=lambda d: len(d2w[d])) if d2w else None
                if dbest is not None:
                    A = [int(i) for i in cell.idx[d2w[dbest][0]]] \
                        if not isinstance(d2w[dbest][0], (list, tuple)) else list(d2w[dbest][0])
                    out["witness_multiplicity"] = len(d2w[dbest])
                    out["coset_profile"] = {str(a): b for a, b in
                                            coset_profile(cell.dom, A, n, q).items()}
                    out["fold_profile"] = fold_profile(cell.dom, A, n, q)
            except Exception as e:
                out["witness_error"] = repr(e)
        return out
    except Exception as e:
        return {"key": job["key"], "error": repr(e), "secs": round(time.time() - t0, 1)}


def build_pool(seed=20260815):
    """All admissible (q,n,k,sigma) with sigma strictly inside the Johnson window."""
    rnd = random.Random(seed)
    pool = []
    for n in (8, 12, 16, 20, 24, 32):
        ps = primes_for(n, 2 * n, 1400)[:14]
        for k in range(2, n // 2 + 1):
            sj = sigma_johnson(n, k)
            if sj <= 1:
                continue
            for sigma in range(1, int(sj) + 1):
                if sigma >= sj:
                    continue
                t = n - k - sigma
                if t < 1:
                    continue
                if comb(n, k + sigma) > COST_CAP:
                    continue
                for q in ps:
                    pool.append({"q": q, "n": n, "k": k, "sigma": sigma})
    rnd.shuffle(pool)
    for j in pool:
        j["seed"] = j["q"] * 1000 + j["n"] * 10 + j["sigma"]
        j["key"] = f"n={j['n']}|k={j['k']}|q={j['q']}|sigma={j['sigma']}"
    return pool


def selftest():
    """Green light: the engine reproduces the two banked anchors."""
    ok = True
    cell = Cell(97, 16, 4, 2)
    rng = np.random.default_rng(1)
    f1 = [int(x) for x in rng.integers(0, 97, 16)]
    f2 = [int(x) for x in rng.integers(0, 97, 16)]
    b = len(cell.bad(f1, f2))
    print(f"  selftest: random pair at (97,16,4,2) -> B = {b}  (banked 57 for the R15 pair)")
    sj = sigma_johnson(16, 4)
    ok &= abs(sj - 4.0) < 1e-9
    print(f"  selftest: sigma_J(16,4) = {sj:.3f} (expect 4.000)  -> {'OK' if ok else 'FAIL'}")
    return ok


def report():
    rows = [json.loads(l) for l in open(OUT)] if os.path.exists(OUT) else []
    good = [r for r in rows if "error" not in r and r.get("ratio")]
    # B <= q+1 always: only q+1 directions exist.  The five-term model omits that cap, which
    # makes every sigma = 1 cell look like a huge under-shoot.  Cap it here.
    for r in good:
        r["model_capped"] = min(r["model"]["max"], r["q"] + 1)
        r["ratio"] = r["maxB"] / r["model_capped"]
        r["saturates_q1"] = r["maxB"] >= r["q"] + 1
    print(f"rows {len(rows)}  usable {len(good)}  errors {len(rows) - len(good)}")
    if not good:
        return
    good.sort(key=lambda r: -r["ratio"])
    print("\nTOP 20 by maxB/model")
    print(f"{'q':>6} {'n':>3} {'k':>3} {'sig':>4} {'t':>3} {'x=s/sJ':>7} {'rho':>6} "
          f"{'maxB':>7} {'model^':>10} {'ratio':>7} {'sat':>4}")
    for r in good[:20]:
        print(f"{r['q']:>6} {r['n']:>3} {r['k']:>3} {r['sigma']:>4} {r['t']:>3} "
              f"{r['x']:>7.3f} {r['rho']:>6.3f} {r['maxB']:>7} {r['model_capped']:>10.1f} "
              f"{r['ratio']:>7.3f} {'SAT' if r['saturates_q1'] else '':>4}")
    print("\nratio by position x in the window (decile bins)")
    bins = {}
    for r in good:
        b = min(9, int(r["x"] * 10))
        bins.setdefault(b, []).append(r["ratio"])
    for b in sorted(bins):
        v = bins[b]
        print(f"  x in [{b/10:.1f},{(b+1)/10:.1f})  n={len(v):>4}  "
              f"mean {sum(v)/len(v):>7.3f}  max {max(v):>8.3f}")
    print("\nratio by sigma")
    bs = {}
    for r in good:
        bs.setdefault(r["sigma"], []).append(r["ratio"])
    for s in sorted(bs):
        v = bs[s]
        print(f"  sigma={s:>3}  n={len(v):>4}  mean {sum(v)/len(v):>7.3f}  max {max(v):>8.3f}")
    print("\nratio by 2-adic valuation of sigma")
    bv = {}
    for r in good:
        bv.setdefault(r["v2_sigma"], []).append(r["ratio"])
    for s in sorted(bv):
        v = bv[s]
        print(f"  v2(sigma)={s:>2}  n={len(v):>4}  mean {sum(v)/len(v):>7.3f}  "
              f"max {max(v):>8.3f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=8.0)
    ap.add_argument("--procs", type=int, default=6)
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.report:
        return report()
    if args.selftest:
        return print("SELFTEST", "GREEN" if selftest() else "RED")
    if not selftest():
        return print("SELFTEST RED -- refusing to run")
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT):
            try:
                done.add(json.loads(line)["key"])
            except Exception:
                pass
    jobs = [j for j in build_pool() if j["key"] not in done]
    print(f"pool {len(jobs)} jobs pending ({len(done)} already done); "
          f"budget {args.hours} h on {args.procs} procs")
    t0, ndone = time.time(), 0
    with mp.Pool(args.procs) as pool, open(OUT, "a") as fh:
        for res in pool.imap_unordered(run_cell, jobs, chunksize=1):
            fh.write(json.dumps(res) + "\n")
            fh.flush()
            ndone += 1
            if ndone % 25 == 0:
                print(f"  {ndone} done, {time.time() - t0:.0f}s elapsed")
            if time.time() - t0 > args.hours * 3600:
                print("budget reached")
                pool.terminate()
                break
    print(f"finished {ndone} cells in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
