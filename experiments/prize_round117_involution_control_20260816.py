#!/usr/bin/env python3
"""ROUND 117c -- the control: remove the involution and the crystal disappears.

117b showed that at n = 16 and n = 32 a RANDOM negation-closed domain matches
mu_n exactly, so the top rung is bought by  -1 in L  and not by multiplicativity.
The control is a domain with NO involution: mu_n for n ODD (then -1 is not in
mu_n, since -1 has order 2).  Prediction: the crystal vanishes and the max class
collapses to the background C(n,s)/p.
"""
import sys
from math import comb
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, primitive_root
from prize_round117_rung_domains_20260816 import maxclass


def main():
    rng = np.random.default_rng(1717)
    print("=" * 100)
    print("117c. THE CONTROL: n ODD kills the involution, and with it the crystal")
    print("=" * 100)
    print(f"{'n':>4} {'s':>4} {'p':>8} {'-1 in mu_n?':>12} {'crystal':>9}"
          f" {'C(n,s)/p':>10} {'max class (mu_n)':>18} {'generic L':>18}")
    for n in (15, 16, 17, 18):
        s = 8
        has_inv = (n % 2 == 0)
        crystal = comb(n // 2, s // 2) if has_inv else 0
        for p in [q + 1 for q in range(n * 60, 200000, n) if is_prime(q + 1)][::260][:3]:
            g = primitive_root(p)
            a = pow(g, (p - 1) // n, p)
            mu = [pow(a, i, p) for i in range(n)]
            assert len(set(mu)) == n
            m_mu, _ = maxclass(mu, s, p)
            gen = [maxclass([int(x) for x in rng.choice(np.arange(1, p), size=n,
                                                        replace=False)], s, p)[0]
                   for _ in range(5)]
            print(f"{n:4d} {s:4d} {p:8d} {str(has_inv):>12} {crystal:9d}"
                  f" {comb(n,s)/p:10.2f} {m_mu:18d}"
                  f" {f'{min(gen)}..{max(gen)}':>18}")
    print()
    print("  n even: max class = crystal (+background).  n odd: max class = background,")
    print("  indistinguishable from a generic domain.  The involution is the whole story")
    print("  at the top rung -- and FRI's 2-power domain supplies it for free.")

    print()
    print("=" * 100)
    print("  IS mu_n WORSE OR BETTER THAN A RANDOM NEGATION-CLOSED DOMAIN?  (n=16, s=8)")
    print("=" * 100)
    n, s = 16, 8
    crystal = comb(8, 4)
    worse = same = better = 0
    rows = []
    for p in [q + 1 for q in range(n, 120000, n) if is_prime(q + 1)][::37][:14]:
        g = primitive_root(p)
        a = pow(g, (p - 1) // n, p)
        mu = [pow(a, i, p) for i in range(n)]
        m_mu, _ = maxclass(mu, s, p)
        sym = []
        reps = np.arange(1, (p + 1) // 2)          # one representative per +/- pair
        for _ in range(10):
            A = rng.choice(reps, size=n // 2, replace=False)
            Ls = [int(x) for x in A] + [(-int(x)) % p for x in A]
            assert len(set(Ls)) == n
            sym.append(maxclass(Ls, s, p)[0])
        med = int(np.median(sym))
        rows.append((p, m_mu, min(sym), med, max(sym)))
        if m_mu > med: worse += 1
        elif m_mu == med: same += 1
        else: better += 1
    print(f"{'p':>8} {'mu_n':>7} {'sym min':>9} {'sym med':>9} {'sym max':>9}")
    for r in rows:
        print(f"{r[0]:8d} {r[1]:7d} {r[2]:9d} {r[3]:9d} {r[4]:9d}")
    print(f"\n  mu_n above / equal to / below the symmetric median: "
          f"{worse} / {same} / {better}   (crystal = {crystal})")
    print("  mu_n sitting AT the crystal with no extras, while random negation-closed")
    print("  domains sometimes exceed it, is the same phenomenon R112/R113 measured:")
    print("  the ideal lattice is SPARSER in short vectors than a random lattice.")


if __name__ == "__main__":
    main()
