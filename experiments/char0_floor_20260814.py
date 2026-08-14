#!/usr/bin/env python3
r"""Verify: the EXP3 plateaus at non-2-power M are the CHARACTERISTIC-0 floors.

EXP3 (laptop run 1) found W(M,D,p) stabilizing, for large b, at values ABOVE
the comb 2^(M/2) exactly when M is not a 2-power:
    M = 24, D = 1:  plateau 10,000      (comb 4,096)
    M = 40, D = 1,2: plateau 1,336,336  (comb 1,048,576)
while M = 16, 32 plateau at the comb exactly.  The projective round's comb
theorem used Redei-de Bruijn-Schoenberg at the single prime 2 -- valid ONLY
for 2-power M.  For M = 8*3 and M = 8*5 the vanishing sums of 2M-th roots of
unity also carry the prime rotations R_3 and R_5, so the char-0 solution set
is strictly larger than the comb.  This script counts the char-0 solutions
    #{eta in {+-1}^M : sum_c eta_c zeta_M^c = 0  in  Z[zeta_M]}
EXACTLY (integer arithmetic in the power basis mod Phi_M, meet-in-the-middle)
and checks them against the measured plateaus.
"""
import numpy as np


def cyclotomic(N):
    # integer coefficients of Phi_N via repeated exact division of x^d - 1
    def polydiv_exact(a, b):
        a = list(a)
        out = [0] * (len(a) - len(b) + 1)
        for i in range(len(a) - len(b), -1, -1):
            c = a[i + len(b) - 1] // b[-1]
            out[i] = c
            for j, bc in enumerate(b):
                a[i + j] -= c * bc
        assert all(v == 0 for v in a), "non-exact division"
        return out

    phi = {1: [-1, 1]}
    for d in range(2, N + 1):
        if N % d == 0:
            poly = [0] * (d + 1)
            poly[0], poly[d] = -1, 1
            for e in range(1, d):
                if d % e == 0:
                    poly = polydiv_exact(poly, phi[e])
            phi[d] = poly
    return phi[N]


def root_vectors(M):
    """zeta_M^c, c = 0..M-1, as integer vectors in the power basis mod Phi_M."""
    Phi = cyclotomic(M)
    deg = len(Phi) - 1
    red = [-c for c in Phi[:-1]]            # x^deg = red[0] + red[1] x + ...
    vecs = []
    cur = [0] * deg
    cur[0] = 1
    for _ in range(M):
        vecs.append(cur[:])
        nxt = [0] + cur[:-1]
        ov = cur[-1]
        if ov:
            for j in range(deg):
                nxt[j] += ov * red[j]
        # note: nxt currently has length deg+1 head? fix: shift produced len deg
        cur = nxt[:deg]
    return np.array(vecs, dtype=np.int64)   # (M, deg)


def char0_count(M):
    V = root_vectors(M)
    half = M // 2

    def sums(rows):
        S = np.zeros((1, V.shape[1]), dtype=np.int64)
        for r in rows:
            S = np.concatenate([S + r, S - r])
        return S

    A = sums(V[:half])
    B = -sums(V[half:])
    # join on exact integer tuples
    from collections import Counter
    ca = Counter(map(tuple, A.tolist()))
    return sum(ca.get(tuple(b), 0) for b in B.tolist())


def main():
    expect = {16: ("2^8 (comb)", 256), 24: ("EXP3 plateau", 10000),
              32: ("2^16 (comb)", 65536), 40: ("EXP3 plateau", 1336336)}
    print("char-0 solution counts of  sum eta_c zeta_M^c = 0,  eta in {+-1}^M")
    print(f"  {'M':>4} {'comb 2^(M/2)':>13} {'char-0 count':>13}"
          f" {'measured plateau / theory':>26} {'match':>6}")
    for M in (16, 24, 32, 40):
        c = char0_count(M)
        tag, val = expect[M]
        print(f"  {M:>4} {2 ** (M // 2):>13,} {c:>13,}"
              f" {f'{val:,} ({tag})':>26} {str(c == val):>6}")


if __name__ == "__main__":
    main()
