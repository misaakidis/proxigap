#!/usr/bin/env python3
"""
LONG RUN -- mapping the ROUNDING GAP, and testing four load-bearing claims at scale.

The open residue of R-C' (R66) is exactly the gap  w+2 <= s <= d_0 - 1  between the classical
quadrature bound w+1 and its rounding up to a divisor of n.  R50/R51 exhibited witnesses at
(s,w) = (6,4).  Nobody has mapped WHERE they exist.  This run does that, and four other things
fall out of the same enumeration.

  SWEEP A/B/C -- exhaustive search for band-vanishing sets in the gap, by meet-in-the-middle,
                 over a grid of (n, p, w, s).  For every solution found, record:
                   * is it a coset (i.e. a crystal)?
                   * its point group order        [tests R58 §4's symmetry stratification]
                   * its fold survival time tau   [tests R65 §4 / R73 §3]
                 and per cell record the count against the ORBIT FIRST MOMENT
                 n^{s-1}/(s! p^w)                 [tests R58 §3 at scale]
                 and the tau-enrichment over random s-sets
                                                  [tests R65 §4 / R72, the quenched-vs-annealed
                                                   measurement R60 §7.1 asked to be scaled]

  SWEEP D     -- R78's 1-body lemma above delta = 1/2.  R78 §6 flags that the lemma needs
                 delta < 1/2, which FAILS at rho = 1/4, 1/8, 1/16 where the Elias radius exceeds
                 1/2.  Test directly whether a codeword can be delta-close to TWO line points.

Checkpoints to notes/data_gapmap_20260815.jsonl after every cell, so a kill loses at most one cell.
"""
import itertools
import json
import math
import os
import random
import sys
import time

import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "notes", "data_gapmap_20260815.jsonl")
BUDGET = float(os.environ.get("GAPMAP_BUDGET", 7200))       # seconds
T0 = time.time()


def left():
    return BUDGET - (time.time() - T0)


def emit(rec):
    with open(OUT, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
        fh.flush()
    print(json.dumps(rec), flush=True)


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


def primes_1_mod(n, count, start=None):
    out, k = [], (start or 1)
    while len(out) < count:
        p = k*n + 1
        if isprime(p):
            out.append(p)
        k += 1
        if k > 400000:
            break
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
# meet in the middle:  find s-subsets of mu_n with p_1..p_w = 0 mod p, splitting s = a + b
# --------------------------------------------------------------------------------------------

def search(p, n, w, s, a, cap_pairs=40_000_000):
    z = pow(prim(p), (p-1)//n, p)
    mu = np.array([pow(z, i, p) for i in range(n)], dtype=np.int64)
    pw = [mu.copy()]
    for r in range(2, w+1):
        pw.append((pw[-1]*mu) % p)

    def keys(sz):
        idx = np.array(list(itertools.combinations(range(n), sz)), dtype=np.int32)
        acc = [np.zeros(len(idx), dtype=np.int64) for _ in range(w)]
        for c in range(sz):
            col = idx[:, c]
            for r in range(w):
                acc[r] = (acc[r] + pw[r][col]) % p
        key = np.zeros(len(idx), dtype=object) if p**w > 2**62 else \
            np.zeros(len(idx), dtype=np.int64)
        mult = 1
        for r in range(w):
            key = key + acc[r]*mult
            mult *= p
        return idx, key, acc

    idxA, keyA, accA = keys(a)
    b = s - a
    idxB, keyB, accB = keys(b) if b != a else (idxA, keyA, accA)
    negB = np.zeros(len(keyB), dtype=keyB.dtype)
    mult = 1
    for r in range(w):
        negB = negB + ((-accB[r]) % p)*mult
        mult *= p
    order = np.argsort(keyA, kind="stable")
    ks = keyA[order]
    lo = np.searchsorted(ks, negB, "left")
    hi = np.searchsorted(ks, negB, "right")
    tot = int((hi-lo).sum())
    if tot > cap_pairs:
        return None, tot
    found = set()
    for j in np.nonzero(hi > lo)[0]:
        Tb = set(int(v) for v in idxB[j])
        for ii in order[lo[j]:hi[j]]:
            Ta = set(int(v) for v in idxA[ii])
            if Ta & Tb:
                continue
            found.add(tuple(sorted(Ta | Tb)))
    return found, tot


def sweep_gap():
    grid = []
    for w in (4, 5):
        dd = d0_of(w)
        for s in range(w+2, dd):
            for n in (32, 64, 128, 256):
                if s > n:
                    continue
                a = s//2
                if math.comb(n, a) > 4_000_000 or math.comb(n, s-a) > 4_000_000:
                    continue
                for p in primes_1_mod(n, 4):
                    if p <= w:
                        continue
                    grid.append((n, p, w, s, a))
    grid.sort(key=lambda t: (math.comb(t[0], t[4]), t[0]))
    rng = random.Random(0)
    for (n, p, w, s, a) in grid:
        if left() < 240:
            emit({"kind": "stop", "reason": "budget", "remaining": left()})
            return
        t0 = time.time()
        try:
            found, npairs = search(p, n, w, s, a)
        except MemoryError:
            emit({"kind": "skip", "n": n, "p": p, "w": w, "s": s, "why": "memory"})
            continue
        if found is None:
            emit({"kind": "skip", "n": n, "p": p, "w": w, "s": s, "why": "too many pairs",
                  "pairs": npairs})
            continue
        cosets = sum(1 for S in found if is_coset(S, n))
        pgs, taus = {}, {}
        for S in found:
            g = point_group(S, n)
            pgs[g] = pgs.get(g, 0) + 1
            t = tau(S, n)
            taus[t] = taus.get(t, 0) + 1
        # tau enrichment vs random s-subsets
        R = 20000
        rnd = sum(1 for _ in range(R) if tau(rng.sample(range(n), s), n) >= 1)
        sol_tau1 = sum(v for k, v in taus.items() if k >= 1)
        orbit_fm = n**(s-1)/(math.factorial(s)*p**w)
        emit({"kind": "gap", "n": n, "p": p, "w": w, "s": s, "d0": d0_of(w),
              "solutions": len(found), "cosets": cosets,
              "noncoset": len(found)-cosets,
              "point_groups": pgs, "tau_hist": taus,
              "orbit_first_moment": orbit_fm,
              "orbits_measured": len({min(tuple(sorted((e+t) % n for e in S))
                                          for t in range(n)) for S in found}) if found else 0,
              "tau_ge1_frac_solutions": (sol_tau1/len(found)) if found else None,
              "tau_ge1_frac_random": rnd/R,
              "secs": round(time.time()-t0, 1)})


# --------------------------------------------------------------------------------------------
# SWEEP D -- R78's 1-body lemma above delta = 1/2
# --------------------------------------------------------------------------------------------

def sweep_onebody():
    for (p, n, k) in [(17, 16, 4), (17, 16, 8), (41, 8, 2), (41, 8, 4),
                      (97, 16, 4), (97, 16, 8), (193, 16, 4)]:
        if left() < 120:
            return
        z = pow(prim(p), (p-1)//n, p)
        L = [pow(z, i, p) for i in range(n)]
        rng = random.Random(0)
        for dnum in range(1, n):
            delta = dnum/n
            if delta < 0.45 or delta > 0.95:
                continue
            worst, cnt = 0, 0
            for _ in range(6):
                f1 = [rng.randrange(p) for _ in range(n)]
                f2 = [rng.randrange(1, p) for _ in range(n)]
                for co in itertools.product(range(p), repeat=min(k, 3)):
                    co = list(co) + [rng.randrange(p) for _ in range(k-len(co))]
                    u = [sum(co[j]*pow(x, j, p) for j in range(k)) % p for x in L]
                    good = sum(1 for g in range(p)
                               if sum(1 for i in range(n)
                                      if (f1[i]+g*f2[i]) % p == u[i]) >= (1-delta)*n)
                    worst = max(worst, good)
                    cnt += 1
                    if cnt > 900:
                        break
                if cnt > 900:
                    break
            emit({"kind": "onebody", "p": p, "n": n, "k": k, "delta": round(delta, 4),
                  "codewords": cnt, "max_gammas_per_codeword": worst,
                  "lemma_holds": worst <= 1})


if __name__ == "__main__":
    emit({"kind": "start", "budget_s": BUDGET, "argv": sys.argv})
    sweep_onebody()
    sweep_gap()
    emit({"kind": "done", "elapsed": round(time.time()-T0, 1)})
