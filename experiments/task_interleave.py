#!/usr/bin/env python3
"""Lambda(C^{=m}, d) exhaustively at n=8,k=4 (all subspaces of F_q^{n-k} of dim <= m),
and by seeded search at n=16,k=8.  Agent's work.  NOT vouched by the orchestrator."""
import sys, json, time, argparse, itertools
from math import comb
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, annealed_ball
from interleave import Interleave, subspaces
from nw_mitm import syndrome_pow
from syndrome_tools import words_from_syndrome, stab_from_syndrome
from dihedral_stab import dihedral_pstab


def all_subspaces(ctx, dim):
    """all dim-dimensional subspaces of F_q^r in RREF, over the FIELD F_q."""
    q, r = ctx.q, ctx.n - ctx.k
    out = []
    for piv in itertools.combinations(range(r), dim):
        free = [(i, c) for i in range(dim) for c in range(r)
                if c > piv[i] and c not in piv]
        for vals in itertools.product(range(q), repeat=len(free)):
            B = np.zeros((dim, r), dtype=np.int64)
            for i in range(dim):
                B[i, piv[i]] = 1
            for (i, c), v in zip(free, vals):
                B[i, c] = v
            out.append(B)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", type=str, default="8,4,9")
    ap.add_argument("--mmax", type=int, default=4)
    ap.add_argument("--out", type=str, default="")
    a = ap.parse_args()
    n, k, q = [int(x) for x in a.cell.split(",")]
    ctx = Ctx(n, k, q)
    IL = Interleave(ctx, n - k)
    res = dict(n=n, k=k, q=q, dmax=n - k,
               annealed={str(d): annealed_ball(n, k, q, d)[0] / annealed_ball(n, k, q, d)[1]
                         for d in range(n - k + 1)})
    bydim = {}
    for dim in range(1, min(a.mmax, n - k) + 1):
        t0 = time.time()
        SS = all_subspaces(ctx, dim)
        best = np.zeros(n - k + 1, dtype=np.int64)
        arg = [None] * (n - k + 1)
        for B in SS:
            L = IL.lam_V(B)
            for d in range(n - k + 1):
                if L[d] > best[d]:
                    best[d] = L[d]
                    arg[d] = B.tolist()
        bydim[dim] = dict(nsubspaces=len(SS), best=[int(x) for x in best], argmax=arg)
        print(f"  dim V = {dim} ({len(SS)} subspaces, {time.time()-t0:.0f}s): "
              f"max Lambda_d = {list(best)}", flush=True)
    res["by_dim"] = bydim
    # Lambda(C^{=m}) = max over dim <= m
    lam = {}
    for m in range(1, min(a.mmax, n - k) + 1):
        lam[m] = [int(max(bydim[t]["best"][d] for t in range(1, m + 1)))
                  for d in range(n - k + 1)]
        print(f"  Lambda(C^(={m}), d) = {lam[m]}", flush=True)
    res["Lambda_interleaved"] = lam
    print("  RATIO Lambda(C^(=m))/Lambda(C):",
          {m: [round(lam[m][d] / lam[1][d], 4) if lam[1][d] else None
               for d in range(n - k + 1)] for m in lam})
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1)
