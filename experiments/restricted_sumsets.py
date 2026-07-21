#!/usr/bin/env python3
"""
restricted_sumsets.py -- checks for notes/restricted_sumsets.md.

In power-sum coordinates the DP transition is (p1,p2) -> (p1+x, p2+x^2), so with
P = {(x,x^2) : x in mu_n} subset F_p^2 the fibre count is the representation function of a
RESTRICTED sumset:  G(z) = #{m-subsets S of P with sum(S) = z},  sum_z G(z) = C(n,m).

Tests:
  (1) support vs max        -- refutes "large fibre => small support"
  (2) Sidon property of P   -- true, settles m=2
  (3) collinearity          -- P is not in a coset of a proper subgroup
  (4) classical bound gap   -- min(p, m(n-m)+1) vs the true support
"""
import sys
sys.path.insert(0, '/home/marios/source/proxigap')
from itertools import combinations
from math import comb
import experiments.rem_correlation as R


def support_and_max(n, p, m):
    G = R.fibre_table(n, p, m)
    return int((G > 0).sum()), int(G.max()), int(G.sum()), p * p


def is_sidon(n, p):
    """P = {(x,x^2)} Sidon in F_p^2?  x+y=u+v & x^2+y^2=u^2+v^2  =>  {x,y}={u,v}."""
    els = [int(x) for x in R.mu(n, p)]
    seen = set()
    for a, b in combinations(els, 2):
        k = ((a + b) % p, (a * a + b * b) % p)
        if k in seen:
            return False
        seen.add(k)
    return True


def max_collinear(n, p):
    """Largest number of points of P on one affine line (a line meets a parabola in <=2)."""
    els = [int(x) for x in R.mu(n, p)]
    pts = [(x, x * x % p) for x in els]
    best = 0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[j]
            c = sum(1 for (x, y) in pts
                    if ((x - x1) * (y2 - y1) - (y - y1) * (x2 - x1)) % p == 0)
            best = max(best, c)
    return best


def classical_support_bound(n, p, m):
    """Dias da Silva-Hamidoune / Karolyi shape: min(q, m(|A|-m)+1) with q = smallest prime
    divisor of the ambient group order.  For F_p^w that is p -- NOT p^w."""
    return min(p, m * (n - m) + 1)


if __name__ == '__main__':
    print("(1) does a large max force a small support?")
    print(f"{'n':>4}{'p':>6}{'m':>4} {'|supp|':>9} {'cells':>8} {'supp/cells':>11} {'max G':>9}")
    for (n, p, m) in [(16,17,8),(32,97,10),(32,97,16),(64,193,8),(32,577,8),(16,97,8),(16,257,8)]:
        s, mx, tot, cells = support_and_max(n, p, m)
        print(f"{n:>4}{p:>6}{m:>4} {s:>9} {cells:>8} {s/cells:>11.4f} {mx:>9}")
    print("\n(2) P is a Sidon set / (3) P is not contained in an affine line:")
    for (n, p) in [(16,97),(32,193)]:
        print(f"    n={n} p={p}: Sidon={is_sidon(n,p)}  max collinear={max_collinear(n,p)} of {n}")
    print("\n(4) classical support lower bound vs truth:")
    for (n, p, m) in [(16,97,8),(16,257,8),(32,449,8)]:
        s, mx, tot, cells = support_and_max(n, p, m)
        b = classical_support_bound(n, p, m)
        print(f"    n={n} p={p} m={m}: bound={b:>5}  true |supp|={s:>7}  ratio={s/b:>7.1f}x")
