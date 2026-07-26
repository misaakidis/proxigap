#!/usr/bin/env python3
"""The h=3 event at n=88: is it a Z-relation or a mod-p-only (exotic) one?

hmax_prime_divisor_ladder.py found h_max = 3 at n = 88, p = 19273 -- the ONLY h >= 3 in
every window measured so far (273 primes at n = 2^v, plus n = 20,24,28,40,44,48,56,80,96,112).
Three multisets A, B, C in mu_88 share (e1, p2).

Equal e1 means  sum(A) - sum(B) = 0.  Since -1 = zeta^44 lies in mu_88, that is a
VANISHING SUM OF SIX 88th ROOTS OF UNITY.  Lam-Leung over Z: 88 = 2^3 * 11, so a
vanishing sum has length in N*2 + N*11; length 6 = 3*2 forces a decomposition into
THREE ANTIPODAL PAIRS, i.e. a perfect matching a_i - b_j = 44 (mod 88).

So: test every pairing.  If none works, the relation holds only mod p -- an exotic
relation of exactly the kind `g3_mod_p_defect_census.md` found (0/2464 Z-overlap), and
exactly the kind that would break h_max <= 2 at n = 2^v if one ever occurred there.

Usage: python3 experiments/exotic_triple_n88.py
"""
import sys, os
from itertools import permutations
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general


def fibres_with_h(n, p, thr=3):
    U = mu_general(n, p).tolist()
    d = defaultdict(list)
    for i in range(n):
        for j in range(i, n):
            sij, qij = U[i] + U[j], U[i] ** 2 + U[j] ** 2
            for k in range(j, n):
                d[((sij + U[k]) % p, (qij + U[k] ** 2) % p)].append((i, j, k))
    return U, {z: v for z, v in d.items() if len(v) >= thr}


def is_Z_relation(A, B, n):
    """Is sum(zeta^a) - sum(zeta^b) = 0 forced over Z, i.e. a perfect antipodal matching?"""
    half = n // 2
    return any(all((A[i] - B[perm[i]]) % n == half for i in range(len(A)))
               for perm in permutations(range(len(B))))


def main():
    n = 88
    W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
    print(f"n={n}, window = {len(W)} primes ({W[0]}..{W[-1]})")

    hits = []
    for p in W:
        U, big = fibres_with_h(n, p)
        if big:
            hits.append((p, len(big), max(len(v) for v in big.values())))
    print(f"primes with a fibre of h>=3: {len(hits)}/{len(W)}  -> {hits}")

    p = hits[0][0] if hits else 19273
    U, big = fibres_with_h(n, p)
    z0, trip = next(iter(big.items()))
    print(f"\ninspecting p={p}: {len(big)} fibres with h>=3 "
          f"(= {len(big)/n:.2f} x n, i.e. {'ONE mu_n dilation orbit' if len(big)==n else '??'})")
    print(f"  syndrome {z0}, multisets (exponents): {trip}")

    print("\n  pairwise Z-relation test (Lam-Leung: length 6 in mu_88 must be 3 antipodal pairs):")
    ok = True
    for a in range(3):
        for b in range(a + 1, 3):
            A, B = list(trip[a]), list(trip[b])
            z = is_Z_relation(A, B, n)
            ok &= not z
            print(f"    {tuple(A)} vs {tuple(B)}: antipodal matching exists = {z}"
                  f"   (diffs mod {n}: {sorted((x-y) % n for x in A for y in B)})")
    print(f"\n  => the relation is {'MOD-p ONLY (exotic)' if ok else 'a Z-relation'}")

    # e3 separates them (the truncation is what creates the collision)
    print("\n  e3 of each multiset (the coordinate the truncated syndrome discards):",
          [ (U[i]*U[j]*U[k]) % p for i,j,k in trip ])


if __name__ == "__main__":
    main()
