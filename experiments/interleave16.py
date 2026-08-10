#!/usr/bin/env python3
"""Lambda(C^{=2}, d) at n=16,k=8,q=17 for d=6,7, by extending a given 1-dim V (a coset) to
2-dim subspaces.  Seeded from the DIHEDRAL maximisers and from random words.
Agent's work.  NOT vouched by the orchestrator."""
import sys, json, time, argparse
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx
from interleave import Interleave
from nw_mitm import syndrome_pow
from syndrome_tools import words_from_syndrome
ap = argparse.ArgumentParser()
ap.add_argument("--ntry", type=int, default=120)
a = ap.parse_args()
n, k, q = 16, 8, 17
ctx = Ctx(n, k, q)
t0 = time.time(); IL = Interleave(ctx, 7); print("precompute %.0fs" % (time.time()-t0), flush=True)
rng = np.random.default_rng(7)
seeds = {
    "dihedral_record_d7 (a_8+a_15, L=715)": [1,0,0,0,0,0,0,1],
    "rotation_record_d6 (L=34)":            [1,0,3,0,4,0,11,0],
    "staircase_u16 (L=673)":                [16,1,0,0,0,0,0,0],
}
for i in range(2):
    seeds[f"random{i}"] = [int(x) for x in rng.integers(0, q, size=8)]
out = {}
for nm, asyn in seeds.items():
    S = np.array([asyn], dtype=np.int64)
    F = ctx.canon(words_from_syndrome(ctx, S))
    s = syndrome_pow(ctx, F)[0]
    base = IL.lam_V(np.array([s], dtype=np.int64))
    best = {6: (int(base[6]), None), 7: (int(base[7]), None)}
    for _ in range(a.ntry):
        t = rng.integers(0, q, size=8)
        B = np.array([s, t], dtype=np.int64)
        R, rank = IL._rref(B.copy())
        if rank < 2:
            continue
        L = IL.lam_V(R[:2])
        for d in (6, 7):
            if L[d] > best[d][0]:
                best[d] = (int(L[d]), [int(x) for x in t])
    out[nm] = dict(base_m1=[int(x) for x in base],
                   best_dim2={str(d): best[d][0] for d in (6, 7)},
                   ratio={str(d): (best[d][0] / int(base[d]) if base[d] else None)
                          for d in (6, 7)})
    print(f"  {nm}: Lambda(C)_d6={int(base[6])} d7={int(base[7])} | "
          f"max over {a.ntry} 2-dim V containing it: d6={best[6][0]} d7={best[7][0]} | "
          f"ratio d6={out[nm]['ratio']['6']} d7={out[nm]['ratio']['7']}", flush=True)
json.dump(out, open("/home/user/proxigap/experiments/lp_data/interleave_n16q17.json", "w"), indent=1)
