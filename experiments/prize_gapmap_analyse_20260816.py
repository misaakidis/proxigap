#!/usr/bin/env python3
"""Analyse the gap-map sweep: notes/data_gapmap_par_20260816.jsonl."""
import json
import math
import os
from collections import defaultdict

F = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "..", "notes", "data_gapmap_par_20260816.jsonl")


def main():
    rows = [json.loads(l) for l in open(F)]
    g = [r for r in rows if r.get("kind") == "gap"]
    hits = [r for r in g if r["solutions"]]
    print("=" * 104)
    print(f"GAP MAP -- {len(g)} cells swept, {len(hits)} with solutions")
    print("=" * 104)

    print("\n§1  WHERE THE ROUNDING GAP IS POPULATED")
    print(f"  {'n':>5} {'p':>7} {'w':>3} {'s':>3} {'d0':>3} | {'sols':>6} {'orbits':>7} "
          f"{'coset':>6} {'noncoset':>9} | {'orbit 1st moment':>17} {'obs/pred':>9}")
    for r in sorted(hits, key=lambda r: (-r["n"], r["w"], r["s"], r["p"])):
        fm = r["orbit_first_moment"]
        print(f"  {r['n']:>5} {r['p']:>7} {r['w']:>3} {r['s']:>3} {r['d0']:>3} | "
              f"{r['solutions']:>6} {r['orbits_measured']:>7} {r['cosets']:>6} "
              f"{r['noncoset']:>9} | {fm:>17.5g} {r['orbits_measured']/fm:>9.2f}")

    print("\n§2  THE ORBIT FIRST MOMENT AS A PREDICTOR (R58 §3), across the transition")
    print(f"  {'(n,w,s)':>14} | {'cells':>6} {'max 1st moment':>15} {'cells w/ sols':>14} "
          f"{'largest 1st moment with NO solution':>36}")
    fam = defaultdict(list)
    for r in g:
        fam[(r["n"], r["w"], r["s"])].append(r)
    for k in sorted(fam):
        rs = fam[k]
        withs = [r for r in rs if r["solutions"]]
        nos = [r for r in rs if not r["solutions"]]
        mx = max(r["orbit_first_moment"] for r in rs)
        mxno = max((r["orbit_first_moment"] for r in nos), default=0.0)
        print(f"  {str(k):>14} | {len(rs):>6} {mx:>15.4g} {len(withs):>14} {mxno:>36.4g}")

    print("\n§3  WHAT THE SOLUTIONS LOOK LIKE (R58 §4, R65 §4)")
    print(f"  {'n':>5} {'p':>7} {'w':>3} {'s':>3} | {'point groups':>26} {'tau hist':>18} "
          f"{'tau>=1 sols':>12} {'tau>=1 random':>14}")
    for r in sorted(hits, key=lambda r: (-r["n"], r["w"], r["s"], r["p"])):
        print(f"  {r['n']:>5} {r['p']:>7} {r['w']:>3} {r['s']:>3} | {str(r['point_groups']):>26} "
              f"{str(r['tau_hist']):>18} {str(r['tau_ge1_frac_solutions']):>12} "
              f"{r['tau_ge1_frac_random']:>14.4f}")

    print("\n§4  THE CEILING: p >= n+1 forces the first moment down")
    print("  the gap can only be populated where n^{s-1} >~ s! p^w with p at its floor.")
    print(f"  {'(n,w,s)':>14} {'p_min':>8} {'1st moment at p_min':>21} {'populated?':>12}")
    for k in sorted(fam):
        rs = sorted(fam[k], key=lambda r: r["p"])
        r0 = rs[0]
        pop = any(r["solutions"] for r in rs)
        print(f"  {str(k):>14} {r0['p']:>8} {r0['orbit_first_moment']:>21.4g} "
              f"{('YES' if pop else 'no'):>12}")


if __name__ == "__main__":
    main()
