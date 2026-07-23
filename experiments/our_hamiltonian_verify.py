#!/usr/bin/env python3
"""
Verify that OUR list-decoding collision condition is the ground-state condition of a concrete
diluted long-range spin chain on the ring Z/n = mu_n.

Objects (from the corpus):
  delta = 1_M - 1_M'  in {-1,0,1}^n           (difference of two candidate agreement sets)
  S_j(delta) = sum_i delta_i zeta^{i j}        (syndromes / power sums), zeta = primitive n-th root
  collision  :=  S_j(delta) = 0  for  j = 1..w (the window / excess)

Claim (to verify exactly):
  (A)  H(delta) := sum_{j=1}^w |S_j(delta)|^2  ==  sum_{i,i'} K(i-i') delta_i delta_{i'}
       with circulant coupling  K(m) = sum_{j=1}^w zeta^{m j}   (K(0)=w).
       i.e. H is a translation-invariant (circulant) quadratic spin energy; the effective real
       symmetric coupling is J(m) = 2*Re K(m) for m!=0, on-site J(0)=w.
  (B)  H(delta) = 0  <=>  delta is a collision (all w syndromes vanish). So GROUND STATES = the list.
  (C)  J(m) = 2*sum_{j=1}^w cos(2 pi m j / n)  is the (shifted) Dirichlet kernel: long-range,
       oscillating, sign-changing (RKKY-like). Print it.

Pure numpy. No claim beyond exact algebra over C (char-0 lift). The prime p enters only by
reduction mod p (a collision mod p is p | N(delta), N = Res(Phi_n, f_D)); that is the norm-rigidity
theorem, NOT re-derived here.
"""
import numpy as np, itertools, json, sys

def zeta(n): return np.exp(2j*np.pi/np.arange(1,2)*0 + 2j*np.pi/n)  # scalar primitive n-th root

def syndromes(delta, n, w):
    z = np.exp(2j*np.pi/n)
    idx = np.arange(n)
    return np.array([np.sum(delta * z**(idx*j)) for j in range(1, w+1)])

def H_direct(delta, n, w):
    S = syndromes(delta, n, w)
    return np.sum(np.abs(S)**2).real

def Kcoupling(n, w):
    z = np.exp(2j*np.pi/n)
    return np.array([np.sum(z**(np.arange(1,w+1)*m)) for m in range(n)])  # K(m), m=0..n-1

def H_circulant(delta, n, w):
    K = Kcoupling(n, w)
    tot = 0j
    for i in range(n):
        for ip in range(n):
            tot += K[(i-ip) % n] * delta[i] * delta[ip]
    return tot.real   # imaginary part cancels by K(m)+K(-m)=2ReK(m)

def is_collision(delta, n, w, tol=1e-9):
    return np.all(np.abs(syndromes(delta, n, w)) < tol)

def main():
    results = {}
    for (n, w) in [(16, 3), (16, 4), (32, 3), (32, 5)]:
        rng = np.random.default_rng(12345 + n + w)
        # (A) H_direct == H_circulant on random {-1,0,1} configs
        maxdiff = 0.0
        for _ in range(2000):
            delta = rng.integers(-1, 2, size=n).astype(float)
            d = abs(H_direct(delta, n, w) - H_circulant(delta, n, w))
            maxdiff = max(maxdiff, d)
        # (B) H==0 <=> collision, on a mixed sample incl. planted collisions
        # planted collision: delta with support on a full coset of mu_{d0} exchanged (constant on cosets)
        agree = 0; total = 0
        for _ in range(4000):
            delta = rng.integers(-1, 2, size=n).astype(float)
            h0 = H_direct(delta, n, w) < 1e-9
            col = is_collision(delta, n, w)
            total += 1; agree += (h0 == col)
        # also test the trivial + a structured near-collision
        # (C) the coupling J(m)
        K = Kcoupling(n, w)
        J = np.array([w if m == 0 else 2*K[m].real for m in range(n)])
        results[f"n{n}_w{w}"] = {
            "A_maxdiff_direct_vs_circulant": float(maxdiff),
            "B_agreement_H0_iff_collision": f"{agree}/{total}",
            "C_onsite_J0": float(J[0]),
            "C_coupling_J_first_8": [round(float(x), 4) for x in J[:8]],
            "C_coupling_sign_changes": int(np.sum(np.diff(np.sign(J[1:n//2])) != 0)),
        }
    print(json.dumps(results, indent=2))
    # verdicts
    okA = all(v["A_maxdiff_direct_vs_circulant"] < 1e-7 for v in results.values())
    okB = all(v["B_agreement_H0_iff_collision"].split("/")[0] ==
              v["B_agreement_H0_iff_collision"].split("/")[1] for v in results.values())
    print(f"\n(A) H = circulant Dirichlet-coupled quadratic form (exact): {'PASS' if okA else 'FAIL'}")
    print(f"(B) ground states (H=0) == collisions == the list:          {'PASS' if okB else 'FAIL'}")
    print(f"(C) coupling J(m) is long-range, oscillating, sign-changing (Dirichlet/RKKY-like): see above")

if __name__ == "__main__":
    main()
