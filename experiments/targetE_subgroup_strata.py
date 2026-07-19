#!/usr/bin/env python3
"""Target E' subgroup-lattice stratification (targetE_mechanism_audit.md hypothesis).

For a collision orbit (A,B) in mu_s^3 x mu_s^3 with sum a = sum b, sum a^2 = sum b^2
but {a} != {b} as multisets (i.e. an EXCESS collision mod p, not a char-0 one),
define its stratum
    e(A,B) := |smallest subgroup mu_e s.t. all 6 coords lie in one coset c.mu_e|
            = s / gcd(s, {k_i - k_j : all six exponents k}),
where c_i = zeta^{k_i}, zeta a generator of mu_s.  (Rotation-invariant: e depends
only on the exponent-difference set.)

Hypothesis: the excess concentrates at PROPER strata e < s (coords squeeze into a
small subgroup coset).  This would EXPLAIN 'prime s cleanest' (prime s has only
e in {1, s}, so only the light full stratum e=s), and localizes Target E' to
sub-subgroup collisions.

We enumerate all colliding pairs at a bad prime (found earlier), exclude diagonal
(same multiset) and char-0 (e_1=e_2=0 cube triples when 3|s), and histogram the
excess by stratum e.
"""

import numpy as np
from math import gcd
from collections import defaultdict


def primroot(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def strata(p, s):
    g = primroot(p)
    zeta = pow(g, (p - 1) // s, p)          # generator of mu_s
    elt = [pow(zeta, k, p) for k in range(s)]   # elt[k] = zeta^k
    elt = np.array(elt, dtype=np.int64)
    # triples by exponent (k1,k2,k3); value sums mod p
    K = np.arange(s)
    e1 = elt  # zeta^k
    e2 = (elt * elt) % p
    # group triples by (S1,S2) key
    buckets = defaultdict(list)
    for k1 in range(s):
        for k2 in range(s):
            s1_12 = (e1[k1] + e1[k2]) % p
            s2_12 = (e2[k1] + e2[k2]) % p
            for k3 in range(s):
                S1 = (s1_12 + e1[k3]) % p
                S2 = (s2_12 + e2[k3]) % p
                buckets[(S1, S2)].append((k1, k2, k3))
    excess_by_e = defaultdict(int)
    total_excess = 0
    cube_exps = None
    if s % 3 == 0:
        # cube triples: exponents {t, t+s/3, t+2s/3}; e_1=e_2=0
        third = s // 3
        cube_exps = set(frozenset(((t + j * third) % s) for j in range(3))
                        for t in range(s))

    def same_multiset(A, B):
        return sorted(A) == sorted(B)

    def is_cube(A):
        return cube_exps is not None and frozenset(A) in cube_exps

    for key, tris in buckets.items():
        if len(tris) < 2:
            continue
        for A in tris:
            for B in tris:
                if A == B:
                    continue
                if same_multiset(A, B):
                    continue                    # diagonal (char-0)
                if is_cube(A) and is_cube(B):
                    continue                    # char-0 cube-triple pair
                # excess collision: compute stratum e
                exps = list(A) + list(B)
                diffs = [(exps[i] - exps[0]) % s for i in range(1, 6)]
                gg = s
                for dd in diffs:
                    gg = gcd(gg, dd)
                gg = gcd(gg, s)
                e = s // gg if gg else s
                excess_by_e[e] += 1
                total_excess += 1
    return total_excess, dict(sorted(excess_by_e.items()))


if __name__ == "__main__":
    # (p, s) bad primes located in targetE_mechanism.py run
    cases = [(313, 24), (881, 40), (421, 28), (6481, 48), (5857, 96),
             (599, 23), (5953, 31)]   # last two: s prime (only e in {1,s})
    print(f"{'p':>6}{'s':>4}{'excess':>9}  strata {{e: count}}  (proper e<s => hypothesis)")
    for p, s in cases:
        if (p - 1) % s:
            continue
        tot, strat = strata(p, s)
        # fraction of excess in PROPER strata (e < s)
        proper = sum(v for e, v in strat.items() if e < s)
        frac = proper / tot if tot else 0.0
        divs = [e for e in strat if s % e == 0]
        print(f"{p:>6}{s:>4}{tot:>9}  {strat}")
        print(f"        -> proper-stratum (e<s) fraction = {frac:.3f}"
              f"   (all e | s: {all(s % e == 0 for e in strat)})")
