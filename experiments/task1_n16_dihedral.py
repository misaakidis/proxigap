#!/usr/bin/env python3
"""EXACT Lambda_H at n=16,k=8 for every nontrivial subgroup H of the DIHEDRAL monomial
automorphism group (order 2n), = max(torus part already computed, reflection part).
Agent's work.  NOT vouched by the orchestrator."""
import sys, json, time
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx
from syndrome_tools import words_from_syndrome, stab_from_syndrome
from dihedral_lambda import reflection_fixed_syndromes
from fast_lam import FastLam
from task1_n16 import exact_Lambda_H

n, k, q = 16, 8, 17
ctx = Ctx(n, k, q); FL = FastLam(ctx)
Sr, meta = reflection_fixed_syndromes(ctx)
print("reflection-fixed projective classes:", len(Sr), "(a,c) =", meta, flush=True)
Fr = ctx.canon(words_from_syndrome(ctx, Sr))
t0 = time.time(); LAMr = FL.lam(Fr, chunk=64); print("  %.0fs" % (time.time()-t0), flush=True)
S, F, LAM, lin, prj = exact_Lambda_H(ctx, FL)
out = {}
for d in range(4, 9):
    tor = int(LAM[prj > 1, d].max())
    ref = int(LAMr[:, d].max()) if len(LAMr) else 0
    i = int(np.argmax(LAMr[:, d]))
    out[d] = dict(torus=tor, reflection=ref, dihedral=max(tor, ref),
                  refl_argmax_synd=[int(x) for x in Sr[i]])
    print(f"  d={d}: Lambda_torus={tor}  Lambda_reflection={ref}  "
          f"Lambda_DIHEDRAL={max(tor,ref)}  (refl argmax synd={[int(x) for x in Sr[i]]})",
          flush=True)
json.dump(out, open("/home/user/proxigap/experiments/lp_data/task1_n16_dihedral.json", "w"), indent=1)
