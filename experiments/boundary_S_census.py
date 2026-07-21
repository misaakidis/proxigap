#!/usr/bin/env python3
"""
boundary_S_census.py -- exact census of the interleaving boundary term S.

Rung identity (rung_theorem.md):  agr_n(c,r) = 2*agr2 + S, where for y in mu_{n/2}
with square roots {x,-x},  A=q0-r_e, B=q1-r_o,
   agr2 = #{y : A=B=0}                      (fibre agrees at BOTH points)
   S    = #{y : A^2 = y B^2, (A,B)!=(0,0)}  (fibre agrees at EXACTLY ONE point)
Equivalently and transparently:  S = #antipodal fibres {x,-x} on which c agrees
with r at exactly one of the two points.  NOTE: S is a CARDINALITY (>=0), not a
signed count -- there is nothing to cancel by an involution.

Measures, by brute force over all c in P_{<m}:
 (1) identity check  agr = 2*agr2 + S  for every c
 (2) distribution of S over candidates; typical vs max
 (3) T_r(s0) = #{c : S(c) >= s0}, the quantity the rung induction must bound
 (4) comparison of T_r(s0) with p^{m-s0} (the interpolation floor) and the
     union bound C(n/2,s0)*2^s0*p^{m-s0}
 (5) worst case over words r: random words, and the adversarial word built to
     force S = n/2 (every fibre odd).
"""
import sys
import numpy as np
from itertools import product
from math import comb
from sympy import isprime


def subgroup(p, n):
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if all(pow(h, n // d, p) != 1 for d in range(2, n + 1) if n % d == 0) and pow(h, n, p) == 1:
            return [pow(h, k, p) for k in range(n)]
    raise RuntimeError("no subgroup")


def fibres(p, mu):
    """antipodal fibres {x,-x} of mu_n"""
    seen = set(); out = []
    for x in mu:
        if x in seen: continue
        nx = (-x) % p
        seen.add(x); seen.add(nx)
        out.append((x, nx))
    return out


def census(p, n, m, r, mu, fib):
    """brute force over c in P_{<m}: returns arrays agr, agr2, S"""
    pts = mu
    rv = np.array([r[x] for x in pts], dtype=np.int64)
    # evaluate all c: coefficients (c0..c_{m-1})
    P = len(pts)
    powmat = np.array([[pow(x, j, p) for j in range(m)] for x in pts], dtype=np.int64)  # P x m
    agrs = []; agr2s = []; Ss = []
    for coef in product(range(p), repeat=m):
        cv = (powmat @ np.array(coef, dtype=np.int64)) % p
        eq = (cv == rv)
        d = {pts[i]: bool(eq[i]) for i in range(P)}
        a2 = sum(1 for (x, nx) in fib if d[x] and d[nx])
        s = sum(1 for (x, nx) in fib if d[x] != d[nx])
        agrs.append(int(eq.sum())); agr2s.append(a2); Ss.append(s)
    return np.array(agrs), np.array(agr2s), np.array(Ss)


def run(p, n, m, words):
    mu = subgroup(p, n); fib = fibres(p, mu)
    print(f"=== p={p} n={n} m={m}  (#fibres={len(fib)}, #candidates=p^m={p**m}) ===")
    for label, r in words:
        agr, agr2, S = census(p, n, m, r, mu, fib)
        ok = np.all(agr == 2 * agr2 + S)
        print(f"  word={label:12} identity {'OK' if ok else 'FAIL'}   "
              f"S: mean={S.mean():.4f} max={S.max()} (n/2={n//2})   agr max={agr.max()}")
        # T_r(s0)
        row = []
        for s0 in range(1, n // 2 + 1):
            T = int((S >= s0).sum())
            floor = p ** max(m - s0, 0)
            ub = comb(n // 2, s0) * 2 ** s0 * p ** max(m - s0, 0)
            row.append((s0, T, floor, ub))
        print("     s0 :  T_r(s0)      p^(m-s0)   unionbound")
        for s0, T, floor, ub in row:
            if T == 0 and s0 > 1 and row[s0 - 2][1] == 0: continue
            print(f"     {s0:2d} : {T:9d}   {floor:10d}   {ub:11d}")
    print()


def main():
    cases = [(17, 8, 2), (17, 8, 3), (17, 16, 3), (41, 8, 3)]
    for (p, n, m) in cases:
        if (p - 1) % n or not isprime(p): continue
        mu = subgroup(p, n); fib = fibres(p, mu)
        rng = np.random.default_rng(0)
        words = []
        # random word
        words.append(("random", {x: int(rng.integers(0, p)) for x in mu}))
        # zero word (r == 0): then c=0 agrees everywhere
        words.append(("zero", {x: 0 for x in mu}))
        # ADVERSARIAL: force every fibre odd for the specific c = X (i.e. c(x)=x)
        adv = {}
        for (x, nx) in fib:
            adv[x] = x % p                 # c(x)=x agrees here
            adv[nx] = (nx + 1) % p         # disagrees at -x
        words.append(("adversarial", adv))
        run(p, n, m, words)


if __name__ == "__main__":
    main()
