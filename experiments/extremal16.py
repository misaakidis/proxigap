#!/usr/bin/env python3
"""TASK 1: is 715 the GLOBAL max of Lambda at (n=16,k=8,q=17,d=7)?
Exhaustive over all 17^8 = 7e9 syndromes is infeasible; this covers
  * ALL w-sparse syndromes exhaustively (projective reps), w = 1,2,3[,4]
  * a large uniform random sample
  * hill-climbs seeded from the record and from random
Agent's work.  NOT vouched by the orchestrator."""
import sys, json, time, argparse, itertools
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx
from syndrome_tools import words_from_syndrome, stab_from_syndrome
from dihedral_stab import dihedral_pstab
from fast_lam import FastLam
from branches import proj_reps_on
from task1_n16 import climb

ap = argparse.ArgumentParser()
ap.add_argument("--cell", type=str, default="16,8,17")
ap.add_argument("--d", type=int, default=7)
ap.add_argument("--sparse", type=str, default="1,2,3")
ap.add_argument("--nrand", type=int, default=25000)
ap.add_argument("--nclimb", type=int, default=0)
ap.add_argument("--shard", type=int, default=0)
ap.add_argument("--nshard", type=int, default=1)
ap.add_argument("--tag", type=str, default="a")
a = ap.parse_args()
n, k, q = [int(x) for x in a.cell.split(",")]
d = a.d
ctx = Ctx(n, k, q)
FL = FastLam(ctx)
r = n - k
rng = np.random.default_rng(1000 + a.shard)
best, bestrec = 0, None
out = {"cell": a.cell, "d": d, "families": {}}


def scan(S, name):
    global best, bestrec
    if len(S) == 0:
        return
    t0 = time.time()
    mx, arg = 0, None
    for i0 in range(0, len(S), 20000):
        blk = S[i0:i0 + 20000]
        F = ctx.canon(words_from_syndrome(ctx, blk))
        L = FL.lam(F, chunk=64)[:, d]
        j = int(np.argmax(L))
        if int(L[j]) > mx:
            mx, arg = int(L[j]), [int(x) for x in blk[j]]
    out["families"][name] = dict(nwords=int(len(S)), max=mx, argmax=arg)
    if mx > best:
        best, bestrec = mx, (name, arg)
    print(f"  {name}: {len(S)} words ({time.time()-t0:.0f}s)  max Lambda_{d} = {mx}"
          f"   argmax={arg}", flush=True)


for w in [int(x) for x in a.sparse.split(",") if x]:
    blocks = []
    for combo in itertools.combinations(range(r), w):
        blocks.append(proj_reps_on(q, list(combo), r))
    S = np.concatenate(blocks, axis=0) if blocks else np.zeros((0, r), dtype=np.int64)
    S = S[a.shard::a.nshard]
    scan(S, f"{w}-sparse_exhaustive")

if a.nrand:
    S = rng.integers(0, q, size=(a.nrand, r))
    scan(S, f"random_{a.nrand}")

if a.nclimb:
    rec = np.array([1, 0, 0, 0, 0, 0, 0, 1], dtype=np.int64)
    seeds = [ctx.canon(words_from_syndrome(ctx, rec[None, :]))[0]]
    for _ in range(a.nclimb):
        seeds.append(np.concatenate([np.zeros(k, dtype=np.int64),
                                     rng.integers(0, q, size=r)]))
    bb = 0
    for f0 in seeds:
        v, f = climb(ctx, FL, d, f0, sweeps=60)
        bb = max(bb, v)
    out["families"]["climb"] = dict(nseeds=len(seeds), max=int(bb))
    print(f"  climb ({len(seeds)} seeds): max = {bb}", flush=True)
    if bb > best:
        best = bb

out["BEST"] = best
out["BEST_from"] = bestrec
print(f"== BEST over all families: {best}   (record to beat: 715)", flush=True)
json.dump(out, open(f"/home/user/proxigap/experiments/lp_data/extremal16_{a.tag}_{a.shard}.json",
                    "w"), indent=1)
