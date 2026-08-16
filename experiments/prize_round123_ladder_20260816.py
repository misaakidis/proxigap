#!/usr/bin/env python3
"""ROUND 123 -- the resolution ladder, executed.

LANDING C.5: for psi(x) = x^m mapping L onto the subgroup G of size s = n/m, and
a (G,r,q)-useful family F (first q elementary symmetric functions of the members
pinned to common values lambda_i), the word

    f(x) = sum_{i<=q} (-1)^i lambda_i x^{(r-i)m}

has |Lambda(RS[F,L,k], 1 - r/s, f)| >= |F|, with window (r-q-1)m < k <= rm.
C.7 is q = 1 with F the antipodal families in G:
    |F| = C(s/2, r/2)  (r even)   or   C(s/2-1, (r-1)/2)  (r odd).

This runs every (m, r) admissible at n=16, k=8 and compares mu_16 against a
generic domain.  The point: m = 1 needs only an involution in L, but m >= 2 needs
psi to map L ONTO a subgroup, i.e. genuine multiplicativity.
"""
import sys, itertools
from math import comb, sqrt
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import primitive_root
from prize_round121_listsearch_20260816 import build, list_size


def main():
    n, k = 16, 8
    rho = k / n
    john, cap = 1 - sqrt(rho), 1 - rho
    print("=" * 100)
    print(f"123. THE RESOLUTION LADDER, EXECUTED.  n={n} k={k}"
          f"  Johnson={john:.4f} capacity={cap:.4f}")
    print("=" * 100)
    print(f"{'m':>3} {'s':>4} {'r':>3} {'agree':>6} {'delta':>8} {'regime':>9}"
          f" {'C.7':>5} {'p':>7} {'mu_16':>8} {'random':>8}")
    rng = np.random.default_rng(123)
    for p in (6529, 12289):
        if (p - 1) % n:
            continue
        g = primitive_root(p)
        a = pow(g, (p - 1) // n, p)
        mu = [pow(a, i, p) for i in range(n)]
        subs, L = build(mu, k, p)
        D = np.array(mu, dtype=np.int64) % p
        rnd = [int(x) for x in rng.choice(np.arange(1, p), size=n, replace=False)]
        subsR, LR = build(rnd, k, p)
        DR = np.array(rnd, dtype=np.int64) % p
        for m in (1, 2, 4):
            s = n // m
            G = sorted({pow(int(v), m, p) for v in D})
            assert len(G) == s
            for r in range(2, s + 1):
                if not ((r - 2) * m < k <= r * m):
                    continue
                agree = r * m
                delta = 1 - agree / n
                pred = comb(s // 2, r // 2) if r % 2 == 0 else comb(s // 2 - 1, (r - 1) // 2)
                cnt = {}
                for S in itertools.combinations(G, r):
                    e1 = int(sum(S) % p)
                    cnt[e1] = cnt.get(e1, 0) + 1
                lam1 = max(cnt.items(), key=lambda kv: kv[1])[0]
                w = lambda Dom: np.array(
                    [(pow(int(v), r * m, p) - lam1 * pow(int(v), (r - 1) * m, p)) % p
                     for v in Dom], dtype=np.int64)
                lmu = list_size(w(D), subs, L, p, agree)
                lrn = list_size(w(DR), subsR, LR, p, agree)
                tag = "BAND" if john < delta < cap else ("<Johnson" if delta <= john else ">=cap")
                print(f"{m:3d} {s:4d} {r:3d} {agree:6d} {delta:8.4f} {tag:>9}"
                      f" {pred:5d} {p:7d} {lmu:8d} {lrn:8d}")
        print()
    print("  m=1 rungs survive on a generic domain only through the background;")
    print("  m>=2 rungs give EXACTLY 0 there, because psi(x)=x^m needs L to be a group.")


if __name__ == "__main__":
    main()
