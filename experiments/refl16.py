#!/usr/bin/env python3
"""n=16 reflection branch at large q: EXACT on the sparse pair family (support inside one
reflection orbit {j, M-j}) + a uniform SAMPLE of the full reflection-fixed subspace.
The pair family is where the n=16, q=17 record (Lambda_7 = 715, syndrome a_8 + a_15) lived,
so it is enumerated exactly; the rest of the 8-dimensional reflection subspace is sampled.
Agent's work.  NOT vouched by the orchestrator."""
import sys, json, argparse
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx
from syndrome_tools import words_from_syndrome
from dihedral_stab import dihedral_pstab
from fast_lam import FastLam
from branches import pair_family, reflection_family, dedupe

ap = argparse.ArgumentParser()
ap.add_argument("--cell", type=str, default="16,8,97")
ap.add_argument("--nsample", type=int, default=40000)
ap.add_argument("--shard", type=int, default=0)
a = ap.parse_args()
n, k, q = [int(x) for x in a.cell.split(",")]
ctx = Ctx(n, k, q)
FL = FastLam(ctx)
rng = np.random.default_rng(100 + a.shard)
parts = {}
if a.shard == 0:
    parts["pair1_exact"] = dedupe(ctx, pair_family(ctx, 1))
Ss, _ = reflection_family(ctx, rng=rng, nsample=a.nsample)
parts["refl_sample"] = Ss
res = {"n": n, "k": k, "q": q, "shard": a.shard}
for nm, S in parts.items():
    if len(S) == 0:
        continue
    F = ctx.canon(words_from_syndrome(ctx, S))
    LAM = FL.lam(F, chunk=64)
    do, dr = dihedral_pstab(ctx, S)
    best = {}
    for d in range(n - k + 1):
        i = int(np.argmax(LAM[:, d]))
        best[str(d)] = dict(Lambda=int(LAM[i, d]), synd=[int(x) for x in S[i]],
                            dih=int(do[i]), refl=bool(dr[i]))
    res[nm] = dict(nwords=int(len(S)), best=best)
    print(f"  {nm} ({len(S)} words): " +
          " ".join(f"d{d}:{best[str(d)]['Lambda']}" for d in range(n - k + 1)), flush=True)
json.dump(res, open(f"/home/user/proxigap/experiments/lp_data/refl16_{q}_{a.shard}.json", "w"),
          indent=1)
