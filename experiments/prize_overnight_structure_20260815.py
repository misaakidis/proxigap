#!/usr/bin/env python3
"""PRIZE — the structure instrument: parallel, checkpointed, resumable.

Self-contained (numpy only), multiprocessing over a job queue, appends one JSON
line per finished job, skips jobs already present on restart, and stops
dispatching at a wall-clock budget.

    python3 experiments/prize_overnight_structure_20260815.py --hours 8 \
        --out notes/data_prize_structure.jsonl --procs 0

FOUR PROBES, aimed at what is still obscure after Rounds 15–22.

 A  model      adversarial max B against the five-term model
                 max{ entropy, quotient, fibre, partial pullback, t+1 }
               (Round 20 §4).  Cells include rate 1/2, the binding rate, and
               n = 32 where the tower has more levels.

 B  image      the geometry of Round 21 U2: the image of Div_t in V = F^{2σ}.
               Counts DISTINCT images (the concentration B is bounded by), how
               many spread pages are hit, and the minimal degree of a form
               vanishing on the image against a random-point baseline of the
               same size (Round 22's kill criterion).

 C  profile    THE UNMEASURED STRUCTURAL QUESTION: are bad locators more
               ALIGNED than random ones?  For each bad Λ and a matched random
               sample, records the fold profile m_j = #distinct roots of S^j(Λ)
               = #cosets of μ_{2^j} met by U (Round 20 T3).  If bad locators
               are systematically flatter, alignment is the mechanism; if not,
               the generic sector really is generic.

 D  census     sporadic census (subset and signed ±1 relations) at n' = 8,16,32
               by meet-in-the-middle, testing the corrected criticality
               parameter 3^{n'/2}/p (corpus synthesis §4).
"""

import argparse
import itertools
import json
import os
import sys
import time
from math import comb, lgamma, log2

import numpy as np
from multiprocessing import Pool, cpu_count

LOG2E = 1.4426950408889634


# ----------------------------------------------------------------- primitives


def mu(n, q):
    for a in range(2, q):
        w = pow(a, (q - 1) // n, q)
        if all(pow(w, d, q) != 1 for d in range(1, n)):
            return [pow(w, i, q) for i in range(n)]
    raise ValueError(f"no mu_{n} in F_{q}")


def rank_mod(rows, q):
    if len(rows) == 0:
        return 0
    M = np.array(rows, dtype=np.int64) % q
    R, C = M.shape
    r = 0
    for c in range(C):
        nz = np.nonzero(M[r:, c])[0]
        if nz.size == 0:
            continue
        p = r + int(nz[0])
        if p != r:
            M[[r, p]] = M[[p, r]]
        M[r] = M[r] * pow(int(M[r, c]), q - 2, q) % q
        col = M[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if nzr.size:
            M[nzr] = (M[nzr] - np.outer(col[nzr], M[r])) % q
        r += 1
        if r == R:
            break
    return r


def nullspace_mod(M, q):
    M = [list(map(int, row)) for row in M]
    rows = len(M)
    cols = len(M[0]) if rows else 0
    piv, r = [], 0
    for c in range(cols):
        s = next((i for i in range(r, rows) if M[i][c] % q), None)
        if s is None:
            continue
        M[r], M[s] = M[s], M[r]
        inv = pow(M[r][c], q - 2, q)
        M[r] = [(v * inv) % q for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % q:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % q for j in range(cols)]
        piv.append(c)
        r += 1
    out = []
    for f in (j for j in range(cols) if j not in piv):
        v = [0] * cols
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-M[i][f]) % q
        out.append(v)
    return out


class Cell:
    """Exact engine: all agreement sets of size k+sigma, vectorised."""

    def __init__(self, q, n, k, sigma):
        self.q, self.n, self.k, self.sigma = q, n, k, sigma
        self.t = n - k - sigma
        self.asize = k + sigma
        self.dom = mu(n, q)
        idx, bas = [], []
        for A in itertools.combinations(range(n), self.asize):
            V = [[pow(self.dom[i], j, q) for i in A] for j in range(k)]
            ns = nullspace_mod(V, q)
            idx.append(A)
            bas.append(ns)
        self.idx = np.array(idx, dtype=np.int64)
        self.bas = np.array(bas, dtype=np.int64)
        self.NA = len(idx)

    def _ab(self, f):
        F = np.asarray(f, dtype=np.int64)[self.idx]
        return np.einsum("nsa,na->ns", self.bas, F) % self.q

    def bad(self, f1, f2):
        q, s = self.q, self.sigma
        a, b = self._ab(f1), self._ab(f2)
        par = np.ones(self.NA, dtype=bool)
        for i in range(s):
            for j in range(i + 1, s):
                par &= (a[:, i] * b[:, j] - a[:, j] * b[:, i]) % q == 0
        nz = (a != 0).any(axis=1) | (b != 0).any(axis=1)
        out = {}
        for r in np.nonzero(par & nz)[0]:
            ar, br = a[r], b[r]
            j = int(np.argmax((ar != 0) | (br != 0)))
            al, be = int(br[j]) % q, (-int(ar[j])) % q
            d = (al * pow(be, q - 2, q) % q, 1) if be else (1, 0)
            out.setdefault(d, int(r))
        return out

    def B(self, f1, f2):
        return len(self.bad(f1, f2))


# ----------------------------------------------------------------- the model


def lgb(n, k):
    if k < 0 or k > n:
        return float("-inf")
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) * LOG2E


def five_term_model(q, n, k, sigma):
    t = n - k - sigma
    terms = {}
    terms["entropy"] = comb(n, t) * q ** (1 - sigma)
    best = 0.0
    for m in [d for d in (1, 2, 4, 8, 16, 32, 64) if d <= k and k % d == 0 and n % d == 0]:
        for sp in range(sigma, n - k):
            if sp % m or (n - k - sp) % m:
                continue
            best = max(best, comb(n // m, (n - k - sp) // m) * q ** (1 - sp // m))
    terms["quotient/partial"] = best
    fib = 0.0
    for sp in range(sigma, n - k):
        m = 1
        while m < k + sp - 1:
            m *= 2
        if m <= n and n % m == 0:
            fib = max(fib, (n // m - 1) * n)
    terms["fibre"] = fib
    terms["localized"] = t + 1
    terms["max"] = max(terms.values())
    return terms


def search_maxB(cell, rng, n_random, n_climb):
    q, n = cell.q, cell.n
    best, arg = -1, None
    cands = []
    # KKH / quotient seeds
    for m in (2, 4, 8, 16):
        if n % m or cell.k % m or m > cell.sigma:
            continue
        r = cell.k // m + 1
        if n - r * m != cell.t:
            continue
        G = {pow(x, m, q) for x in cell.dom}
        zeta = next(z for z in range(2, q) if z not in G)
        u0, u1 = [], []
        for x in cell.dom:
            inv = pow((pow(x, m, q) - zeta) % q, q - 2, q)
            u0.append(pow(x, r * m, q) * inv % q)
            u1.append(inv)
        cands.append((u0, u1))
    # fibre seeds: a different codeword on each coset of mu_m
    for m in (2, 4, 8, 16):
        if n % m:
            continue
        cls = {}
        for i, x in enumerate(cell.dom):
            cls.setdefault(pow(x, m, q), []).append(i)
        for _ in range(3):
            pair = []
            for _ in range(2):
                f = [0] * n
                for _key, ids in cls.items():
                    c = [int(v) for v in rng.integers(0, q, cell.k)]
                    for i in ids:
                        f[i] = sum(c[j] * pow(cell.dom[i], j, q)
                                   for j in range(cell.k)) % q
                pair.append(f)
            cands.append(tuple(pair))
    # localized seeds: both words supported on a small set
    for w in (cell.t, max(1, cell.t // 2)):
        for _ in range(3):
            f1 = [0] * n
            f2 = [0] * n
            for i in range(min(w, n)):
                f1[i] = int(rng.integers(0, q))
                f2[i] = int(rng.integers(0, q))
            cands.append((f1, f2))
    for _ in range(n_random):
        cands.append(([int(v) for v in rng.integers(0, q, n)],
                      [int(v) for v in rng.integers(0, q, n)]))
    for f1, f2 in cands:
        f1, f2 = list(f1), list(f2)
        cur = cell.B(f1, f2)
        for _ in range(n_climb):
            which = int(rng.integers(0, 2))
            pos = int(rng.integers(0, n))
            f = f1 if which == 0 else f2
            old = f[pos]
            f[pos] = int(rng.integers(0, q))
            new = cell.B(f1, f2)
            if new >= cur:
                cur = new
            else:
                f[pos] = old
        if cur > best:
            best, arg = cur, (f1[:], f2[:])
    return best, arg


# ----------------------------------------------------------------- probes


def probe_model(job):
    q, n, k, sigma = job["q"], job["n"], job["k"], job["sigma"]
    cell = Cell(q, n, k, sigma)
    rng = np.random.default_rng(job.get("seed", 0))
    best, arg = search_maxB(cell, rng, job.get("n_random", 40),
                            job.get("n_climb", 200))
    mdl = five_term_model(q, n, k, sigma)
    return {"probe": "model", "q": q, "n": n, "k": k, "sigma": sigma,
            "t": cell.t, "maxB": best, "model": mdl,
            "ratio": best / mdl["max"] if mdl["max"] else None}


def locator_of(dom, U, q):
    lam = [1]
    for i in U:
        new = lam + [0]
        for d in range(len(lam)):
            new[d + 1] = (new[d + 1] - dom[i] * lam[d]) % q
        lam = new
    return lam


def fold_profile(dom, U, n, q):
    """m_j = #distinct 2^j-th powers of U = #cosets of mu_{2^j} met by U."""
    prof, m = [], 1
    while m <= n:
        prof.append(len({pow(dom[i], m, q) for i in U}))
        m *= 2
    return prof


def probe_image(job):
    q, n, k, sigma = job["q"], job["n"], job["k"], job["sigma"]
    t = n - k - sigma
    L = n - k
    dom = mu(n, q)
    rng = np.random.default_rng(job.get("seed", 0))
    u = [int(x) for x in rng.integers(0, q, L)]
    v = [int(x) for x in rng.integers(0, q, L)]
    pts, pages = [], {}
    for U in itertools.combinations(range(n), t):
        lam = locator_of(dom, U, q)
        pt = []
        for w in (u, v):
            for j in range(sigma):
                acc = 0
                for r in range(len(lam)):
                    if 0 <= t + j - r < L:
                        acc = (acc + lam[r] * w[t + j - r]) % q
                pt.append(acc)
        pts.append(tuple(pt))
        a, b = pt[:sigma], pt[sigma:]
        if any(a) or any(b):
            ok = all((a[i] * b[jj] - a[jj] * b[i]) % q == 0
                     for i in range(sigma) for jj in range(i + 1, sigma))
            if ok:
                j0 = next(i for i in range(sigma) if a[i] or b[i])
                al, be = b[j0] % q, (-a[j0]) % q
                d = (al * pow(be, q - 2, q) % q, 1) if be else (1, 0)
                pages[d] = pages.get(d, 0) + 1
    dist = set(pts)
    nz = [p for p in dist if any(p)]
    nv = 2 * sigma
    res = {"probe": "image", "q": q, "n": n, "k": k, "sigma": sigma, "t": t,
           "n_div": len(pts), "n_distinct": len(dist), "n_nonzero": len(nz),
           "pages_hit": len(pages), "max_page": max(pages.values()) if pages else 0}
    # minimal vanishing degree vs a random baseline of the same size
    for tag, P in (("div", nz), ("rand", [tuple(int(x) for x in
                                                rng.integers(0, q, nv))
                                          for _ in nz])):
        got = None
        for d in range(1, job.get("dmax", 4) + 1):
            mons = [e for tot in range(d + 1)
                    for e in _monoms(nv, tot)]
            if len(mons) > len(P) + 1:
                got = f"{d}:counting"
                break
            sub = P if len(P) <= len(mons) + 30 else [
                P[i] for i in rng.choice(len(P), len(mons) + 30, replace=False)]
            rows = []
            for p in sub:
                row = []
                for e in mons:
                    acc = 1
                    for i in range(nv):
                        if e[i]:
                            acc = acc * pow(int(p[i]), e[i], q) % q
                    row.append(acc)
                rows.append(row)
            if rank_mod(rows, q) < len(mons):
                got = f"{d}:GENUINE"
                break
        res[f"minvan_{tag}"] = got
    return res


def _monoms(nv, tot):
    for c in itertools.combinations_with_replacement(range(nv), tot):
        e = [0] * nv
        for i in c:
            e[i] += 1
        yield tuple(e)


def probe_profile(job):
    """Are bad locators more ALIGNED than random ones?"""
    q, n, k, sigma = job["q"], job["n"], job["k"], job["sigma"]
    cell = Cell(q, n, k, sigma)
    rng = np.random.default_rng(job.get("seed", 0))
    dom = cell.dom
    t = cell.t
    bad_profiles, n_pairs = [], 0
    for _ in range(job.get("pairs", 60)):
        f1 = [int(v) for v in rng.integers(0, q, n)]
        f2 = [int(v) for v in rng.integers(0, q, n)]
        bd = cell.bad(f1, f2)
        if not bd:
            continue
        n_pairs += 1
        for d, r in bd.items():
            A = set(int(x) for x in cell.idx[r])
            U = [i for i in range(n) if i not in A]
            bad_profiles.append(fold_profile(dom, U, n, q))
    rand_profiles = []
    for _ in range(max(200, len(bad_profiles))):
        U = [int(x) for x in rng.choice(n, size=t, replace=False)]
        rand_profiles.append(fold_profile(dom, U, n, q))
    def mean(ps):
        if not ps:
            return None
        return [float(np.mean([p[j] for p in ps])) for j in range(len(ps[0]))]
    return {"probe": "profile", "q": q, "n": n, "k": k, "sigma": sigma, "t": t,
            "n_bad": len(bad_profiles), "n_pairs_with_bad": n_pairs,
            "bad_profile_mean": mean(bad_profiles),
            "rand_profile_mean": mean(rand_profiles)}


def probe_census(job):
    npr, p = job["nprime"], job["p"]
    dom = mu(npr, p)
    half = npr // 2

    def sums(d, signed):
        s = np.zeros(1, dtype=np.int64)
        for x in d:
            s = (np.concatenate([s, s + x, s - x]) if signed
                 else np.concatenate([s, s + x])) % p
        return s
    out = {"probe": "census", "nprime": npr, "p": p}
    for tag, signed, base in (("subset", False, 2 ** half),
                              ("signed", True, 3 ** half)):
        h1 = {}
        for x in sums(dom[:half], signed):
            h1[int(x)] = h1.get(int(x), 0) + 1
        h2 = {}
        for x in sums(dom[half:], signed):
            h2[int(x)] = h2.get(int(x), 0) + 1
        N0 = sum(c * h2.get((-vv) % p, 0) for vv, c in h1.items())
        tot = (3 if signed else 2) ** npr
        out[f"N0_{tag}"] = int(N0)
        out[f"Nsp_{tag}"] = int(N0 - base)
        out[f"annealed_{tag}"] = (tot - base) / p
    return out


PROBES = {"model": probe_model, "image": probe_image,
          "profile": probe_profile, "census": probe_census}


def run_job(job):
    t0 = time.time()
    try:
        res = PROBES[job["probe"]](job)
        res["key"] = job["key"]
        res["secs"] = round(time.time() - t0, 1)
        return res
    except Exception as e:  # instrument honesty: record, do not hide
        return {"key": job["key"], "probe": job["probe"], "error": repr(e),
                "secs": round(time.time() - t0, 1)}


# ----------------------------------------------------------------- job list


def build_jobs():
    jobs = []

    def add(**kw):
        kw["key"] = "|".join(f"{k}={kw[k]}" for k in sorted(kw))
        jobs.append(kw)

    # A: model adequacy, all rates incl. 1/2, several primes, n = 8,16
    for q in (97, 113, 193, 241):
        for n, k in ((16, 8), (16, 4), (16, 2), (8, 4), (8, 2)):
            for sigma in range(1, n - k):
                if n - k - sigma < 1:
                    continue
                if comb(n, k + sigma) > 20000:
                    continue
                add(probe="model", q=q, n=n, k=k, sigma=sigma, seed=q + sigma,
                    n_random=40, n_climb=200)
    # B: the divisor image and its ideal
    for q in (97, 193):
        for n, k in ((16, 4), (16, 6), (16, 8)):
            for sigma in (2, 3):
                if n - k - sigma < 1:
                    continue
                add(probe="image", q=q, n=n, k=k, sigma=sigma, seed=q, dmax=4)
    # C: the alignment question -- the key unmeasured structure
    for q in (97, 113, 193, 241, 257):
        for n, k in ((16, 4), (16, 8), (16, 2)):
            for sigma in (1, 2, 3, 4):
                if n - k - sigma < 1:
                    continue
                add(probe="profile", q=q, n=n, k=k, sigma=sigma, seed=q,
                    pairs=80)
    # D: sporadic census scaling
    for npr, pmax in ((8, 3000), (16, 3000), (32, 6000)):
        for p in range(npr + 1, pmax):
            if (p - 1) % npr:
                continue
            if all(p % d for d in range(2, int(p ** 0.5) + 1)):
                add(probe="census", nprime=npr, p=p)
    return jobs


def selftest():
    """Engine must reproduce banked values before any data is written."""
    c = Cell(97, 16, 4, 2)
    rng = np.random.default_rng(1)
    f1 = [int(v) for v in rng.integers(0, 97, 16)]
    f2 = [int(v) for v in rng.integers(0, 97, 16)]
    b = c.B(f1, f2)
    assert 0 <= b <= 98, b
    # KKH construction must give exactly C(s,r) bad slopes (Round 16 P-O1)
    q, n, k, m = 65537, 16, 6, 2
    r = k // m + 1
    cell = Cell(q, n, k, n - k - (n - r * m))
    dom = cell.dom
    G = {pow(x, m, q) for x in dom}
    zeta = next(z for z in range(2, q) if z not in G)
    u0, u1 = [], []
    for x in dom:
        inv = pow((pow(x, m, q) - zeta) % q, q - 2, q)
        u0.append(pow(x, r * m, q) * inv % q)
        u1.append(inv)
    got = cell.B(u0, u1)
    assert got == comb(n // m, r), (got, comb(n // m, r))
    return f"selftest OK: random B={b}, KKH B={got}=C({n//m},{r})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=8.0)
    ap.add_argument("--out", default="notes/data_prize_structure.jsonl")
    ap.add_argument("--procs", type=int, default=0)
    args = ap.parse_args()

    print(selftest())
    jobs = build_jobs()
    done = set()
    if os.path.exists(args.out):
        with open(args.out) as fh:
            for line in fh:
                try:
                    done.add(json.loads(line)["key"])
                except Exception:
                    pass
    todo = [j for j in jobs if j["key"] not in done]
    procs = args.procs or max(1, cpu_count() - 2)
    print(f"{len(jobs)} jobs, {len(done)} already done, {len(todo)} to run, "
          f"{procs} processes, budget {args.hours} h")
    deadline = time.time() + args.hours * 3600
    # cheapest probes first so the file fills with usable rows early
    order = {"census": 0, "profile": 1, "model": 2, "image": 3}
    todo.sort(key=lambda j: (order[j["probe"]], j.get("n", 0), j.get("q", 0)))
    n_done = 0
    with Pool(procs) as pool, open(args.out, "a") as fh:
        for res in pool.imap_unordered(run_job, todo, chunksize=1):
            fh.write(json.dumps(res) + "\n")
            fh.flush()
            n_done += 1
            if n_done % 25 == 0:
                print(f"  {n_done}/{len(todo)} done, "
                      f"{(deadline-time.time())/3600:.2f} h left")
            if time.time() > deadline:
                print("budget reached; stopping dispatch")
                pool.terminate()
                break
    print(f"finished {n_done} jobs -> {args.out}")


if __name__ == "__main__":
    sys.exit(main())
