#!/usr/bin/env python3
"""ROUND 111 part K -- is the prime-ideal lattice L generic?

The 114-bit margin in Open 111-A rests on the random-lattice value
   rho_sigma(L) ~ 1 + (theta(q)^h - 1)/p.
This measures the truth at h=16 (n=32) by meet-in-the-middle over the box
|r_i| <= 2, which carries 96.7% of the theta mass at that h, and reports
lambda_1(L)^2 against the cyclotomic certificate p^{2/phi(n)} and against the
random-lattice minimum (p/V_h)^{1/h} * (h/(2 pi e)) ... (Gaussian heuristic).
"""
import sys
from math import comb, log2, pi, log, sqrt, gamma
import numpy as np
sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup
from prize_round111_banaszczyk_20260816 import q_and_A

def theta(q, terms=30):
    return 1.0 + 2.0*sum(q**(m*m) for m in range(1, terms))

def half_table(pw, p, R, q):
    """all vectors on these coords with |r_i|<=R: syndrome, weight q^{||r||^2}."""
    syn = np.zeros(1, dtype=np.int64); w = np.ones(1); nsq = np.zeros(1, dtype=np.int32)
    for a in pw:
        ss, ww, nn = [], [], []
        for c in range(-R, R+1):
            ss.append((syn + c*a) % p); ww.append(w*(q**(c*c))); nn.append(nsq + c*c)
        syn = np.concatenate(ss); w = np.concatenate(ww); nsq = np.concatenate(nn)
    return syn, w, nsq

def main():
    n = 32; h = n//2; s = h+2
    q, W = q_and_A(h, s); th = theta(q)
    print("="*92); print(f"K. IS L GENERIC?  n={n}, h={h}, q={q:.6f}, theta(q)^h = {th**h:.4g}")
    print("="*92)
    print(f"{'p':>9} {'lam1^2':>7} {'cert':>7} {'rho-1 measured':>15} {'rho-1 random':>13} {'ratio':>7}")
    R = 2
    for p in [x for x in range(32*300+1, 32*30000, 32) if is_prime(x)][::1300]:
        alpha, _ = setup(n, p)
        pw = [pow(alpha, i, p) for i in range(h)]
        sA, wA, nA = half_table(pw[:h//2], p, R, q)
        sB, wB, nB = half_table(pw[h//2:], p, R, q)
        A = np.zeros(p); np.add.at(A, sA, wA)
        B = np.zeros(p); np.add.at(B, (-sB) % p, wB)
        rho = float(np.dot(A, B))
        # lambda_1: min ||r||^2 over nonzero matches
        oA = np.full(p, 10**6, dtype=np.int64); np.minimum.at(oA, sA, nA.astype(np.int64))
        oB = np.full(p, 10**6, dtype=np.int64); np.minimum.at(oB, (-sB) % p, nB.astype(np.int64))
        tot = oA + oB
        tot[tot > 10**5] = 10**6
        lam = int(np.sort(tot)[0]) if np.sort(tot)[0] > 0 else int(np.sort(tot)[1])
        # the zero vector sits at syndrome 0 with ||r||^2=0; exclude it
        cand = tot.copy()
        cand[0] = min([v for v in [tot[0]] if v > 0], default=10**6)
        # recompute lambda_1 honestly: smallest positive over all syndromes
        lam = int(min(np.min(tot[1:]), 10**6))
        z = A[0]*B[0]  # includes r=0
        cert = p**(2.0/h)
        rnd = (th**h - 1)/p
        print(f"{p:9d} {lam:7d} {cert:7.2f} {rho-1:15.6g} {rnd:13.6g} {(rho-1)/rnd:7.3f}")
    print()
    print("  cert = p^{2/phi(n)} is the AM-GM certificate lower bound on ||r||^2.")
    print("  ratio < 1 means the ideal lattice is SPARSER in short vectors than random.")

if __name__ == "__main__":
    main()
