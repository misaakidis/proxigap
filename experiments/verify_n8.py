#!/usr/bin/env python3
"""Independent cross-check of the n=8 finding: enumerate ALL q^k codewords of C=RS[mu_8,4]
and count coset members of weight <= d directly (no H[e]/C(n-e,k) identity), and re-derive
the stabiliser order from scratch by explicit polynomial reduction.
Agent's work.  NOT vouched by the orchestrator."""
import sys, itertools
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx


def direct_lambda(ctx, f, dmax):
    n, k, q = ctx.n, ctx.k, ctx.q
    ADD, MUL = ctx.ADD, ctx.MUL
    V = np.zeros((n, k), dtype=np.int64)
    for i, x in enumerate(ctx.pts):
        v = 1
        for j in range(k):
            V[i, j] = v
            v = MUL[v, x]
    msgs = np.array(list(itertools.product(range(q), repeat=k)), dtype=np.int64)
    Cw = np.zeros((len(msgs), n), dtype=np.int64)
    for j in range(k):
        Cw = ADD[Cw, MUL[msgs[:, j][:, None], V[None, :, j]]]
    E = ADD[Cw, np.asarray(f, dtype=np.int64)[None, :]]   # f + C  (char != 2 sign irrelevant)
    wt = (E != 0).sum(axis=1)
    B = np.bincount(wt, minlength=n + 1)
    return np.cumsum(B), B


def stab_direct(ctx, f):
    """roll(f,m) - c*f in C ?  membership tested by interpolating on positions 0..k-1."""
    n = ctx.n
    res_lin, res_prj = 1, 1
    for m in range(1, n):
        if n % m:
            continue
        g = np.roll(np.asarray(f, dtype=np.int64), m)
        if ctx.in_code(ctx.ADD[g, ctx.NEG[np.asarray(f)]]):
            res_lin = max(res_lin, n // m)
        for c in range(1, ctx.q):
            if ctx.in_code(ctx.ADD[g, ctx.NEG[ctx.MUL[c, np.asarray(f)]]]):
                res_prj = max(res_prj, n // m)
                break
    return res_lin, res_prj


if __name__ == "__main__":
    for q in [9, 17, 41]:
        ctx = Ctx(8, 4, q)
        import json
        sys.path.insert(0, "/home/user/proxigap/experiments")
        from task1_n8 import proj_tails
        tails = proj_tails(q, 4)
        F = np.concatenate([np.zeros((len(tails), 4), dtype=np.int64), tails], axis=1)
        LAM = ctx.lam(F, chunk=300)
        PST = ctx.pstab_order_batch(F)
        LST = ctx.stab_order_batch(F)
        for d in [3, 4]:
            col = LAM[:, d]
            mx = int(col.max())
            idx = np.flatnonzero(col == mx)
            i = int(idx[0])
            f = F[i]
            cum, B = direct_lambda(ctx, f, d)
            sl, sp = stab_direct(ctx, f)
            print(f"q={q} d={d}: f={list(map(int,f))}  H-identity Lambda={mx}  "
                  f"direct-enum Lambda={int(cum[d])}  MATCH={int(cum[d])==mx}  "
                  f"B(all w)={list(map(int,B))}  "
                  f"stab lin {int(LST[i])}/{sl} prj {int(PST[i])}/{sp} "
                  f"MATCH={int(LST[i])==sl and int(PST[i])==sp}", flush=True)
            # max over ALL cosets with nontrivial projective stabiliser, cross-checked directly
            sel = PST > 1
            j = int(np.flatnonzero(sel)[np.argmax(col[sel])])
            cum2, _ = direct_lambda(ctx, F[j], d)
            print(f"        best nontrivial-prjstab coset: f={list(map(int,F[j]))} "
                  f"stab={int(PST[j])} Lambda={int(col[j])} direct={int(cum2[d])}", flush=True)
