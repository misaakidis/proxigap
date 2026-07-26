#!/usr/bin/env python3
"""(1) The M7 bound Exc << n^{11/3}, hypothesis check.  (2) Family B: 2-adic valuation in closed form.

PART 1 -- M7.
Vyugin-Makarychev Theorem 2 (their Corvaja-Zannier-type bound, WITH explicit constants):
    P(x,y) of bidegree (m,n), P(0,0) != 0, deg P(x,0) >= 1, G <= F_p^*,
    100(mn)^{3/2} < |G| < (1/3) p^{3/4}   ==>   #{(x,y) in G^2 : P(x,y)=0} <= 16 m n^2 (m+n) |G|^{2/3}.
Our conic (after eliminating x3):
    P_{s,q}(x1,x2) = x1^2 + x1 x2 + x2^2 - s(x1+x2) + (s^2-q)/2 ,
bidegree (2,2), so the constant is 16*2*4*4 = 512 and the range condition is |G| = n > 800.
    P(0,0) = (s^2-q)/2 = e_2  -> the hypothesis fails EXACTLY on the stratum e_2 = 0.
    deg P(x,0) = deg(x^2 - s x + e_2) = 2 >= 1  -- always OK.
Each valid multiset contributes 6 ordered pairs on the conic, so 6h(z) <= 512 n^{2/3}, and
    R_3 = sum_z G(z)^2 <= (max G)(sum G) <= 512 n^{2/3} * n^3 = 512 n^{11/3} .
This script checks that the excluded stratum e_2 = 0 is negligible: sum_{e2=0} G ~ n^3/p ~ n, so it
contributes <= (max G)(n^3/p) = O(n^2).

PART 2 -- the 2-adic valuation, in closed form.
In Z[zeta_{2^v}], (2) = (lambda)^{phi(n)} with lambda = 1 - zeta, and N(lambda) = Phi_n(1) = 2, so
    v_2( Res(Phi_n, f) )  =  v_2( N(f(zeta)) )  =  v_lambda( f(zeta) ) .
Also  v_lambda(zeta^a - zeta^b) = 2^{v_2(a-b)}  -- a formula that exists ONLY for n = 2^v.
Writing f(zeta) = sum_i (zeta^{a_i} - zeta^{b_i}) over a matching of A to B gives the lower bound
    v_lambda(f(zeta))  >=  max over the 6 matchings of  min_i 2^{v_2(a_i - b_i)} .
This script tests whether that bound is TIGHT, i.e. whether v_2(Res) has a closed combinatorial form.

Usage: python3 experiments/m7_and_2adic_valuation.py [n ...]
"""
import sys, os
from itertools import permutations
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime, mu
from resultant_gcd_probe import res_phi, collision_pairs, poly_of


def v2(k):
    k = abs(int(k))
    if k == 0:
        return 99
    e = 0
    while k % 2 == 0:
        k //= 2
        e += 1
    return e


def part1(n, p):
    """the e_2 = 0 stratum: how much of sum_z G(z) does it carry?"""
    U = mu(n, p).tolist()
    tot = 0
    mx = 0
    cnt = defaultdict(int)
    for i in range(n):
        for j in range(n):
            sij = U[i] + U[j]
            pij = U[i] * U[j]
            for k in range(n):
                e2 = (pij + U[k] * sij) % p
                if e2 == 0:
                    tot += 1
                    cnt[((sij + U[k]) % p)] += 1
    if cnt:
        mx = max(cnt.values())
    print(f"  n={n:4d} p={p:6d}:  ordered triples with e_2 = 0 : {tot}"
          f"   (predicted ~ n^3/p = {n**3/p:.1f})   max G on that stratum = {mx}")
    print(f"           stratum contribution to R_3  <=  (max G)(sum G) = {mx*tot}"
          f"   =  {mx*tot/n**3:.4f} n^3   [must be o(n^{{11/3}})]")


def part2(n, p, cap=200):
    """is v_2(Res(Phi_n,f)) = max over matchings of min_i 2^{v_2(a_i-b_i)} ?"""
    hits = Counter()
    seen = 0
    for v in collision_pairs(n, p):
        for a in range(len(v)):
            for b in range(a + 1, len(v)):
                A = list(v[a])          # collision_pairs returns EXPONENT triples
                B = list(v[b])
                f = poly_of(v[a], v[b])
                R = res_phi(f, n)
                if R == 0:
                    continue
                meas = v2(R)
                pred = max(min(2 ** v2(A[i] - B[perm[i]]) for i in range(3))
                           for perm in permutations(range(3)))
                hits[(pred, meas)] += 1
                seen += 1
                if seen >= cap:
                    break
            if seen >= cap:
                break
        if seen >= cap:
            break
    exact = sum(c for (pr, me), c in hits.items() if pr == me)
    lower = sum(c for (pr, me), c in hits.items() if pr <= me)
    print(f"  n={n:4d} p={p:6d}:  {seen} collision polys."
          f"  prediction EXACT in {exact} ({100*exact/max(1,seen):.0f} %),"
          f"  valid as a lower bound in {lower} ({100*lower/max(1,seen):.0f} %)")
    print(f"           (predicted, measured) histogram: {dict(sorted(hits.items()))}")


def main(ns):
    print("=== PART 1: the e_2 = 0 stratum excluded by VM Thm 2 ===")
    for n in ns:
        p = next(q for q in range(n * n + 1, 4 * n * n, n) if isprime(q))
        part1(n, p)
    print("\n=== PART 2: 2-adic valuation of Res(Phi_n, f), closed form? ===")
    for n in ns:
        for p in [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)][:6]:
            if collision_pairs(n, p):
                part2(n, p)
                break


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [16, 32])
