#!/usr/bin/env python3
"""
TASK 3: the realised power saving in the window.

    theta_j(f) := log|S_j(f)| / log(A_j^perp)      for each window shell j (k < j <= n-d)

S_j is carried EXACTLY as an integer vector over Z[zeta_p] (see task2_window.py); only the
final |.| is evaluated numerically, at 60 decimal digits with mpmath.  A_j^perp is the exact
MDS dual weight distribution.

Also verifies the window identity at the same time (Task 2), so both tasks share one run.

Agent's work.  NOT vouched by the orchestrator.
"""
import sys, json, argparse
from math import comb
import numpy as np
import mpmath as mp

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, mds_dual_A, annealed_ball
from syndrome_tools import syndrome_matrix, synd, stab_from_syndrome
from task2_window import dual_shell, Sj_from, check

mp.mp.dps = 60


def absval(v, p):
    z = mp.e ** (2j * mp.pi / p)
    s = mp.mpc(0)
    for a in range(p):
        if v[a]:
            s += int(v[a]) * z ** a
    return abs(s)


def profile(ctx, f, d, cache):
    n, k, q, p = ctx.n, ctx.k, ctx.q, ctx.p
    rows = []
    for j in range(k + 1, n - d + 1):
        Sj = cache[j]
        A = mds_dual_A(n, k, q, j)
        m = absval(Sj, p)
        th = float(mp.log(m) / mp.log(A)) if m > 0 else None
        rows.append(dict(j=j, absS=float(m), A_perp=A,
                         log2_absS=float(mp.log(m, 2)) if m > 0 else None,
                         log2_A=float(mp.log(A, 2)), theta=th,
                         sqrtA=float(mp.sqrt(A)), ratio_to_sqrt=float(m / mp.sqrt(A))))
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", type=str, default="8,4,9")
    ap.add_argument("--ds", type=str, default="")
    ap.add_argument("--fs", type=str, default="")       # ';'-separated comma word lists
    ap.add_argument("--labels", type=str, default="")
    ap.add_argument("--nrand", type=int, default=3)
    ap.add_argument("--out", type=str, default="")
    a = ap.parse_args()
    n, k, q = [int(x) for x in a.cell.split(",")]
    ctx = Ctx(n, k, q)
    W = syndrome_matrix(ctx)
    ds = [int(x) for x in a.ds.split(",")] if a.ds else list(range(n - k + 1))
    words, labels = [], []
    if a.fs:
        words += [[int(t) for t in w.split(",")] for w in a.fs.split(";")]
        labels += (a.labels.split(",") if a.labels else
                   [f"given{i}" for i in range(len(words))])
    rng = np.random.default_rng(11)
    for i in range(a.nrand):
        words.append([0] * k + [int(x) for x in rng.integers(0, q, size=n - k)])
        labels.append(f"random{i}")
    out = []
    for f, lab in zip(words, labels):
        Sf = synd(ctx, np.array([f], dtype=np.int64), W)
        l, pr = stab_from_syndrome(Sf, n, k)
        print(f"# {lab}: f={f} synd={[int(x) for x in Sf[0]]} lin={int(l[0])} prj={int(pr[0])}",
              flush=True)
        cache = {}
        recs = []
        for d in ds:
            for j in range(k + 1, n - d + 1):
                if j not in cache:
                    cache[j] = Sj_from(ctx, dual_shell(ctx, j), f)
            ck = check(ctx, f, d, shells_cache=cache)
            pf = profile(ctx, f, d, cache)
            thetas = [r["theta"] for r in pf if r["theta"] is not None]
            recs.append(dict(check=ck, profile=pf,
                             theta_max=max(thetas) if thetas else None))
            print(f"   d={d}: identity={ck['ok']}  N_d={ck['N_d']}  " +
                  "  ".join(f"j={r['j']}: |S|=2^{r['log2_absS']:.3f} A=2^{r['log2_A']:.3f} "
                            f"theta={r['theta']:.5f}" if r["theta"] is not None else
                            f"j={r['j']}: S=0" for r in pf), flush=True)
        out.append(dict(label=lab, f=f, synd=[int(x) for x in Sf[0]],
                        lin=int(l[0]), prj=int(pr[0]), recs=recs))
    if a.out:
        json.dump(out, open(a.out, "w"), indent=1)
        print("wrote", a.out)
