#!/usr/bin/env python3
"""ROUND 113 -- is the CERTIFICATE + DETERMINANT enough, or is the ideal essential?

Open 111-A needs  rho_q(L\0) = sum_{r != 0} q^{||r||^2} <= eps  for
L = {r in Z^h : sum r_i a_i = 0 mod p}.  For the prize a_i = alpha^i (the ideal
case) and the cyclotomic certificate gives ||r||^2 >= p^{2/h}.

Question: does  "det = p  AND  lambda_1^2 >= p^{2/h}"  already force rho small,
or do random knapsack lattices with the same minimum have much larger theta?

Measured at h=16 by meet-in-the-middle over |r_i| <= 2.
"""
import sys
from math import log2, log, sqrt
import numpy as np
sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup
from prize_round111_banaszczyk_20260816 import q_and_A

def theta(q, t=30): return 1.0 + 2.0*sum(q**(m*m) for m in range(1, t))

def rho_and_lam(a, p, q, h, R=2):
    """MITM over |r_i|<=R: returns (rho including r=0, lambda_1^2)."""
    def tab(idx):
        syn = np.zeros(1, dtype=np.int64); w = np.ones(1); nsq = np.zeros(1, dtype=np.int32)
        for i in idx:
            ss, ww, nn = [], [], []
            for c in range(-R, R+1):
                ss.append((syn + c*int(a[i])) % p); ww.append(w*(q**(c*c))); nn.append(nsq + c*c)
            syn = np.concatenate(ss); w = np.concatenate(ww); nsq = np.concatenate(nn)
        return syn, w, nsq
    sA, wA, nA = tab(range(h//2)); sB, wB, nB = tab(range(h//2, h))
    A = np.zeros(p); np.add.at(A, sA, wA)
    B = np.zeros(p); np.add.at(B, (-sB) % p, wB)
    rho = float(np.dot(A, B))
    oA = np.full(p, 1<<20, dtype=np.int64); np.minimum.at(oA, sA, nA.astype(np.int64))
    oB = np.full(p, 1<<20, dtype=np.int64); np.minimum.at(oB, (-sB) % p, nB.astype(np.int64))
    tot = oA + oB
    # smallest nonzero ||r||^2: syndrome 0 also holds r=0, so take second-smallest there
    lam = int(np.min(tot[1:])) if p > 1 else 0
    # r=0 lives at syndrome 0 with norm 0; find the min positive norm at syndrome 0 too
    m0 = np.sort(nA[sA == 0])
    n0 = np.sort(nB[(-sB) % p == 0])
    cand = [lam]
    if len(m0) > 1: cand.append(int(m0[1]))
    if len(n0) > 1: cand.append(int(n0[1]))
    return rho, min(cand)

def main():
    n = 32; h = n//2; s = h+2
    q, W = q_and_A(h, s); th = theta(q)
    rng = np.random.default_rng(11)
    print("="*100)
    print(f"IDEAL vs RANDOM knapsack lattices,  h={h}, q={q:.6f}")
    print("="*100)
    for p in (251297, 515969, 792769):
        cert = p ** (2.0/h)
        rnd_theta = (th**h - 1)/p
        alpha, _ = setup(n, p)
        aid = np.array([pow(alpha, i, p) for i in range(h)], dtype=np.int64)
        rho_i, lam_i = rho_and_lam(aid, p, q, h)
        rows = []
        for _ in range(40):
            a = rng.integers(1, p, size=h, dtype=np.int64)
            rows.append(rho_and_lam(a, p, q, h))
        lam = np.array([r[1] for r in rows]); rr = np.array([r[0]-1 for r in rows])
        ok = lam >= np.ceil(cert)
        print(f"\np = {p}   certificate ceil(p^(2/h)) = {int(np.ceil(cert))}"
              f"   random-lattice theta excess = {rnd_theta:.5g}")
        print(f"  IDEAL          : lambda_1^2 = {lam_i:3d}   rho-1 = {rho_i-1:.6g}"
              f"   ratio to random = {(rho_i-1)/rnd_theta:.3f}")
        print(f"  RANDOM (40)    : lambda_1^2 in [{lam.min()},{lam.max()}]"
              f"   rho-1 in [{rr.min():.4g}, {rr.max():.4g}]"
              f"   median {np.median(rr):.4g}")
        if ok.sum():
            print(f"  RANDOM with lambda_1^2 >= certificate ({ok.sum()} of 40):"
                  f"   rho-1 max = {rr[ok].max():.4g}"
                  f"   ratio to random-lattice value = {rr[ok].max()/rnd_theta:.3f}")
        print(f"  correlation log(rho-1) vs lambda_1^2 : "
              f"{np.corrcoef(lam, np.log(np.maximum(rr,1e-12)))[0,1]:.3f}")
    print()
    print("  If conditioning on lambda_1^2 >= certificate already caps rho-1 near")
    print("  the random-lattice value, the certificate + determinant may suffice;")
    print("  if outliers survive, the ideal structure is essential.")

if __name__ == "__main__":
    main()
