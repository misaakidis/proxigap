#!/usr/bin/env python3
"""
TASK 1(c)/(d): the symmetry test at n=16,k=8 (and n=32,k=16), sampled.

Four independent probes:
  A) EXACT Lambda_H for every NONTRIVIAL subgroup H <= mu_n.  Using syndrome_tools: the coset
     is the high-coefficient vector s = (a_k..a_{n-1}); the torus acts diagonally with
     character j; so projective stabiliser order = gcd({j-j0 : j in supp} u {n}).  Hence
     "prj stabiliser divisible by h"  <=>  "supp(s) lies in ONE residue class mod h".
     Enumerating those (projectively, since Lambda(c*s) = Lambda(s)) is exhaustive and cheap.
  B) The staircase / coset-construction words for every u | n.
  C) A large uniform random sample of cosets.
  D) HILL-CLIMB SEEDED FROM RANDOM (the sharp test): does the climb converge to a coset of
     nontrivial torus stabiliser, or to an asymmetric one with strictly larger Lambda?

Agent's work.  NOT vouched by the orchestrator.
"""
import sys, json, time, argparse
from math import comb, gcd
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, annealed_ball, annealed_subset
from syndrome_tools import syndrome_matrix, synd, stab_from_syndrome, words_from_syndrome
from fast_lam import FastLam
from brute_lambda import staircase_count, run_structured


def proj_reps(q, positions, r):
    """syndromes in F_q^r supported inside `positions`, first nonzero = 1 (projective reps)."""
    m = len(positions)
    out = []
    for lead in range(m):
        t = m - lead - 1
        cnt = q ** t
        idx = np.arange(cnt, dtype=np.int64)
        digs = np.empty((cnt, t), dtype=np.int64)
        x = idx.copy()
        for j in range(t - 1, -1, -1):
            digs[:, j] = x % q
            x //= q
        S = np.zeros((cnt, r), dtype=np.int64)
        S[:, positions[lead]] = 1
        for a in range(t):
            S[:, positions[lead + 1 + a]] = digs[:, a]
        out.append(S)
    return np.concatenate(out, axis=0)


def exact_Lambda_H(ctx, FL, verbose=True):
    """EXACT Lambda_H for every nontrivial h | n.  Returns (S, LAM, prj, lin)."""
    n, k, q = ctx.n, ctx.k, ctx.q
    r = n - k
    blocks = [np.zeros((1, r), dtype=np.int64)]
    for res in range(2):                       # residue classes mod 2 of the exponent j
        pos = [t for t in range(r) if (k + t) % 2 == res]
        blocks.append(proj_reps(q, pos, r))
    S = np.concatenate(blocks, axis=0)
    F = words_from_syndrome(ctx, S)
    if verbose:
        print(f"  Lambda_H: {len(S)} projective classes with supp in one class mod 2",
              flush=True)
    t0 = time.time()
    LAM = FL.lam(F, chunk=64)
    lin, prj = stab_from_syndrome(S, n, k)
    if verbose:
        print(f"    evaluated in {time.time()-t0:.1f}s", flush=True)
    return S, F, LAM, lin, prj


def climb(ctx, FL, d, f0, sweeps=40):
    n, q = ctx.n, ctx.q
    f = np.asarray(f0, dtype=np.int64).copy()
    cur = int(FL.lam(f[None, :])[0, d])
    for _ in range(sweeps):
        improved = False
        for pos in range(n):
            cand = np.tile(f, (q, 1))
            cand[:, pos] = np.arange(q)
            vals = FL.lam(cand, chunk=q)[:, d]
            a = int(np.argmax(vals))
            if int(vals[a]) > cur:
                cur, f, improved = int(vals[a]), cand[a].copy(), True
        if not improved:
            break
    return cur, f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", type=str, default="16,8,17")
    ap.add_argument("--ds", type=str, default="4,5,6,7,8")
    ap.add_argument("--nrand", type=int, default=40000)
    ap.add_argument("--restarts", type=int, default=12)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--skip", type=str, default="")
    ap.add_argument("--out", type=str, default="")
    a = ap.parse_args()
    n, k, q = [int(x) for x in a.cell.split(",")]
    ds = [int(x) for x in a.ds.split(",")]
    skip = set(a.skip.split(","))
    ctx = Ctx(n, k, q)
    FL = FastLam(ctx)
    W = syndrome_matrix(ctx)
    res = dict(n=n, k=k, q=q)

    # --- benchmarks
    bench = {}
    for d in ds:
        an, ad = annealed_ball(n, k, q, d)
        g = n - k - d
        u = n // g if g > 0 and n % g == 0 else None
        stair = None
        if u and (q - 1) % u == 0 and (k * u) % n == 0 and (k * u // n + 1) <= u:
            stair = staircase_count(q, u, k, n, ctx.MUL, ctx.prim, ctx.ADD)[0]
        bench[d] = dict(annealed_ball=an / ad, annealed_subset=comb(n, d) / q ** g if g >= 0 else None,
                        rung_u=u, staircase_Fq=stair)
        print(f"  d={d}: annealed={an/ad:.6g}  rung u={u}  staircase_Fq={stair}", flush=True)
    res["bench"] = bench

    # --- A: exact Lambda_H
    if "A" not in skip:
        S, F, LAM, lin, prj = exact_Lambda_H(ctx, FL)
        LH = {}
        for d in ds:
            col = LAM[:, d]
            row = {}
            for h in [x for x in range(2, n + 1) if n % x == 0]:
                sel = (prj % h == 0)
                if sel.any():
                    i = int(np.flatnonzero(sel)[np.argmax(col[sel])])
                    row[h] = dict(Lambda_H=int(col[i]), argmax_synd=[int(x) for x in S[i]],
                                  prj=int(prj[i]), lin=int(lin[i]))
            LH[d] = row
            print(f"  EXACT Lambda_H  d={d}: " +
                  "  ".join(f"h={h}:{v['Lambda_H']}" for h, v in row.items()), flush=True)
        res["exact_Lambda_H"] = LH

    # --- B: staircase words
    if "B" not in skip:
        st = run_structured(n, k, q, verbose=False)
        for s in st:
            Sf = synd(ctx, np.array([s["f"]], dtype=np.int64), W)
            l, p = stab_from_syndrome(Sf, n, k)
            s["synd"] = [int(x) for x in Sf[0]]
            s["lin_stab"], s["prj_stab"] = int(l[0]), int(p[0])
            print(f"  staircase u={s['u']}: d={s['d']} count={s['subset_count']} "
                  f"Lambda_at_d={s['Lambda_at_d']} synd={s['synd']} "
                  f"lin={s['lin_stab']} prj={s['prj_stab']}", flush=True)
        res["staircase"] = st

    # --- C: random sample
    if "C" not in skip:
        rng = np.random.default_rng(a.seed)
        best = {d: (0, None) for d in ds}
        t0 = time.time()
        B = 2000
        for i0 in range(0, a.nrand, B):
            Fb = np.concatenate([np.zeros((B, k), dtype=np.int64),
                                 rng.integers(0, q, size=(B, n - k))], axis=1)
            L = FL.lam(Fb, chunk=64)
            for d in ds:
                j = int(np.argmax(L[:, d]))
                if int(L[j, d]) > best[d][0]:
                    best[d] = (int(L[j, d]), [int(x) for x in Fb[j]])
            print(f"    random {i0+B}/{a.nrand} ({time.time()-t0:.0f}s) "
                  f"best={{ {', '.join(f'{d}:{best[d][0]}' for d in ds)} }}", flush=True)
        rr = {}
        for d in ds:
            Sf = synd(ctx, np.array([best[d][1]], dtype=np.int64), W)
            l, p = stab_from_syndrome(Sf, n, k)
            rr[d] = dict(best=best[d][0], f=best[d][1], synd=[int(x) for x in Sf[0]],
                         lin=int(l[0]), prj=int(p[0]))
            print(f"  RANDOM d={d}: best={best[d][0]} lin={int(l[0])} prj={int(p[0])}",
                  flush=True)
        res["random"] = rr

    # --- D: hill-climb from RANDOM seeds
    if "D" not in skip:
        rng = np.random.default_rng(a.seed + 100)
        hc = {}
        for d in ds:
            recs = []
            t0 = time.time()
            for rst in range(a.restarts):
                f0 = np.concatenate([np.zeros(k, dtype=np.int64),
                                     rng.integers(0, q, size=n - k)])
                v, f = climb(ctx, FL, d, f0)
                Sf = synd(ctx, f[None, :], W)
                l, p = stab_from_syndrome(Sf, n, k)
                recs.append(dict(Lambda=v, f=[int(x) for x in f],
                                 synd=[int(x) for x in Sf[0]], lin=int(l[0]), prj=int(p[0])))
                print(f"    climb d={d} restart {rst}: Lambda={v} lin={int(l[0])} "
                      f"prj={int(p[0])} ({time.time()-t0:.0f}s)", flush=True)
            bestv = max(r["Lambda"] for r in recs)
            hist_all, hist_top = {}, {}
            for r in recs:
                hist_all[r["prj"]] = hist_all.get(r["prj"], 0) + 1
                if r["Lambda"] == bestv:
                    hist_top[r["prj"]] = hist_top.get(r["prj"], 0) + 1
            hc[d] = dict(records=recs, best=bestv,
                         prj_hist_all_local_optima=hist_all, prj_hist_at_best=hist_top)
            print(f"  CLIMB(random seed) d={d}: best={bestv} "
                  f"prj-stab hist of local optima={hist_all}  at-best={hist_top}", flush=True)
        res["climb_random"] = hc

    if a.out:
        json.dump(res, open(a.out, "w"), indent=1)
        print("wrote", a.out)


if __name__ == "__main__":
    main()
