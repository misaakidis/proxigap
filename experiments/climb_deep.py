#!/usr/bin/env python3
"""Deeper hill-climb at n=16,k=8,q=17 for a firmer LOWER bound on Lambda at d=6,7,
seeded from (a) the best words known, (b) random, (c) the exact Lambda_H maximisers.
Reports the torus and dihedral stabiliser of every local optimum.
Agent's work.  NOT vouched by the orchestrator."""
import sys, json, time, argparse
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx
from syndrome_tools import syndrome_matrix, synd, stab_from_syndrome, words_from_syndrome
from dihedral_stab import dihedral_pstab
from fast_lam import FastLam
from task1_n16 import climb

ap = argparse.ArgumentParser()
ap.add_argument("--d", type=int, required=True)
ap.add_argument("--restarts", type=int, default=25)
ap.add_argument("--seed", type=int, default=5)
a = ap.parse_args()
n, k, q, d = 16, 8, 17, a.d
ctx = Ctx(n, k, q); FL = FastLam(ctx); W = syndrome_matrix(ctx)
rng = np.random.default_rng(a.seed)
seeds = []
known = json.load(open("/home/user/proxigap/experiments/lp_data/task1_n16_q17.json"))
for r in known.get("climb_random", {}).get(str(d), {}).get("records", []):
    seeds.append(np.array(r["f"], dtype=np.int64))
for s in known.get("staircase", []):
    seeds.append(np.array(s["f"], dtype=np.int64))
for h, v in known.get("exact_Lambda_H", {}).get(str(d), {}).items():
    seeds.append(ctx.canon(words_from_syndrome(
        ctx, np.array([v["argmax_synd"]], dtype=np.int64)))[0])
for _ in range(a.restarts):
    seeds.append(np.concatenate([np.zeros(k, dtype=np.int64),
                                 rng.integers(0, q, size=n - k)]))
best, bestf, recs = 0, None, []
t0 = time.time()
for i, f0 in enumerate(seeds):
    v, f = climb(ctx, FL, d, f0, sweeps=60)
    Sf = synd(ctx, f[None, :], W)
    l, p = stab_from_syndrome(Sf, n, k)
    do, dr = dihedral_pstab(ctx, Sf)
    recs.append(dict(Lambda=v, synd=[int(x) for x in Sf[0]], prj=int(p[0]),
                     dih=int(do[0]), refl=bool(dr[0]), f=[int(x) for x in f]))
    if v > best:
        best, bestf = v, [int(x) for x in f]
    print(f"  seed {i}: Lambda={v} prj={int(p[0])} dih_order={int(do[0])} "
          f"refl={bool(dr[0])} synd={[int(x) for x in Sf[0]]} ({time.time()-t0:.0f}s)",
          flush=True)
top = [r for r in recs if r["Lambda"] == best]
print(f"== d={d}: BEST Lambda >= {best}   #local optima at best = {len(top)}")
print(f"   torus prj-stab of the best: {sorted(set(r['prj'] for r in top))}")
print(f"   dihedral stab order of the best: {sorted(set(r['dih'] for r in top))}")
json.dump(dict(d=d, best=best, bestf=bestf, records=recs),
          open(f"/home/user/proxigap/experiments/lp_data/climb_deep_d{d}.json", "w"), indent=1)
