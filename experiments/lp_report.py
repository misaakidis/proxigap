#!/usr/bin/env python3
"""Detailed per-d report for the two-sided LP: primal shape, active set, dual certificate F.
Agent's work.  Not vouched by the orchestrator."""
import sys, json
from fractions import Fraction
from math import comb, log2
sys.path.insert(0, "/home/user/proxigap/experiments")
from two_sided_lp import (krawtchouk_table, mds_dual_weights, solve_cell,
                          annealed_norm, construction_count, solve_cell_float, lg)


def packing_bound(n, k, d):
    if n - d < k:
        return None
    return Fraction(comb(n, k), comb(n - d, k))


def report(n, k, q, ds=None, brute=None, do_float=True):
    K = krawtchouk_table(n, q)
    A = mds_dual_weights(n, k, q)
    N = q ** k
    if ds is None:
        ds = list(range(n + 1))
    print(f"=== n={n} k={k} q={q}  N=q^k=2^{lg(N):.5f} ===")
    maxK = max(abs(K[j][w]) for j in range(n + 1) for w in range(n + 1))
    minKnz = min(abs(K[j][w]) for j in range(n + 1) for w in range(n + 1) if K[j][w] != 0)
    print(f"conditioning: max|K|=2^{lg(maxK):.2f}  min nonzero |K|=2^{lg(minKnz):.2f}  "
          f"dynamic range 2^{lg(maxK)-lg(minKnz):.2f}")
    print("A_j^perp (j>k): " + " ".join(f"{j}:2^{lg(A[j]):.3f}" for j in range(k + 1, n + 1)))
    print()
    hdr = (f"{'d':>3} {'log2 LP2':>11} {'log2 LP1':>11} {'log2 pack':>10} {'log2 ann':>10} "
           f"{'u':>4} {'log2 cons':>9} {'log2 BF':>9} {'LP2-max':>9} {'iii?':>5} {'ntight':>6}")
    print(hdr); print("-" * len(hdr))
    rows = []
    for d in ds:
        r2 = solve_cell(n, k, q, d, K, A, True)
        r1 = solve_cell(n, k, q, d, K, A, False)
        ann = annealed_norm(n, q, d)
        u, cons = construction_count(n, k, d)
        pb = packing_bound(n, k, d)
        # active set among (iii)
        act = [j for j in range(k + 1, n + 1) if abs(r2["bhat"][j]) == A[j] and A[j] != 0]
        nuhi = [j for j in range(k + 1, n + 1) if r2["nu"][j] != 0]
        F = r2["F"]
        tight = [w for w in range(n + 1) if F[w] == (1 if w <= d else 0)]
        bf = brute[d] if brute is not None and d < len(brute) else None
        best = max([float(ann * N), float(cons)] + ([float(bf)] if bf else []))
        gap = lg(r2["opt"] * N) - log2(best) if best > 0 else float('nan')
        print(f"{d:3d} {lg(r2['opt']*N):11.5f} {lg(r1['opt']*N):11.5f} "
              f"{(lg(pb) if pb else float('nan')):10.5f} {lg(ann*N):10.5f} "
              f"{(u if u else 0):4d} {log2(cons):9.5f} "
              f"{(log2(bf) if bf else float('nan')):9.5f} {gap:9.5f} "
              f"{('Y' if act else 'n'):>5} {len(tight):6d}")
        rows.append((d, r2, r1, ann, u, cons, pb, act, nuhi, tight, bf))
    print()
    for (d, r2, r1, ann, u, cons, pb, act, nuhi, tight, bf) in rows:
        print(f"--- d={d} ---")
        b = r2["b"]
        supp = [(w, b[w]) for w in range(n + 1) if b[w] != 0]
        print(f"  primal support (b_w = B_w/N): " +
              ", ".join(f"w={w}:{float(v):.6g}" for w, v in supp))
        print(f"  |supp|={len(supp)}   B_0={float(b[0]*N):.6g}")
        print(f"  active (iii) j: {act}   nonzero nu_j (j>k): {nuhi}")
        print(f"  nu_j all: " + " ".join(f"{j}:{float(r2['nu'][j]):.6g}" for j in range(n + 1)
                                         if r2['nu'][j] != 0))
        print(f"  F(w): " + " ".join(f"{w}:{float(r2['F'][w]):.6g}" for w in range(n + 1)))
        print(f"  F>=0 everywhere: {all(v >= 0 for v in r2['F'])}; tight at w in {tight} "
              f"({len(tight)}/{n+1}, rho*(n+1)={(k/n)*(n+1):.2f})")
        if d + 1 <= n:
            print(f"  cliff: F(d)={float(r2['F'][d]):.6g}  F(d+1)={float(r2['F'][d+1]):.6g}")
    return rows


if __name__ == "__main__":
    n, k, q = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    ds = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[4] else None
    bf = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else None
    if isinstance(bf, dict):
        bf = bf["lambda_max"]
    report(n, k, q, ds, bf)
