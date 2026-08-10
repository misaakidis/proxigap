#!/usr/bin/env python3
"""Assemble the refl/rot table across n = 8, 16, 32 at fixed q.
Reads the JSON produced by task16_branches.py and task32.py.
Agent's work.  NOT vouched by the orchestrator."""
import sys, json, glob, os
from math import comb
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
D = "/home/user/proxigap/experiments/lp_data"


def annealed(n, k, q, d):
    return sum(comb(n, i) * (q - 1) ** i for i in range(d + 1)) / q ** (n - k)


def load16(n, q):
    p = f"{D}/task16_branches_{q}.json" if n == 16 else None
    return json.load(open(p)) if p and os.path.exists(p) else None


def load32(fam, q):
    recs, exact = [], None
    for p in sorted(glob.glob(f"{D}/task32_{fam}_{q}_*.json")):
        j = json.load(open(p))
        recs += j["records"]
        exact = j["exact"] if exact is None else (exact and j["exact"])
    return recs, exact


def best32(recs, d):
    if not recs:
        return None, None
    vals = [(r["Lambda"][d], r) for r in recs if len(r["Lambda"]) > d]
    if not vals:
        return None, None
    v, r = max(vals, key=lambda t: t[0])
    return v, r


if __name__ == "__main__":
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 97
    print(f"### refl/rot at q = {q}.  rung u -> radius d = n/2 - n/u\n")
    rows = []
    # n = 8 and n = 16 from the exhaustive branch runs
    for n in (8, 16):
        k = n // 2
        p = f"{D}/task16_branches_{q}.json" if n == 16 else f"{D}/task8_branches_{q}.json"
        if not os.path.exists(p):
            print(f"  (n={n}, q={q}: no data)")
            continue
        j = json.load(open(p))
        for u in (4, 8, 16, 32):
            d = k - n // u if n % u == 0 else None
            if d is None or d < 0 or d > k:
                continue
            ro = j["rot"]["best"][str(d)]["Lambda"]
            re = j["refl"]["best"][str(d)]["Lambda"]
            rows.append((n, u, d, ro, re, re / max(ro, 1), annealed(n, k, q, d),
                         "exact", "exact"))
    # n = 32 from the MITM runs
    n, k = 32, 16
    rot_recs, rot_ex = [], True
    for fam in ("rot8", "rot4", "rot2"):
        r, e = load32(fam, q)
        rot_recs += r
        if r:
            rot_ex = rot_ex and e
    ref_recs, ref_ex = [], True
    for fam in ("pair1", "refl"):
        r, e = load32(fam, q)
        ref_recs += r
        if r:
            ref_ex = ref_ex and e
    rnd_recs, _ = load32("random", q)
    for u in (4, 8, 16):
        d = k - n // u
        ro, _ = best32(rot_recs, d)
        re, _ = best32(ref_recs, d)
        if ro is None or re is None:
            continue
        rows.append((n, u, d, ro, re, re / max(ro, 1), annealed(n, k, q, d),
                     "exact" if rot_ex else "LOWER BD", "exact" if ref_ex else "LOWER BD"))
    print(f"{'n':>4} {'u':>4} {'d':>4} {'rot':>12} {'refl':>12} {'refl/rot':>9} "
          f"{'annealed':>12}  status(rot/refl)")
    for r in rows:
        print(f"{r[0]:>4} {r[1]:>4} {r[2]:>4} {r[3]:>12} {r[4]:>12} {r[5]:>9.4f} "
              f"{r[6]:>12.4g}  {r[7]}/{r[8]}")
    if rnd_recs:
        print("\n### question (i): random control at n=32")
        for d in (8, 12, 14):
            rv, _ = best32(rnd_recs, d)
            ro, _ = best32(rot_recs, d)
            re, _ = best32(ref_recs, d)
            if rv is None:
                continue
            sym = max(x for x in (ro, re) if x is not None)
            print(f"  d={d}: random({len(rnd_recs)} cosets) = {rv}   "
                  f"max symmetric = {sym}   symmetry {'WINS' if sym >= rv else 'LOSES'} "
                  f"(ratio {sym/max(rv,1):.4f})")
