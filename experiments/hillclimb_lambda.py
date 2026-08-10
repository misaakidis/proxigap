#!/usr/bin/env python3
"""Hill-climb / restart search for max_f Lambda_d(f) at n=16 (exact per-f evaluation).
Lower bound on the true max; exhaustive is infeasible (q^{n-k} = 17^8 = 7e9 cosets).
Agent's work.  Not vouched by the orchestrator."""
import sys, json, time, argparse
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")
from brute_lambda import gf_tables, mu_n, interp_matrices, coset_wd_batch, run_structured, _js


def evaluate(Fb, SUBS, L, ADD, MUL, n, k, chunk=250):
    outs = []
    for i in range(0, len(Fb), chunk):
        B = coset_wd_batch(Fb[i:i + chunk], SUBS, L, ADD, MUL, n, k)
        outs.append(np.cumsum(B, axis=1))
    return np.concatenate(outs, axis=0)


def climb(n, k, q, d, restarts=6, sweeps=6, seed=0, seed_words=None, tlimit=1e9):
    ADD, MUL, NEG, INV, prim = gf_tables(q)
    pts = mu_n(q, n, MUL, prim)
    SUBS, L = interp_matrices(pts, k, ADD, MUL, NEG, INV)
    rng = np.random.default_rng(seed)
    best, bestf = 0, None
    t0 = time.time()
    starts = []
    if seed_words:
        starts += [np.array(w, dtype=np.int64) for w in seed_words]
    for _ in range(restarts):
        starts.append(np.concatenate([np.zeros(k, dtype=np.int64),
                                      rng.integers(0, q, size=n - k)]))
    for f0 in starts:
        f = f0.copy()
        cur = int(evaluate(f[None, :], SUBS, L, ADD, MUL, n, k)[0, d])
        for sw in range(sweeps):
            improved = False
            for pos in range(n):
                cand = np.tile(f, (q, 1))
                cand[:, pos] = np.arange(q)
                vals = evaluate(cand, SUBS, L, ADD, MUL, n, k)[:, d]
                a = int(np.argmax(vals))
                if int(vals[a]) > cur:
                    cur = int(vals[a]); f = cand[a].copy(); improved = True
                if time.time() - t0 > tlimit:
                    break
            print(f"   sweep {sw} d={d} cur={cur}", flush=True)
            if not improved or time.time() - t0 > tlimit:
                break
        if cur > best:
            best, bestf = cur, [int(x) for x in f]
        print(f"  restart done: best d={d} -> {best}", flush=True)
        if time.time() - t0 > tlimit:
            break
    return best, bestf


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--k", type=int, default=8)
    ap.add_argument("--q", type=int, default=17)
    ap.add_argument("--ds", type=str, default="4,5,6,7,8")
    ap.add_argument("--restarts", type=int, default=4)
    ap.add_argument("--tlimit", type=float, default=600)
    ap.add_argument("--out", type=str, default="")
    a = ap.parse_args()
    st = run_structured(a.n, a.k, a.q, verbose=False)
    seeds = [s["f"] for s in st]
    res = {}
    for d in [int(x) for x in a.ds.split(",")]:
        b, f = climb(a.n, a.k, a.q, d, restarts=a.restarts, seed_words=seeds, tlimit=a.tlimit)
        res[d] = dict(best=b, f=f)
        print(f"== d={d}: best Lambda >= {b}", flush=True)
    if a.out:
        json.dump(_js(dict(hillclimb=res, structured=st)), open(a.out, "w"), indent=1)
