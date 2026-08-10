#!/usr/bin/env python3
"""
THE DEBYE-WALLER / RIGIDITY MEASUREMENT (ORCH_what_crystals_give_us.md sec 5).

Is the Lambda-maximiser an isolated peak or the centre of a broad cloud?

Perturbations are applied in SYNDROME space (the coset space), s -> s + delta*e_j:
  (a) all single-coordinate perturbations, exhaustively: (n-k)*(q-1) of them;
  (b) Hamming distance 2 and 3 in syndrome space, exhaustive if small else sampled;
  (c) the median-Lambda decay profile vs the number of perturbed coordinates;
  (d) the same from a RANDOM control word of comparable Lambda;
  (e) the size of the maximiser set and its number of D_n-orbits.

Every Lambda is exact (fast_lam, validated against brute_lambda).
Agent's work.  NOT vouched by the orchestrator.
"""
import sys, json, argparse, itertools
from math import comb
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, annealed_ball
from syndrome_tools import syndrome_matrix, synd, words_from_syndrome, stab_from_syndrome
from dihedral_stab import dihedral_pstab
from fast_lam import FastLam
from branches import hpow


def dn_orbit_keys(ctx, S):
    """canonical key of each syndrome under the full monomial group D_n x scalars."""
    n, k, q = ctx.n, ctx.k, ctx.q
    r = n - k
    use_int = q ** r < 2 ** 62
    best = None
    for a in range(n):
        diag = np.array([hpow(ctx, a * (k + t)) for t in range(r)], dtype=np.int64)
        for rev in (False, True):
            base = S[:, ::-1] if rev else S
            G = ctx.MUL[base, diag[None, :]]
            nz = G != 0
            anynz = nz.any(axis=1)
            lead = np.argmax(nz, axis=1)
            lv = G[np.arange(len(G)), lead]
            sc = np.where(anynz, ctx.INV[np.maximum(lv, 1)], 1)
            G = ctx.MUL[sc[:, None], G]
            key = np.zeros(len(G), dtype=np.int64 if use_int else object)
            for t in range(r):
                key = key * q + G[:, t]
            best = key if best is None else np.minimum(best, key)
    return best


def perturb(ctx, FL, s0, d, nmax=4, nsample=4000, rng=None):
    """profile of Lambda_d over syndrome-space neighbours of s0."""
    n, k, q = ctx.n, ctx.k, ctx.q
    r = n - k
    base = int(FL.lam(ctx.canon(words_from_syndrome(ctx, np.array([s0])))
                      )[0, d])
    prof = {}
    for h in range(1, nmax + 1):
        combos = list(itertools.combinations(range(r), h))
        tot = len(combos) * (q - 1) ** h
        S = []
        if tot <= nsample:
            for C in combos:
                for deltas in itertools.product(range(1, q), repeat=h):
                    v = s0.copy()
                    for c, dl in zip(C, deltas):
                        v[c] = ctx.ADD[v[c], dl]
                    S.append(v)
            exact = True
        else:
            for _ in range(nsample):
                C = combos[rng.integers(0, len(combos))]
                v = s0.copy()
                for c in C:
                    v[c] = ctx.ADD[v[c], int(rng.integers(1, q))]
                S.append(v)
            exact = False
        S = np.array(S, dtype=np.int64)
        L = FL.lam(ctx.canon(words_from_syndrome(ctx, S)), chunk=64)[:, d]
        prof[h] = dict(n=int(len(S)), exhaustive=bool(exact), base=base,
                       max=int(L.max()), median=float(np.median(L)),
                       mean=float(L.mean()),
                       frac_ge_half=float((L >= base / 2).mean()),
                       frac_ge_base=float((L >= base).mean()),
                       frac_zero=float((L == 0).mean()))
    return base, prof


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", type=str, default="8,4,97")
    ap.add_argument("--ds", type=str, default="")
    ap.add_argument("--nmax", type=int, default=4)
    ap.add_argument("--nsample", type=int, default=4000)
    ap.add_argument("--out", type=str, default="")
    ap.add_argument("--s0", type=str, default="")
    a = ap.parse_args()
    n, k, q = [int(x) for x in a.cell.split(",")]
    ctx = Ctx(n, k, q)
    FL = FastLam(ctx)
    W = syndrome_matrix(ctx)
    rng = np.random.default_rng(5)
    ds = [int(x) for x in a.ds.split(",")] if a.ds else list(range(n - k + 1))
    res = dict(n=n, k=k, q=q, cells=[])

    # ---- (e) maximiser set: exhaustive at n=8, best-known families otherwise
    from branches import proj_reps_on
    if (q ** (n - k) - 1) // (q - 1) <= 3 * 10 ** 6:
        S = proj_reps_on(q, list(range(n - k)), n - k)
        S = np.concatenate([np.zeros((1, n - k), dtype=np.int64), S], axis=0)
        F = ctx.canon(words_from_syndrome(ctx, S))
        LAM = FL.lam(F, chunk=64)
        keys = dn_orbit_keys(ctx, S)
        lin, prj = stab_from_syndrome(S, n, k)
        dor, dre = dihedral_pstab(ctx, S)
        exhaustive = True
    else:
        exhaustive = False

    for d in ds:
        an, ad = annealed_ball(n, k, q, d)
        entry = dict(d=d, annealed=an / ad)
        if exhaustive:
            col = LAM[:, d]
            mx = int(col.max())
            idx = np.flatnonzero(col == mx)
            orb = sorted(set(int(x) if keys.dtype != object else str(keys[i])
                             for i, x in zip(idx, keys[idx])))
            entry.update(Lambda=mx, n_maximiser_classes=int(len(idx)),
                         n_maximiser_cosets=int(len(idx)) * (q - 1),
                         n_Dn_orbits=len(orb),
                         maximiser_prj=sorted(set(int(prj[i]) for i in idx)),
                         maximiser_dih=sorted(set(int(dor[i]) for i in idx)))
            # runner-up gap
            uniq = np.unique(col)[::-1]
            entry["second_Lambda"] = int(uniq[1]) if len(uniq) > 1 else None
            s0 = S[idx[0]].copy()
        else:
            s0 = None
        if a.s0:
            s0 = np.array([int(x) for x in a.s0.split(",")], dtype=np.int64)
            entry["Lambda"] = int(FL.lam(ctx.canon(words_from_syndrome(
                ctx, s0[None, :])))[0, d])
        if s0 is not None and entry.get("Lambda", 0) > 0:
            base, prof = perturb(ctx, FL, s0, d, nmax=min(a.nmax, n - k),
                                 nsample=a.nsample, rng=rng)
            entry["maximiser_profile"] = prof
            # control: a random syndrome with the largest Lambda among a sample
            R = rng.integers(0, q, size=(3000, n - k))
            LR = FL.lam(ctx.canon(words_from_syndrome(ctx, R)), chunk=64)[:, d]
            j = int(np.argmax(LR))
            entry["control_base"] = int(LR[j])
            _, cprof = perturb(ctx, FL, R[j].copy(), d, nmax=min(a.nmax, n - k),
                               nsample=a.nsample, rng=rng)
            entry["control_profile"] = cprof
        res["cells"].append(entry)
        print(f"  d={d} ann={an/ad:.4g} L={entry.get('Lambda')} "
              f"#max_cls={entry.get('n_maximiser_classes')} "
              f"#D_n orbits={entry.get('n_Dn_orbits')} 2nd={entry.get('second_Lambda')}",
              flush=True)
        if "maximiser_profile" in entry:
            for h, v in entry["maximiser_profile"].items():
                c = entry["control_profile"][h]
                print(f"     h={h}: max*={v['max']:<8} med*={v['median']:<9.1f} "
                      f"f>=L/2={v['frac_ge_half']:.4f} f=0={v['frac_zero']:.4f}  ||  "
                      f"ctrl(base {entry['control_base']}) max={c['max']:<7} "
                      f"med={c['median']:<8.1f} f>=L/2={c['frac_ge_half']:.4f}", flush=True)
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1)
