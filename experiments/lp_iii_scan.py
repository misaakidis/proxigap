#!/usr/bin/env python3
"""Does constraint (iii) (the MDS dual-weight two-sided bound) ever move the LP value?
Scan (n,k,q,d): compare two-sided LP, one-sided LP, and the packing bound C(n,k)/C(n-d,k).
Agent's work.  Not vouched by the orchestrator."""
import sys, json
from fractions import Fraction
from math import comb, log2
sys.path.insert(0, "/home/user/proxigap/experiments")
from two_sided_lp import krawtchouk_table, mds_dual_weights, solve_cell, annealed_norm, lg

def packing(n, k, d):
    return Fraction(comb(n, k), comb(n - d, k)) if n - d >= k else None

def scan(cases, out=None):
    res = []
    print(f"{'n':>3} {'k':>3} {'q':>5} {'d':>3} {'LP2==LP1':>9} {'LP1==pack':>9} "
          f"{'log2 LP2':>11} {'log2 pack':>11} {'log2 ann':>11} {'nu_j>k != 0':>12}")
    for (n, k, q) in cases:
        K = krawtchouk_table(n, q); A = mds_dual_weights(n, k, q); N = q ** k
        assert sum(A) == q ** (n - k)
        for d in range(0, n + 1):
            r2 = solve_cell(n, k, q, d, K, A, True)
            r1 = solve_cell(n, k, q, d, K, A, False)
            pb = packing(n, k, d)
            nuhi = [j for j in range(k + 1, n + 1) if r2["nu"][j] != 0]
            same = (r2["opt"] == r1["opt"])
            ispk = (pb is not None and r1["opt"] * N == pb)
            print(f"{n:3d} {k:3d} {q:5d} {d:3d} {str(same):>9} {str(ispk):>9} "
                  f"{lg(r2['opt']*N):11.5f} {(lg(pb) if pb else float('nan')):11.5f} "
                  f"{lg(annealed_norm(n,q,d)*N):11.5f} {str(nuhi):>12}", flush=True)
            res.append(dict(n=n, k=k, q=q, d=d, lp2=str(r2["opt"]), lp1=str(r1["opt"]),
                            same=same, is_packing=ispk, nu_hi=nuhi,
                            log2lp2=lg(r2["opt"] * N), log2pack=(lg(pb) if pb else None),
                            log2ann=lg(annealed_norm(n, q, d) * N)))
    if out:
        json.dump(res, open(out, "w"), indent=1)
    return res

if __name__ == "__main__":
    cases = eval(sys.argv[1])
    scan(cases, sys.argv[2] if len(sys.argv) > 2 else None)
