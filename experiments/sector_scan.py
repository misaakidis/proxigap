#!/usr/bin/env python3
"""
TASK 2: the SATURATION DEFICIT at rho != 1/2.

For each fold rung u | n (fibre h = n/u), the mu_h-invariant syndrome sector is
{ s : supp(s) inside one residue class mod h }, of dimension (n-k)/h = (1-rho)u.
The coset construction extracts C(u/2-1, rho*u/2) from it (char 0), or the F_q staircase count.

MEASURED: max over the sector of Lambda_d at the rung radius d = n-k-h, exhaustively where the
sector is small enough, sampled otherwise (flagged).  Reported against the construction count and
against annealed.  Agent's work.  NOT vouched by the orchestrator.
"""
import sys, json, time, argparse
from math import comb
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, annealed_ball
from syndrome_tools import words_from_syndrome, stab_from_syndrome
from branches import rotation_family, dedupe
from fast_lam import FastLam
from brute_lambda import staircase_count, run_structured

ap = argparse.ArgumentParser()
ap.add_argument("--cell", type=str, required=True)          # n,k,q
ap.add_argument("--us", type=str, default="")
ap.add_argument("--maxexact", type=int, default=400000)
ap.add_argument("--nsample", type=int, default=60000)
ap.add_argument("--out", type=str, default="")
a = ap.parse_args()
n, k, q = [int(x) for x in a.cell.split(",")]
rho = k / n
ctx = Ctx(n, k, q)
FL = FastLam(ctx)
rng = np.random.default_rng(2)
us = [int(x) for x in a.us.split(",")] if a.us else [u for u in (2, 4, 8, 16, 32) if n % u == 0]
res = dict(n=n, k=k, q=q, rho=rho, rows=[])
print(f"# n={n} k={k} q={q} rho={rho}", flush=True)
struct = {s["u"]: s for s in run_structured(n, k, q, verbose=False)}
for u in us:
    h = n // u
    d = n - k - h
    if d < 0 or d > n - k or h < 1:
        continue
    dim = sum(1 for j in range(k, n) if j % h == k % h) if h > 1 else n - k
    nclass = sum(1 for r in range(h) if any(j % h == r for j in range(k, n))) if h > 1 else 1
    dims = [sum(1 for j in range(k, n) if j % h == r) for r in range(h)] if h > 1 else [n - k]
    raw = sum((q ** dd - 1) // (q - 1) for dd in dims if dd)
    if h <= 1:
        S = rng.integers(0, q, size=(a.nsample, n - k)); exact = False
    elif raw <= a.maxexact:
        S = dedupe(ctx, rotation_family(ctx, h)); exact = True
    else:
        S = rotation_family(ctx, h, rng=rng, nsample=a.nsample); exact = False
    F = ctx.canon(words_from_syndrome(ctx, S))
    t0 = time.time()
    LAM = FL.lam(F, chunk=64)[:, d]
    i = int(np.argmax(LAM))
    mx = int(LAM[i])
    char0 = comb(u // 2 - 1, int(rho * u / 2)) if u >= 2 and rho * u / 2 == int(rho * u / 2) else None
    fq = None
    if (q - 1) % u == 0 and (k * u) % n == 0 and (k * u // n + 1) <= u:
        fq = staircase_count(q, u, k, n, ctx.MUL, ctx.prim, ctx.ADD)[0]
    an, ad = annealed_ball(n, k, q, d)
    st = struct.get(u, {})
    row = dict(u=u, h=h, d=d, sector_dim=dim, sector_dim_over_u=dim / u,
               nclasses=int(len(S)), exact=bool(exact), sector_max=mx,
               argmax_synd=[int(x) for x in S[i]],
               char0=char0, Fq_staircase=fq,
               staircase_word_Lambda=st.get("Lambda_at_d"),
               annealed=an / ad,
               excess_over_char0=(mx / char0 if char0 else None),
               excess_over_Fq=(mx / fq if fq else None),
               excess_over_annealed=(mx / (an / ad) if an else None))
    res["rows"].append(row)
    print(f"  u={u:<3} h={h:<3} d={d:<3} sectordim={dim} (={dim/u:.3f}u) "
          f"{'EXACT' if exact else 'SAMPLED'} {len(S)} classes ({time.time()-t0:.0f}s): "
          f"sector_max={mx}  char0 C({u//2-1},{int(rho*u/2) if char0 is not None else '-'})={char0} "
          f"Fq_stair={fq}  stair_word_L={st.get('Lambda_at_d')}  annealed={an/ad:.4g}  "
          f"|| excess/char0={row['excess_over_char0']}  excess/Fq={row['excess_over_Fq']}  "
          f"excess/annealed={row['excess_over_annealed']}", flush=True)
if a.out:
    json.dump(res, open(a.out, "w"), indent=1)
