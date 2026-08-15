#!/usr/bin/env python3
"""PRIZE ROUND 17 -- the FIBRE mechanism, and what the sporadic primes do.

Two probes, both exact.

F. THE FIBRE MECHANISM (Theorem P-P2).  The tower's second functor is
   restriction to a coset: RS[mu_n,k] restricted to c*mu_m is again RS[mu_m,k]
   (twisted by c) whenever k <= m -- same dimension, rate multiplied by
   M = n/m.  The attack it powers is CLASS EXCHANGE: let f1, f2 each be a
   DIFFERENT codeword on each coset of mu_m.  Then for any ordered pair of
   distinct classes (j1,j2) and any point x of class j2, the set

       A = (k+sigma-1 points of class j1) + {x}

   witnesses exactly one direction: the codeword is forced to be the class-j1
   one (it agrees on >= k points), so the only condition left is
   D_{alpha,beta}(x) = 0 with D = alpha(c_{1,j1}-c_{1,j2}) + beta(c_{2,j1}-c_{2,j2}),
   one linear condition on [alpha:beta].  Hence

       B = M(M-1)*m = (M-1)*n,      admissible iff k + sigma - 1 <= m.

   This is the season's M(M-1)h coset charge (P-G2), whose prize-scale value is
   (n/m - 1)n <= n^2/k ~ 2^24 -- polynomial, never binding.

S. THE SPORADICS.  Every tower mechanism counts DISTINCT VALUES OF A SYMMETRIC
   FUNCTION OF SUBSETS of the domain:

       KKH sec.2   #{ sum_{y in S} y        : |S| = r }
       KKH app.A   #{ prod_{y in S} (z - y) : |S| = r }

   Two subsets collide iff a difference of two such values -- an algebraic
   integer in Z[zeta_s] -- vanishes mod p.  Over Q the cyclotomic rigidity of
   Phi_{2^j}(X) = X^{2^{j-1}} + 1 forces only the antipodal relations
   zeta + (-zeta) = 0, so the count is a fixed generic integer; the primes with
   extra vanishing are exactly the season's m-term SPORADICS, and there the
   attack's count DROPS.  This probe measures the drop.

Run:  python3 experiments/prize_round17_fibre_sporadics_20260815.py
"""

import functools
import itertools
from math import comb

import numpy as np

print = functools.partial(print, flush=True)

import sys
sys.path.insert(0, "experiments")
from prize_round17_geometry_20260815 import Fast, mu, res_depth_or_none  # noqa


def class_exchange(cell, m, rng):
    """f_i = a different codeword on each coset of mu_m."""
    q, n, k, dom = cell.q, cell.n, cell.k, cell.dom
    cls = {}
    for i, x in enumerate(dom):
        cls.setdefault(pow(x, m, q), []).append(i)
    out = []
    for _ in range(2):
        f = [0] * n
        for _key, idxs in cls.items():
            c = [int(v) for v in rng.integers(0, q, k)]
            for i in idxs:
                f[i] = sum(c[j] * pow(dom[i], j, q) for j in range(k)) % q
        out.append(f)
    return out


def probe_F():
    print("F. THE FIBRE MECHANISM: prediction B = M(M-1)m = (n/m - 1)n, "
          "admissible iff m >= k+sigma-1")
    print()
    for q in (97, 113, 193):
        for (n, k, sigma) in [(16, 4, 2), (16, 4, 3), (16, 4, 4), (16, 4, 5),
                              (16, 8, 2), (16, 8, 3)]:
            cell = Fast(q, n, k, sigma)
            rng = np.random.default_rng(7)
            for m in (2, 4, 8, 16):
                if n % m:
                    continue
                vals = [cell.B(*class_exchange(cell, m, rng)) for _ in range(6)]
                M = n // m
                ok = m >= k + sigma - 1
                pred = (M - 1) * n if ok else None
                print(f"  q={q:>4} n={n} k={k} sigma={sigma} t={cell.t} | "
                      f"m={m:>2} M={M:>2} admissible={'yes' if ok else 'no '} "
                      f"pred={str(pred):>5}  measured B={vals}")
            print()


def probe_S(n=16, s=8, r=4):
    print(f"S. THE SPORADICS: #distinct symmetric functions of {r}-subsets of "
          f"mu_{s}; generic value C({s},{r}) = {comb(s, r)}")
    print()
    print("{:>7} {:>8} {:>12} {:>15} {:>18}".format(
        "p", "2-adic", "res.depth", "#distinct SUMS", "#distinct PRODUCTS"))
    print("{:>7} {:>8} {:>12} {:>15} {:>18}".format(
        "", "p-1", "mu_16", "(KKH sec.2)", "(KKH app.A, max_z)"))
    for p in [17, 97, 113, 193, 241, 257, 337, 353, 401, 433, 449, 577, 641,
              673, 769, 1153, 12289, 65537]:
        if (p - 1) % n:
            continue
        d16, G = mu(n, p), mu(s, p)
        v2, t = 0, p - 1
        while t % 2 == 0:
            t //= 2
            v2 += 1
        sums = len({sum(S) % p for S in itertools.combinations(G, r)})
        best = 0
        for z in range(2, p):
            if z in G:
                continue
            c = set()
            for S in itertools.combinations(G, r):
                v = 1
                for y in S:
                    v = v * ((z - y) % p) % p
                c.add(v)
            best = max(best, len(c))
            if best == comb(s, r) or z > 60:
                break
        print("{:>7} {:>8} {:>12} {:>15} {:>18}".format(
            p, f"2^{v2}", str(res_depth_or_none(d16, p)), sums, best))
    print()
    print("  Reading: the count can only DROP below the generic value, and it "
          "drops exactly at the")
    print("  sporadic primes (17: depth 3, 70->16;  97: depth 4, 70->62).  At "
          "the prize field (~2^255)")
    print("  no collision is reachable, so the structured count is the full "
          "C(n/m, k/m+1).")


if __name__ == "__main__":
    probe_F()
    probe_S()
