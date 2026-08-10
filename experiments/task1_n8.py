#!/usr/bin/env python3
"""
TASK 1(a),(b): exhaustive symmetry test at n=8, k=4 over several q = 1 mod 8.

Cosets of C = RS[mu_8,4] are in bijection with reps f = (0,0,0,0,f4,f5,f6,f7).
Lambda is invariant under f -> c*f (c in F_q^*), so we enumerate PROJECTIVE classes
(tail with leading nonzero entry = 1) plus the zero coset:  1 + (q^4-1)/(q-1) classes.
Each nonzero class represents exactly q-1 cosets with identical Lambda and identical
stabiliser order.  For q=9 we ALSO run the full 6561-coset enumeration as a cross-check.

Exact integer arithmetic throughout.  Agent's work.  NOT vouched by the orchestrator.
"""
import sys, json, time, argparse
from math import comb
from fractions import Fraction
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, annealed_ball, annealed_subset
from brute_lambda import staircase_count


def _digits(m, q, r):
    """m: (b,) ints -> (b,r) base-q digits, most significant first."""
    out = np.empty((len(m), r), dtype=np.int64)
    x = m.copy()
    for j in range(r - 1, -1, -1):
        out[:, j] = x % q
        x //= q
    return out


def proj_tails(q, r):
    """all vectors in F_q^r whose first nonzero coordinate is 1, plus the zero vector."""
    blocks = [np.zeros((1, r), dtype=np.int64)]
    for lead in range(r):
        t = r - lead - 1
        b = _digits(np.arange(q ** t, dtype=np.int64), q, t) if t else \
            np.zeros((1, 0), dtype=np.int64)
        blk = np.concatenate([np.zeros((len(b), lead), dtype=np.int64),
                              np.ones((len(b), 1), dtype=np.int64), b], axis=1)
        blocks.append(blk)
    return np.concatenate(blocks, axis=0)


def all_tails(q, r):
    return _digits(np.arange(q ** r, dtype=np.int64), q, r)


def run(n, k, q, full=False, out=None):
    t0 = time.time()
    ctx = Ctx(n, k, q)
    r = n - k
    tails = all_tails(q, r) if full else proj_tails(q, r)
    F = np.concatenate([np.zeros((len(tails), k), dtype=np.int64), tails], axis=1)
    print(f"# n={n} k={k} q={q}  classes={len(F)}  ({'FULL' if full else 'projective'})",
          flush=True)

    LAM = ctx.lam(F, chunk=300)                 # (b, n-k+1) cumulative Lambda_d
    STAB = ctx.stab_order_batch(F)              # F already canonical (first k coords 0)
    PSTAB = ctx.pstab_order_batch(F)
    print(f"  eval done in {time.time()-t0:.1f}s", flush=True)

    mult = 1 if full else (q - 1)               # cosets per nonzero class
    weights = np.where(np.all(F == 0, axis=1), 1, mult)

    res = {"n": n, "k": k, "q": q, "full": full, "n_classes": int(len(F))}
    per_d = []
    for d in range(r + 1):
        col = LAM[:, d]
        mx = int(col.max())
        idx = np.flatnonzero(col == mx)

        def dists(S):
            dcls, dcos = {}, {}
            for i in idx:
                s = int(S[i])
                dcls[s] = dcls.get(s, 0) + 1
                dcos[s] = dcos.get(s, 0) + int(weights[i])
            nonmax = np.ones(len(F), dtype=bool); nonmax[idx] = False
            ctl = {int(s): int(weights[S == s].sum()) for s in np.unique(S)}
            ctl_nm = {int(s): int(weights[nonmax & (S == s)].sum())
                      for s in np.unique(S[nonmax])}
            byh = {int(h): int(col[S == h].max()) for h in np.unique(S)}
            # Lambda_H for H nontrivial = max over cosets with stab order divisible by |H|
            lamH = {}
            for h in sorted(set(int(x) for x in np.unique(S))):
                if h == 1:
                    continue
                sel = (S % h == 0)
                lamH[h] = int(col[sel].max()) if sel.any() else None
            return dcls, dcos, ctl, ctl_nm, byh, lamH

        dist_cls, dist_cos, ctl, ctl_nm, by_stab, lamH = dists(STAB)
        pdist_cls, pdist_cos, pctl, pctl_nm, pby_stab, plamH = dists(PSTAB)
        an, ad = annealed_ball(n, k, q, d)
        sn, sd = annealed_subset(n, k, q, d)
        # staircase (F_q) count at the rung whose radius is d:  d = n-k-n/u  =>  u = n/(n-k-d)
        stair = None
        g = n - k - d
        if g > 0 and n % g == 0:
            u = n // g
            if (q - 1) % u == 0 and (k * u) % n == 0 and (k * u // n + 1) <= u:
                stair = staircase_count(q, u, k, n, ctx.MUL, ctx.prim, ctx.ADD)[0]
        anb = Fraction(an, ad)
        verdict_lin = max([anb] + [Fraction(v) for v in lamH.values() if v is not None])
        verdict_prj = max([anb] + [Fraction(v) for v in plamH.values() if v is not None])
        per_d.append(dict(
            d=d, Lambda=mx, n_maximising_classes=int(len(idx)),
            n_maximising_cosets=int(weights[idx].sum()),
            lin_stab_dist_classes=dist_cls, lin_stab_dist_cosets=dist_cos,
            lin_stab_all_cosets=ctl, lin_stab_nonmax_cosets=ctl_nm,
            lin_best_by_stab_order=by_stab, lin_Lambda_H=lamH,
            prj_stab_dist_classes=pdist_cls, prj_stab_dist_cosets=pdist_cos,
            prj_stab_all_cosets=pctl, prj_stab_nonmax_cosets=pctl_nm,
            prj_best_by_stab_order=pby_stab, prj_Lambda_H=plamH,
            annealed_ball=float(anb),
            annealed_subset=float(Fraction(sn, sd)),
            conj_rhs_linear=float(verdict_lin), conj_rhs_projective=float(verdict_prj),
            conj_holds_linear=bool(verdict_lin == mx),
            conj_holds_projective=bool(verdict_prj == mx),
            staircase_u=(n // g if g > 0 and n % g == 0 else None),
            staircase_Fq_count=stair,
            example_maximisers=[[int(x) for x in F[i]] for i in idx[:6]],
        ))
        print(f"  d={d}: L={mx:<8} max'ers={len(idx)}cls/{int(weights[idx].sum())}cos  "
              f"linstab={dist_cos} prjstab={pdist_cos}  "
              f"L_H(lin)={lamH} L_H(prj)={plamH}  "
              f"ann={float(anb):.4g} stair={stair}  "
              f"CONJ lin={verdict_lin == mx} prj={verdict_prj == mx}", flush=True)
    res["per_d"] = per_d
    res["lin_stab_census_all"] = {int(s): int(weights[STAB == s].sum())
                                  for s in np.unique(STAB)}
    res["prj_stab_census_all"] = {int(s): int(weights[PSTAB == s].sum())
                                  for s in np.unique(PSTAB)}
    if out:
        json.dump(res, open(out, "w"), indent=1)
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--k", type=int, default=4)
    ap.add_argument("--qs", type=str, default="9")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--out", type=str, default="")
    a = ap.parse_args()
    allres = []
    for q in [int(x) for x in a.qs.split(",")]:
        allres.append(run(a.n, a.k, q, full=a.full))
    if a.out:
        json.dump(allres, open(a.out, "w"), indent=1)
        print("wrote", a.out)
