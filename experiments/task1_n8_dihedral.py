#!/usr/bin/env python3
"""n=8,k=4: EXHAUSTIVE dihedral version of the symmetry conjecture, every q, every d=0..4.
Agent's work.  NOT vouched by the orchestrator."""
import sys, json
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, annealed_ball
from syndrome_tools import syndrome_matrix, synd, stab_from_syndrome
from dihedral_stab import dihedral_pstab
from task1_n8 import proj_tails

out = {}
print("q     d  Lambda  Lambda_H(torus,H!=1)  Lambda_H(dihedral,H!=1)  annealed   "
      "TORUS  DIHEDRAL   dih-order of maximisers / reflection?")
for q in [9, 17, 25, 41, 49, 73, 81, 89, 97, 113]:
    ctx = Ctx(8, 4, q); W = syndrome_matrix(ctx)
    tails = proj_tails(q, 4)
    F = np.concatenate([np.zeros((len(tails), 4), dtype=np.int64), tails], axis=1)
    LAM = ctx.lam(F, chunk=400)
    S = synd(ctx, F, W); lin, prj = stab_from_syndrome(S, 8, 4)
    dor, dre = dihedral_pstab(ctx, S)
    rows = []
    for d in range(5):
        col = LAM[:, d]; mx = int(col.max()); idx = np.flatnonzero(col == mx)
        lt = int(col[prj > 1].max()); ld = int(col[dor > 1].max())
        an, ad = annealed_ball(8, 4, q, d); anv = an / ad
        tv = max(lt, anv) >= mx; dv = max(ld, anv) >= mx
        rows.append(dict(d=d, Lambda=mx, Lambda_torus=lt, Lambda_dihedral=ld,
                         annealed=anv, torus_ok=bool(tv), dihedral_ok=bool(dv),
                         maximiser_dih_orders=sorted(set(int(dor[i]) for i in idx)),
                         maximiser_has_reflection=sorted(set(bool(dre[i]) for i in idx))))
        print("%-5d %d %7d %10d %22d %11.4f   %-6s %-8s  %s / %s" % (
            q, d, mx, lt, ld, anv, tv, dv,
            sorted(set(int(dor[i]) for i in idx)),
            sorted(set(bool(dre[i]) for i in idx))), flush=True)
    out[q] = rows
json.dump(out, open("/home/user/proxigap/experiments/lp_data/task1_n8_dihedral.json", "w"),
          indent=1)
print("TORUS conjecture holds in", sum(r["torus_ok"] for v in out.values() for r in v),
      "of", sum(len(v) for v in out.values()), "(q,d) cells")
print("DIHEDRAL conjecture holds in", sum(r["dihedral_ok"] for v in out.values() for r in v),
      "of", sum(len(v) for v in out.values()), "(q,d) cells")
