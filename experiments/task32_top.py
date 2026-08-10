#!/usr/bin/env python3
"""Re-evaluate the TOP syndromes of a family at a larger radius (d=14, the u=16 rung at n=32).
Reads the checkpoints written by task32.py, ranks by Lambda at --rankd, evaluates the top
--ntop at --dmax.  Agent's work.  NOT vouched by the orchestrator."""
import sys, json, glob, time, argparse
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx
from syndrome_tools import words_from_syndrome, stab_from_syndrome
from dihedral_stab import dihedral_pstab
from nw_mitm import MITM, lambda_upto, syndrome_pow

ap = argparse.ArgumentParser()
ap.add_argument("--cell", type=str, default="32,16,97")
ap.add_argument("--glob", type=str, required=True)
ap.add_argument("--rankd", type=int, default=12)
ap.add_argument("--ntop", type=int, default=8)
ap.add_argument("--dmax", type=int, default=14)
ap.add_argument("--shard", type=int, default=0)
ap.add_argument("--nshard", type=int, default=1)
ap.add_argument("--tag", type=str, default="top")
a = ap.parse_args()
n, k, q = [int(x) for x in a.cell.split(",")]
recs = []
for p in sorted(glob.glob(a.glob)):
    recs += json.load(open(p))["records"]
recs = [r for r in recs if len(r["Lambda"]) > a.rankd]
recs.sort(key=lambda r: -r["Lambda"][a.rankd])
seen, top = set(), []
for r in recs:
    key = tuple(r["synd"])
    if key in seen:
        continue
    seen.add(key)
    top.append(r)
    if len(top) >= a.ntop:
        break
top = top[a.shard::a.nshard]
print(f"# {len(top)} words, ranked by Lambda_{a.rankd}, re-evaluated to d={a.dmax}", flush=True)
ctx = Ctx(n, k, q, build_subsets=False)
mit = MITM(ctx)
S = np.array([r["synd"] for r in top], dtype=np.int64)
F = ctx.canon(words_from_syndrome(ctx, S))
lin, prj = stab_from_syndrome(S, n, k)
dor, dre = dihedral_pstab(ctx, S)
SP = syndrome_pow(ctx, F)
out = dict(n=n, k=k, q=q, tag=a.tag, dmax=a.dmax, records=[])
path = f"/home/user/proxigap/experiments/lp_data/task32d{a.dmax}_{a.tag}_{q}_{a.shard}.json"
t0 = time.time()
for i in range(len(top)):
    cum, B, N = lambda_upto(mit, SP[i], a.dmax)
    out["records"].append(dict(synd=[int(x) for x in S[i]], prj=int(prj[i]),
                               dih=int(dor[i]), refl=bool(dre[i]),
                               B=[int(x) for x in B], Lambda=[int(x) for x in cum]))
    json.dump(out, open(path, "w"))
    print(f"  {i+1}/{len(top)} ({time.time()-t0:.0f}s) synd_prj={int(prj[i])} "
          f"L12={cum[12]} L{a.dmax}={cum[a.dmax]}", flush=True)
