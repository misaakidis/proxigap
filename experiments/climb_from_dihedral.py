#!/usr/bin/env python3
"""Hill-climb at n=16,k=8,q=17 SEEDED FROM the exact dihedral maximisers, to test whether
the best reflection-symmetric coset is a local (and plausibly global) maximum of Lambda.
Agent's work.  NOT vouched by the orchestrator."""
import sys, json, time
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx
from syndrome_tools import syndrome_matrix, synd, stab_from_syndrome, words_from_syndrome
from dihedral_stab import dihedral_pstab
from dihedral_lambda import reflection_fixed_syndromes
from fast_lam import FastLam
from task1_n16 import climb

n, k, q = 16, 8, 17
ctx = Ctx(n, k, q); FL = FastLam(ctx); W = syndrome_matrix(ctx)
Sr, _ = reflection_fixed_syndromes(ctx)
Fr = ctx.canon(words_from_syndrome(ctx, Sr))
LAMr = FL.lam(Fr, chunk=64)
res = {}
for d in [4, 5, 6, 7, 8]:
    col = LAMr[:, d]
    order = np.argsort(-col)[:8]           # top-8 reflection-symmetric cosets
    best, bestrec = 0, None
    for i in order:
        v, f = climb(ctx, FL, d, Fr[i], sweeps=60)
        Sf = synd(ctx, f[None, :], W); l, p = stab_from_syndrome(Sf, n, k)
        do, dr = dihedral_pstab(ctx, Sf)
        print(f"  d={d} seed(refl,Lam={int(col[i])}) -> climbed to {v}  prj={int(p[0])} "
              f"dih={int(do[0])} refl={bool(dr[0])} synd={[int(x) for x in Sf[0]]}", flush=True)
        if v > best:
            best, bestrec = v, dict(Lambda=v, synd=[int(x) for x in Sf[0]], prj=int(p[0]),
                                    dih=int(do[0]), refl=bool(dr[0]),
                                    f=[int(x) for x in f])
    res[d] = dict(refl_max=int(col.max()), climbed_best=best, rec=bestrec)
    print(f"== d={d}: reflection-symmetric max = {int(col.max())}, "
          f"climbing from it reaches {best}", flush=True)
json.dump(res, open("/home/user/proxigap/experiments/lp_data/climb_from_dihedral.json", "w"),
          indent=1)
