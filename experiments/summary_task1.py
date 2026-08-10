#!/usr/bin/env python3
"""Consolidated Task-1 table: LP2 / LP1 / packing / annealed / construction(F_q) / brute-force.
Agent's work.  Not vouched by the orchestrator."""
import sys, json
from fractions import Fraction
from math import comb, log2
sys.path.insert(0, "/home/user/proxigap/experiments")
from two_sided_lp import (krawtchouk_table, mds_dual_weights, solve_cell,
                          annealed_norm, lg)
from brute_lambda import gf_tables, mu_n, staircase_count

# exact brute-force / best-known Lambda, indexed by d
BF = {
    (8, 4, 9):  {0: (1, 'exact'), 1: (1, 'exact'), 2: (1, 'exact'), 3: (8, 'exact'),
                 4: (70, 'exact'), 5: (449, 'exact'), 6: (1470, 'exact'),
                 7: (4033, 'exact'), 8: (6561, 'exact')},
    (16, 8, 17): {0: (1, 'exact'), 4: (1, 'lower'), 5: (4, 'lower'), 6: (32, 'lower'),
                  7: (673, 'lower')},
}


def fqcons(n, k, q, d):
    """construction count over F_q at the dyadic radius d = n(1-rho) - n/u, if d is one."""
    ADD, MUL, NEG, INV, prim = gf_tables(q)
    u = 2
    out = None
    while u <= n:
        if n % u == 0 and (q - 1) % u == 0:
            du = n - k - n // u
            if du == d:
                c, _ = staircase_count(q, u, k, n, MUL, prim, ADD)
                char0 = comb(u // 2 - 1, (k * u) // (2 * n)) if u >= 4 else 1
                out = (u, c, char0)
        u *= 2
    return out


def go(cells):
    for (n, k, q, ds) in cells:
        K = krawtchouk_table(n, q); A = mds_dual_weights(n, k, q); N = q ** k
        print(f"\n=== n={n} k={k} q={q}  rho={k}/{n}  N=2^{lg(N):.4f} ===")
        hdr = (f"{'d':>3} {'u':>4} {'log2 LP2':>10} {'log2 LP1':>10} {'log2 pack':>10} "
               f"{'log2 ann':>10} {'log2 consFq':>12} {'log2 cons0':>11} {'log2 BF':>10} "
               f"{'LP2 - best':>11} {'iii moves?':>10}")
        print(hdr); print("-" * len(hdr))
        for d in ds:
            r2 = solve_cell(n, k, q, d, K, A, True)
            r1 = solve_cell(n, k, q, d, K, A, False)
            ann = annealed_norm(n, q, d) * N
            pk = Fraction(comb(n, k), comb(n - d, k)) if n - d >= k else None
            fc = fqcons(n, k, q, d)
            u, cfq, c0 = fc if fc else (0, 1, 1)
            bf = BF.get((n, k, q), {}).get(d)
            best = max([float(ann), float(cfq)] + ([float(bf[0])] if bf else []))
            print(f"{d:3d} {u:4d} {lg(r2['opt']*N):10.5f} {lg(r1['opt']*N):10.5f} "
                  f"{(lg(pk) if pk else float('nan')):10.5f} {lg(ann):10.5f} "
                  f"{log2(cfq):12.5f} {log2(c0):11.5f} "
                  f"{(log2(bf[0]) if bf else float('nan')):10.5f} "
                  f"{lg(r2['opt']*N)-log2(best):11.5f} "
                  f"{('YES' if r2['opt'] != r1['opt'] else 'no'):>10}"
                  + (f"   [BF {bf[1]}]" if bf else ""))


if __name__ == "__main__":
    go([(8, 4, 9, list(range(9))),
        (16, 8, 17, list(range(17))),
        (16, 8, 97, [0, 4, 6, 7, 8, 9, 10]),
        (32, 16, 97, [0, 8, 12, 14, 15, 16, 17]),
        (32, 16, 193, [0, 8, 12, 14, 15, 16, 17]),
        (64, 32, 193, [0, 16, 24, 28, 30, 31, 32])])
