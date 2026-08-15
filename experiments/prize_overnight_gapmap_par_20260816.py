#!/usr/bin/env python3
"""
LONG RUN (PARALLEL) -- mapping the ROUNDING GAP, and testing four load-bearing claims at scale.

Parallel rewrite of prize_overnight_gapmap_20260815.py.  The grid of (n, p, w, s) cells is
embarrassingly parallel: a multiprocessing Pool runs them, the parent writes results to jsonl as
they arrive (imap_unordered), so a kill loses only the in-flight cells.

The open residue of R-C' (R66) is exactly  w+2 <= s <= d_0 - 1  -- the gap between the classical
quadrature bound w+1 and its rounding up to a divisor of n.  R50/R51 exhibited witnesses at
(s,w) = (6,4).  This run maps WHERE they exist, and four other claims fall out of the same
enumeration:

  * point group of every solution        -> R58 §4's symmetry stratification
  * fold survival time tau               -> R65 §4 / R73 §3
  * count vs orbit first moment          -> R58 §3, at scale
  * tau-enrichment over random s-sets    -> R60 §7.1's quenched-vs-annealed measurement
                                            (R72 could only reach four cells)

MEMORY: only ~3 GB free on this box, so WORKERS is small and each cell is capped at MAXCOMB
combinations per side.  Peak per worker is ~100 MB at the largest admitted cell.
"""
import itertools
import json
import math
import os
import random
import time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "notes", "data_gapmap_par_20260816.jsonl")
BUDGET = float(os.environ.get("GAPMAP_BUDGET", 7200))
WORKERS = int(os.environ.get("GAPMAP_WORKERS", 6))
MAXCOMB = int(os.environ.get("GAPMAP_MAXCOMB", 4_000_000))
T0 = time.time()


# --------------------------------------------------------------------------------------------

def isprime(x):
    if x < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % q == 0:
            return x == q
    d, r = x-1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        y = pow(a, d, x)
        if y in (1, x-1):
            continue
        for _ in range(r-1):
            y = y*y % x
            if y == x-1:
                break
        else:
            return False
    return True


def primes_1_mod(n, count):
    out, k = [], 1
    while len(out) < count and k < 500000:
        p = k*n + 1
        if isprime(p):
            out.append(p)
        k += 1
    return out


def prim(p):
    m, d, f = p-1, 2, []
    while d*d <= m:
        if m % d == 0:
            f.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        f.append(m)
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in f):
            return g


def d0_of(w):
    d = 1
    while d <= w:
        d <<= 1
    return d


def point_group(S, n):
    T = set(e % n for e in S)
    return sum(1 for t in range(n) if {(e+t) % n for e in T} == T)


def tau(S, n):
    cur, N, t = set(S), n, 0
    while True:
        h = N//2
        cur = {y for y in range(h) if y in cur and (y+h) in cur}
        N = h
        if not cur or N == 0:
            return t
        t += 1


def is_coset(S, n):
    T = sorted(e % n for e in S)
    d = len(T)
    if n % d:
        return False
    step = n//d
    return all((T[i]-T[0]) % n == i*step for i in range(d))


# --------------------------------------------------------------------------------------------

def _residues(idx, pw, w, p):
    """the w-vector of partial power sums, as an (N, w) int64 array"""
    acc = np.zeros((len(idx), w), dtype=np.int32)
    for c in range(idx.shape[1]):
        col = idx[:, c]
        for r in range(w):
            acc[:, r] = (acc[:, r].astype(np.int64) + pw[r][col]) % p
    return acc


def _view(mat):
    """lexicographic-comparable 1-D view of an (N, w) int64 array -- no packing, so no bound on
    p^w (the old int64 key packing capped w*log2(p) at 62 and excluded almost all w >= 8 cells)"""
    m = np.ascontiguousarray(mat)
    return m.view([('', m.dtype)] * m.shape[1]).ravel()


def cell(job):
    """one (n,p,w,s,a) cell -> a record"""
    n, p, w, s, a = job
    t0 = time.time()
    try:
        z = pow(prim(p), (p-1)//n, p)
        mu = np.array([pow(z, i, p) for i in range(n)], dtype=np.int64)
        pw = [mu.copy()]
        for _ in range(2, w+1):
            pw.append((pw[-1]*mu) % p)
        b = s - a
        idxA = np.array(list(itertools.combinations(range(n), a)), dtype=np.int32)
        accA = _residues(idxA, pw, w, p)
        if b == a:
            idxB, accB = idxA, accA
        else:
            idxB = np.array(list(itertools.combinations(range(n), b)), dtype=np.int32)
            accB = _residues(idxB, pw, w, p)
        vA = _view(accA)
        vnegB = _view((-accB) % p)
        order = np.argsort(vA, kind="stable")
        ks = vA[order]
        lo = np.searchsorted(ks, vnegB, "left")
        hi = np.searchsorted(ks, vnegB, "right")
        npairs = int((hi-lo).sum())
        if npairs > 60_000_000:
            return {"kind": "skip", "n": n, "p": p, "w": w, "s": s,
                    "why": "too many pairs", "pairs": npairs}
        found = set()
        for j in np.nonzero(hi > lo)[0]:
            Tb = set(int(v) for v in idxB[j])
            for ii in order[lo[j]:hi[j]]:
                Ta = set(int(v) for v in idxA[ii])
                if Ta & Tb:
                    continue
                found.add(tuple(sorted(Ta | Tb)))
        # re-verify every hit directly against the band condition
        for S in found:
            assert all(sum(pow(int(mu[i]), r, p) for i in S) % p == 0
                       for r in range(1, w+1)), (n, p, w, s, S)
        cosets = sum(1 for S in found if is_coset(S, n))
        pgs, taus = {}, {}
        for S in found:
            g = point_group(S, n)
            pgs[g] = pgs.get(g, 0) + 1
            t = tau(S, n)
            taus[t] = taus.get(t, 0) + 1
        rng = random.Random(n*100003 + p)
        R = 20000
        rnd = sum(1 for _ in range(R) if tau(rng.sample(range(n), s), n) >= 1)
        sol_tau1 = sum(v for k, v in taus.items() if k >= 1)
        orbits = len({min(tuple(sorted((e+t) % n for e in S)) for t in range(n))
                      for S in found}) if found else 0
        return {"kind": "gap", "n": n, "p": p, "w": w, "s": s, "d0": d0_of(w),
                "solutions": len(found), "cosets": cosets, "noncoset": len(found)-cosets,
                "point_groups": {str(k): v for k, v in sorted(pgs.items())},
                "tau_hist": {str(k): v for k, v in sorted(taus.items())},
                "orbit_first_moment": n**(s-1)/(math.factorial(s)*p**w),
                "orbits_measured": orbits,
                "tau_ge1_frac_solutions": (sol_tau1/len(found)) if found else None,
                "tau_ge1_frac_random": rnd/R,
                "secs": round(time.time()-t0, 1)}
    except MemoryError:
        return {"kind": "skip", "n": n, "p": p, "w": w, "s": s, "why": "memory"}
    except Exception as e:                                    # noqa: BLE001
        return {"kind": "error", "n": n, "p": p, "w": w, "s": s, "err": repr(e)[:200]}


def primes_1_mod_near(n, target, count):
    """A GEOMETRIC spread of primes p = 1 mod n from the smallest available up to ~256*p*, so the
    sweep crosses the transition: small p (first moment >> 1, solutions abundant) through p* (order
    1) to large p (first moment << 1, solutions should vanish).  That curve is the measurement."""
    hi = max(4*n, target*256)
    pool, k = [], 1
    while k*n + 1 <= hi and k < 3_000_000:
        q = k*n + 1
        if isprime(q):
            pool.append(q)
        k += 1
    if len(pool) <= count:
        return pool
    lo_l, hi_l = math.log(pool[0]), math.log(pool[-1])
    picks, seen = [], set()
    for i in range(count):
        tgt = math.exp(lo_l + (hi_l-lo_l)*i/max(1, count-1))
        best = min(pool, key=lambda q: abs(math.log(q)-math.log(tgt)))
        if best not in seen:
            seen.add(best)
            picks.append(best)
    return sorted(picks)


def build_grid():
    """FIRST RUN'S FINDING: the gap is empty by counting almost everywhere.  With p >= n+1 forced
    (the smallest prime = 1 mod n), the orbit first moment n^{s-1}/(s! p^w) exceeds 1e-3 for only a
    handful of (n,w,s) -- and most of those need a meet-in-the-middle split out of reach.  The
    reachable AND informative combos are listed here; each is swept DENSELY in p, from the smallest
    prime upward, so the whole transition from "solutions abundant" to "none" is mapped.
    """
    combos = [(256, 4, 6, 3), (128, 4, 7, 3), (128, 4, 6, 3), (64, 4, 7, 3),
              (64, 4, 6, 3), (32, 4, 7, 3), (32, 4, 6, 3),
              (256, 5, 7, 3), (128, 5, 7, 3), (64, 5, 7, 3), (32, 5, 7, 3),
              (512, 4, 6, 3)]
    grid = []
    for (n, w, s, a) in combos:
        cap = max(200_000, MAXCOMB // max(1, w // 4))
        if (math.comb(n, a) > cap or math.comb(n, s-a) > cap) and not (n == 512):
            continue
        k, taken = 1, 0
        while taken < 30 and k < 300000:
            q = k*n + 1
            k += 1
            if q <= w or not isprime(q):
                continue
            fm = n**(s-1)/(math.factorial(s)*q**w)
            grid.append((n, q, w, s, a))
            taken += 1
            if fm < 1e-9:
                break
    grid.sort(key=lambda t: (math.comb(t[0], t[4]) + math.comb(t[0], t[3]-t[4]), t[0], t[1]))
    return grid


def main():
    grid = build_grid()
    with open(OUT, "a") as fh:
        fh.write(json.dumps({"kind": "start", "cells": len(grid), "workers": WORKERS,
                             "budget_s": BUDGET, "maxcomb": MAXCOMB}) + "\n")
    print(f"grid: {len(grid)} cells, {WORKERS} workers", flush=True)
    done = 0
    with Pool(WORKERS) as pool:
        for rec in pool.imap_unordered(cell, grid, chunksize=1):
            done += 1
            rec["done"] = done
            rec["elapsed"] = round(time.time()-T0, 1)
            with open(OUT, "a") as fh:
                fh.write(json.dumps(rec) + "\n")
            if rec.get("kind") == "gap" and rec.get("solutions"):
                print(json.dumps(rec), flush=True)
            if time.time() - T0 > BUDGET:
                print("budget exhausted; terminating pool", flush=True)
                pool.terminate()
                break
    with open(OUT, "a") as fh:
        fh.write(json.dumps({"kind": "done", "cells_done": done,
                             "elapsed": round(time.time()-T0, 1)}) + "\n")
    print(f"done: {done}/{len(grid)} cells in {time.time()-T0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
