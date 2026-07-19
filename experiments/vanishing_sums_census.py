"""(R') via the x^s-1 divisor algebra: the z=0, w=1 fiber IS the set of vanishing
sums of s-th roots of unity. Validate the Lam-Leung/Mann/Conway-Jones reframing.

X_0 (w=1) = #{ m-subsets M of mu_s : sum_{a in M} a = 0 }
          = #{ vanishing sums of s-th roots of unity of weight m, distinct terms }.

By Lam-Leung/Mann: every vanishing sum of n-th roots of unity is an N-combination
of full prime-subgroup cosets (mu_p-cosets, p | s prime); the MINIMAL ones are the
prime cosets. So the fiber splits:
   X_0 = (coset-union vanishing sums = the condensate) + (primitive = the GAS).
(R') at w=1 <=> #primitive vanishing m-sums <= poly(s) * max(1, annealed).

This census counts both and checks: (a) coset part matches the coset-union count,
(b) the primitive/gas part stays small (poly), (c) how gas scales with m, s.
"""
import itertools
import numpy as np
from math import comb
from collections import defaultdict


def subgroup(p, s):
    assert (p - 1) % s == 0
    for g in range(2, p):
        h = pow(g, (p - 1) // s, p)
        H = [pow(h, i, p) for i in range(s)]
        if len(set(H)) == s:
            return H
    raise RuntimeError


def is_coset_union(idx_set, s):
    """M (exponent set mod s) invariant under i -> i + s/d for some d>1 | s."""
    for d in range(2, s + 1):
        if s % d == 0:
            step = s // d
            if all(((i + step) % s) in idx_set for i in idx_set):
                return True
    return False


def run(p, s, mlist):
    H = subgroup(p, s)
    print(f"=== mu_{s} in F_{p} (s={s}, prime factors {sorted(set(f for f in range(2,s+1) if s%f==0 and all(f%q for q in range(2,f))))}) ===")
    for m in mlist:
        if comb(s, m) > 2_500_000:
            continue
        X0 = 0
        coset = 0
        prim_examples = []
        for c in itertools.combinations(range(s), m):
            if sum(H[i] for i in c) % p == 0:
                X0 += 1
                if is_coset_union(set(c), s):
                    coset += 1
                elif len(prim_examples) < 3:
                    prim_examples.append(tuple(c))
        gas = X0 - coset
        A = comb(s, m) / p          # w=1 annealed
        print(f"  m={m:2d}  C={comb(s,m):>7}  A={A:7.2f}  X0={X0:>5}  coset={coset:>5}  "
              f"GAS(primitive)={gas:>4}  gas/max(1,A)={gas/max(1.0,A):5.2f}")
    print(flush=True)


if __name__ == "__main__":
    run(13, 12, list(range(2, 7)))    # s=12=2^2*3
    run(31, 15, list(range(2, 8)))    # s=15=3*5
    run(41, 20, list(range(2, 11)))   # s=20=2^2*5
    run(31, 30, list(range(2, 8)))    # s=30=2*3*5 (mu_30 = F_31^*)
    print("Reframing valid if: coset part tracks the condensate, and GAS(primitive)")
    print("stays poly / small vs max(1,A). Primitive vanishing sums = the (R') kernel.")
