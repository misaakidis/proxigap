#!/usr/bin/env python3
"""
n = 32, k = 16: the rotation branch vs the reflection branch, and the random control.
Uses nw_mitm.MITM (exact, validated against brute_lambda at n=8,16 on every run).
Sharded and checkpointed.  Agent's work.  NOT vouched by the orchestrator.
"""
import sys, json, time, argparse, os
from math import comb, gcd
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, annealed_ball
from syndrome_tools import words_from_syndrome, stab_from_syndrome
from dihedral_stab import dihedral_pstab
from nw_mitm import MITM, lambda_upto, syndrome_pow
from branches import rotation_family, reflection_family, pair_family, dedupe


def build(ctx, fam, rng, nsample):
    n, k, q = ctx.n, ctx.k, ctx.q
    if fam.startswith("rot"):
        m = int(fam[3:])
        free = (n - k) // m
        if q ** free > 20000:
            S = rotation_family(ctx, m, rng=rng, nsample=nsample)
            exact = False
        else:
            S = dedupe(ctx, rotation_family(ctx, m))
            exact = True
    elif fam.startswith("pair"):
        p = int(fam[4:])
        S = pair_family(ctx, p)
        exact = (len(S) <= 20000)
        if exact:
            S = dedupe(ctx, S)
        else:
            S = S[rng.choice(len(S), size=min(nsample, len(S)), replace=False)]
    elif fam == "refl":
        S, _ = reflection_family(ctx, rng=rng, nsample=nsample)
        exact = False
    elif fam == "random":
        S = rng.integers(0, q, size=(nsample, n - k))
        exact = False
    else:
        raise ValueError(fam)
    return S, exact


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", type=str, default="32,16,97")
    ap.add_argument("--fam", type=str, required=True)
    ap.add_argument("--dmax", type=int, default=14)
    ap.add_argument("--nsample", type=int, default=120)
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--nshard", type=int, default=1)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--out", type=str, default="")
    a = ap.parse_args()
    n, k, q = [int(x) for x in a.cell.split(",")]
    ctx = Ctx(n, k, q, build_subsets=False)
    mit = MITM(ctx)
    rng = np.random.default_rng(a.seed)
    S, exact = build(ctx, a.fam, rng, a.nsample)
    S = S[a.shard::a.nshard][a.start:]
    F = ctx.canon(words_from_syndrome(ctx, S))
    lin, prj = stab_from_syndrome(S, n, k)
    dor, dre = dihedral_pstab(ctx, S)
    SP = syndrome_pow(ctx, F)
    print(f"# n={n} k={k} q={q} fam={a.fam} exact={exact} words={len(S)} "
          f"shard {a.shard}/{a.nshard} dmax={a.dmax}", flush=True)
    out = dict(n=n, k=k, q=q, fam=a.fam, exact=bool(exact), dmax=a.dmax,
               shard=a.shard, nshard=a.nshard, records=[])
    path = a.out or f"/home/user/proxigap/experiments/lp_data/task32_{a.fam}_{q}_{a.shard}.json"
    t0 = time.time()
    best = {}
    for i in range(len(S)):
        cum, B, N = lambda_upto(mit, SP[i], a.dmax)
        rec = dict(synd=[int(x) for x in S[i]], prj=int(prj[i]), dih=int(dor[i]),
                   refl=bool(dre[i]), B=[int(x) for x in B],
                   Lambda=[int(x) for x in cum])
        out["records"].append(rec)
        for d in range(a.dmax + 1):
            if cum[d] > best.get(d, (-1,))[0]:
                best[d] = (int(cum[d]), i)
        if i % 5 == 0 or i == len(S) - 1:
            json.dump(out, open(path, "w"))
            print(f"  {i+1}/{len(S)} ({time.time()-t0:.0f}s) best="
                  f"{ {d: best[d][0] for d in sorted(best)} }", flush=True)
    out["best"] = {str(d): best[d][0] for d in sorted(best)}
    json.dump(out, open(path, "w"))
    print("BEST", a.fam, {d: best[d][0] for d in sorted(best)}, flush=True)


if __name__ == "__main__":
    main()
