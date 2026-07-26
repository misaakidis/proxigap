#!/usr/bin/env python3
"""A new Aut-orbit invariant for T: the e_3-ratio, and its 2-adic valuation.

Serves corpus claim SA.OPEN.T ("bound the number of Aut-orbits of (Sigma,Sigma^2)-collisions").
Theorem O (c1_T_orbit_structure.md) gives the affine group G = {e -> c e + t}, |G| = n phi(n),
orbit sizes in {n/2, n, 2n}, and Conj:SA <=> T = O(n).  This adds a computable orbit INVARIANT.

(1) DISJOINTNESS.  If A != B collide then A and B are disjoint as multisets.  Proof: a shared
    element cancels from both e_1 and e_2, leaving two 2-multisets with equal e_1 and e_2, hence
    equal by 2-universality (det = xy(y-x)).  So all 9 differences a_i - b_j are nonzero.

(2) THE RESULTANT IDENTITY.  With f_A, f_B the monic cubics, equal (e_1,e_2) means
    f_B = f_A - Delta with Delta = e_3(B) - e_3(A).  Hence f_B(a_i) = -Delta for every i, and

        prod_{i,j} (a_i - b_j)  =  Res(f_A, f_B)  =  prod_i f_B(a_i)  =  -Delta^3 .

    Nine differences, one value.  Tested below.

(3) THE ORBIT INVARIANT.  Write a_i = w^{alpha_i}, b_j = w^{beta_j}.  Then
    e_3(A) = w^{sum alpha}, so d := e_3(B)/e_3(A) = w^delta with delta = sum(beta) - sum(alpha).
    Under a translation e -> e + t both sums shift by 3t, so delta is INVARIANT; under a scaling
    e -> c e, delta -> c delta.  Since c ranges over (Z/n)^*, the complete invariant of the
    Aut-orbit is  v_2(delta).  So T splits as  T = sum_j T_j  over only log2(n) classes.

    delta != 0 mod n, because delta = 0 would give Delta = 0, i.e. f_A = f_B, i.e. A = B.

This script measures T_j -- the first refinement of T by a computable invariant.

Usage: python3 experiments/T_ratio_invariant.py [n ...]
"""
import sys, os
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime, mu


def v2(k, n):
    k %= n
    if k == 0:
        return None                      # excluded: would force A = B
    e = 0
    while k % 2 == 0:
        k //= 2
        e += 1
    return e


def collisions(n, p):
    """all colliding pairs, as pairs of EXPONENT triples"""
    U = mu(n, p).tolist()
    d = defaultdict(list)
    for i in range(n):
        for j in range(i, n):
            sij, qij = U[i] + U[j], U[i] ** 2 + U[j] ** 2
            for k in range(j, n):
                d[((sij + U[k]) % p, (qij + U[k] ** 2) % p)].append((i, j, k))
    out = []
    for v in d.values():
        for a in range(len(v)):
            for b in range(a + 1, len(v)):
                out.append((v[a], v[b]))
    return U, out


def main(ns):
    for n in ns:
        W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
        for p in W:
            U, coll = collisions(n, p)
            if not coll:
                continue
            disj = res_ok = 0
            vv = Counter()
            for A, B in coll:
                disj += len(set(A) & set(B)) == 0
                a = [U[i] for i in A]
                b = [U[j] for j in B]
                e3A = a[0] * a[1] * a[2] % p
                e3B = b[0] * b[1] * b[2] % p
                Delta = (e3B - e3A) % p
                prod = 1
                for x in a:
                    for y in b:
                        prod = prod * (x - y) % p
                res_ok += (prod == (-pow(Delta, 3, p)) % p)
                delta = (sum(B) - sum(A))
                vv[v2(delta, n)] += 1
            tot = len(coll)
            print(f"n={n:4d} p={p:6d}: {tot:6d} colliding pairs"
                  f"   disjoint {disj}/{tot}"
                  f"   prod(a_i-b_j) = -Delta^3 : {res_ok}/{tot}"
                  f"   {'OK' if res_ok == tot == disj else 'FAIL'}")
            print(f"            v_2(delta) histogram: {dict(sorted((k if k is not None else -1, c) for k, c in vv.items()))}"
                  f"   (v = log2 n = {n.bit_length()-1})")
            break            # first prime with collisions at this n


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [16, 32, 64])
