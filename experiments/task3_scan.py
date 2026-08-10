#!/usr/bin/env python3
"""
TASK 3, exhaustive control at n=8: the JOINT distribution of (Lambda_d, theta_j) over ALL
cosets (projective classes), for the single window shell j when g = n-k-d = 1.

theta_j(f) = log|S_j(f)| / log(A_j^perp).  S_j computed exactly as an integer vector over
Z[zeta_p]; only |.| is numeric (mpmath, 60 dps).

Agent's work.  NOT vouched by the orchestrator.
"""
import sys, json, argparse
from math import comb
import numpy as np
import mpmath as mp

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, mds_dual_A, annealed_ball
from syndrome_tools import syndrome_matrix, synd, stab_from_syndrome
from task2_window import dual_shell
from task1_n8 import proj_tails

mp.mp.dps = 60


def shell_words(ctx, j):
    return np.concatenate([Y for Y in dual_shell(ctx, j)], axis=0)


def Sj_batch(ctx, Y, Fb, chunk=200):
    """|S_j(f)| for every f in Fb, exact count vectors -> abs value."""
    p = ctx.p
    z = mp.e ** (2j * mp.pi / p)
    zp = [z ** a for a in range(p)]
    out = np.zeros(len(Fb))
    for i0 in range(0, len(Fb), chunk):
        F = Fb[i0:i0 + chunk]
        acc = np.zeros((len(Y), len(F)), dtype=np.int64)
        for i in range(ctx.n):
            acc = ctx.ADD[acc, ctx.MUL[Y[:, i][:, None], F[None, :, i]]]
        tr = ctx.tr[acc]                                  # (|Y|, b)
        for b in range(len(F)):
            bc = np.bincount(tr[:, b], minlength=p)
            s = sum(int(bc[a]) * zp[a] for a in range(p))
            out[i0 + b] = float(abs(s))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", type=str, default="8,4,17")
    ap.add_argument("--d", type=int, default=3)
    ap.add_argument("--out", type=str, default="")
    a = ap.parse_args()
    n, k, q = [int(x) for x in a.cell.split(",")]
    d = a.d
    g = n - k - d
    assert g == 1, "single-shell window only"
    j = k + 1
    ctx = Ctx(n, k, q)
    W = syndrome_matrix(ctx)
    tails = proj_tails(q, n - k)
    F = np.concatenate([np.zeros((len(tails), k), dtype=np.int64), tails], axis=1)
    LAM = ctx.lam(F, chunk=300)[:, d]
    S = synd(ctx, F, W)
    lin, prj = stab_from_syndrome(S, n, k)
    Y = shell_words(ctx, j)
    A = mds_dual_A(n, k, q, j)
    assert len(Y) == A
    absS = Sj_batch(ctx, Y, F)
    theta = np.where(absS > 0, np.log(np.maximum(absS, 1e-300)) / np.log(A), -np.inf)
    # identity check, vectorised:  q^1 * N_d = C(n,d) + C(n-j,d)*S_j  -> S_j must be REAL here
    order = np.argsort(-LAM)
    print(f"# n={n} k={k} q={q} d={d} shell j={j} A_j^perp={A}  classes={len(F)}")
    print(f"# annealed(ball) = {annealed_ball(n,k,q,d)[0]/annealed_ball(n,k,q,d)[1]:.6g}")
    qs = [0, 25, 50, 75, 90, 99, 100]
    print("# theta percentiles over ALL cosets: " +
          "  ".join(f"p{t}={np.percentile(theta[np.isfinite(theta)], t):.5f}" for t in qs))
    print(f"# max theta over all cosets = {theta.max():.5f} at Lambda={int(LAM[np.argmax(theta)])}")
    print(f"# Lambda_max = {int(LAM.max())}; theta at Lambda-maximisers = "
          f"{sorted(set(round(float(x),5) for x in theta[LAM==LAM.max()]))}")
    print("# top 12 by Lambda:  Lambda  theta  prjstab  supp(s)")
    for i in order[:12]:
        supp = tuple(k + t for t in range(n - k) if S[i, t] != 0)
        print(f"    {int(LAM[i]):5d}  {theta[i]:.5f}  prj={int(prj[i])}  supp={supp}")
    print("# top 12 by theta:  Lambda  theta  prjstab  supp(s)")
    for i in np.argsort(-theta)[:12]:
        supp = tuple(k + t for t in range(n - k) if S[i, t] != 0)
        print(f"    {int(LAM[i]):5d}  {theta[i]:.5f}  prj={int(prj[i])}  supp={supp}")
    # correlation
    fin = np.isfinite(theta)
    print(f"# Pearson corr(Lambda, theta) over all cosets = "
          f"{np.corrcoef(LAM[fin], theta[fin])[0,1]:.4f}")
    print(f"# fraction of cosets with theta > 1/2: "
          f"{float((theta[fin] > 0.5).mean()):.4f}")
    if a.out:
        json.dump(dict(n=n, k=k, q=q, d=d, j=j, A=A,
                       Lambda=[int(x) for x in LAM], theta=[float(x) for x in theta],
                       prj=[int(x) for x in prj]), open(a.out, "w"))
