#!/usr/bin/env python3
"""n=16,k=8: EXACT rotation branch (C_2, hence all C_m) and EXACT reflection branch, at
arbitrary q -- so the refl/rot ratio can be compared across n at FIXED q.
Uses fast_lam (validated) and torus-orbit deduplication (Lambda is constant on torus orbits).
Agent's work.  NOT vouched by the orchestrator."""
import sys, json, time, argparse
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, annealed_ball
from syndrome_tools import words_from_syndrome, stab_from_syndrome
from dihedral_stab import dihedral_pstab
from fast_lam import FastLam
from branches import rotation_family, reflection_family, dedupe

ap = argparse.ArgumentParser()
ap.add_argument("--cell", type=str, default="16,8,97")
ap.add_argument("--out", type=str, default="")
ap.add_argument("--shard", type=int, default=0)
ap.add_argument("--nshard", type=int, default=1)
a = ap.parse_args()
n, k, q = [int(x) for x in a.cell.split(",")]
ctx = Ctx(n, k, q); FL = FastLam(ctx)
res = {"n": n, "k": k, "q": q}
for name in ["rot", "refl"]:
    t0 = time.time()
    if name == "rot":
        S = rotation_family(ctx, 2)
    else:
        S, _ = reflection_family(ctx)
    print(f"  {name}: raw {len(S)}", flush=True)
    S = dedupe(ctx, S)[a.shard::a.nshard]
    print(f"  {name}: torus-deduped shard {len(S)}  ({time.time()-t0:.0f}s)", flush=True)
    F = ctx.canon(words_from_syndrome(ctx, S))
    LAM = FL.lam(F, chunk=64)
    lin, prj = stab_from_syndrome(S, n, k)
    dor, dre = dihedral_pstab(ctx, S)
    best = {}
    for d in range(n - k + 1):
        i = int(np.argmax(LAM[:, d]))
        best[d] = dict(Lambda=int(LAM[i, d]), synd=[int(x) for x in S[i]],
                       prj=int(prj[i]), dih=int(dor[i]), refl=bool(dre[i]))
    res[name] = dict(nclasses=int(len(S)), best={str(d): best[d] for d in best})
    print(f"  {name} best: {[(d, best[d]['Lambda']) for d in best]}  "
          f"({time.time()-t0:.0f}s)", flush=True)
res["annealed"] = {str(d): annealed_ball(n, k, q, d)[0] / annealed_ball(n, k, q, d)[1]
                   for d in range(n - k + 1)}
print("RATIO refl/rot:", {d: round(res['refl']['best'][str(d)]['Lambda'] /
      max(1, res['rot']['best'][str(d)]['Lambda']), 4) for d in range(n - k + 1)})
json.dump(res, open(a.out or f"/home/user/proxigap/experiments/lp_data/branches_n{n}_q{q}_{a.shard}.json", "w"), indent=1)
