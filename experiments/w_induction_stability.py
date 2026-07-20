#!/usr/bin/env python3
"""
w-induction degree stability: does the forced-factor degree stay <=2 as w grows?

The w-rung's constrained family (even layer) is
    Sol_M = {(c,c') in mu_h^kappa x mu_h^kappa : sum c_i^m = sum c'_i^m  for m in M},
  M = {1,..,floor(w/2)}   (w=2 -> {1}; w=4 -> {1,2}; w=8 -> {1,2,3,4}).
Detect each constraint m with frequency eta_m.  The constraint weight on one slot is
    e_p(sum_{m in M} eta_m c^m),   c = r(c)^2,
so the local sum, after the (free) completion c=r^2 (even in r), is
    L(eta,xi,j) = (1/2) sum_{r in mu_n} e_p( sum_m eta_m r^{2m} ) cos^j(2 pi xi r/p)
                = 2^{-(j+1)} sum_l C(j,l) W_M(eta, (j-2l) xi),
    W_M(eta,nu) = sum_{r in mu_n} e_p( sum_{m in M} eta_m r^{2m} + nu r ).
=> the core object W_M has degree  2*max(M) = w  in r.  If it stays 2, the induction
   is STABLE (OSV degree-2 closes every rung); if it grows to w, UNSTABLE.

Checks (censusA style), at small (n,p): I1 free completion, I2 the W_M expansion (so we
SEE the degree), I3 the full chain E[R_k|Sol_M] == brute force.
"""
import cmath, math, itertools
import numpy as np


def is_prime(m):
    if m < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        if m % q == 0: return m == q
    return all(m % d for d in range(2, int(m**.5)+1))


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p-1)//n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError


def ep(x, p):
    return cmath.exp(2j*math.pi*(x % p)/p)


def run(p, n, kappa, k, M):
    h = n//2
    mu_n = subgroup(n, p)
    reps = [mu_n[j] for j in range(h)]
    cs = [mu_n[(2*j) % n] for j in range(h)]
    rep_of = {cs[j]: reps[j] for j in range(h)}

    def f(xi, c):
        return math.cos(2*math.pi*((xi*rep_of[c]) % p)/p)

    def WM(eta, nu):
        # sum_{r in mu_n} e_p( sum_m eta[m] r^{2m} + nu r )
        s = 0j
        for r in mu_n:
            phase = nu*r
            for mi, m in enumerate(M):
                phase += eta[mi]*pow(r, 2*m, p)
            s += ep(phase, p)
        return s

    dM = len(M)
    print(f"--- p={p} n={n} kappa={kappa} k={k}  M={M}  (=> w={2*max(M)}, core degree {2*max(M)}) ---")

    # I1 free completion + I2 W_M expansion, over a few eta, xi
    e1 = e2 = 0.0
    etas = list(itertools.product(range(p), repeat=dM))
    for eta in etas[:min(len(etas), 40)]:
        for xi in range(min(p, 12)):
            for j in range(0, 5):
                lhs = sum(ep(sum(eta[mi]*pow(c, M[mi], p) for mi in range(dM)), p)*f(xi, c)**j
                          for c in cs)
                rhs1 = 0.5*sum(ep(sum(eta[mi]*pow(r, 2*M[mi], p) for mi in range(dM)), p)
                               * math.cos(2*math.pi*((xi*r) % p)/p)**j for r in mu_n)
                rhs2 = 2**(-(j+1))*sum(math.comb(j, l)*WM(eta, (j-2*l)*xi) for l in range(j+1))
                e1 = max(e1, abs(lhs-rhs1)); e2 = max(e2, abs(lhs-rhs2))
    print(f"  I1 free completion  max err = {e1:.2e}  {'OK' if e1<1e-9 else 'FAIL'}")
    print(f"  I2 core = W_M(eta,(j-2l)xi), deg {2*max(M)}  max err = {e2:.2e}  {'OK' if e2<1e-9 else 'FAIL'}")

    # I3 chain vs brute
    def Rk(rho):
        tot = 0
        for idx in itertools.product(range(len(rho)), repeat=2*k):
            for sg in itertools.product((1, -1), repeat=2*k):
                if sum(sg[t]*rho[idx[t]] for t in range(2*k)) % p == 0:
                    tot += 1
        return tot

    def constr(c):
        return tuple(sum(pow(x, m, p) for x in c) % p for m in M)

    brute = 0; sol = 0
    for c in itertools.product(cs, repeat=kappa):
        kc = constr(c)
        for c2 in itertools.product(cs, repeat=kappa):
            if constr(c2) != kc:
                continue
            sol += 1
            rho = [rep_of[x] for x in c]+[rep_of[x] for x in c2]
            brute += Rk(rho)

    def A(xi, c):
        return sum(f(xi, x) for x in c)

    def Phi(j, eta, xi):
        return sum(ep(sum(eta[mi]*sum(pow(x, M[mi], p) for x in c) for mi in range(dM)), p)*A(xi, c)**j
                   for c in itertools.product(cs, repeat=kappa))

    chain = 0j
    for xi in range(p):
        for eta in itertools.product(range(p), repeat=dM):
            for j in range(2*k+1):
                chain += math.comb(2*k, j)*Phi(j, eta, xi)*Phi(2*k-j, tuple((-e) % p for e in eta), xi)
    chain *= (4**k)/(p**(dM+1))
    ok = abs(chain.real - brute) < 1e-5 and abs(chain.imag) < 1e-5
    print(f"  I3 chain: brute={brute}  chain={chain.real:.4f} (im {chain.imag:+.1e})  |Sol|={sol}  "
          f"{'OK' if ok else 'FAIL'}")
    return 2*max(M)


def main():
    print("="*90)
    print("DEGREE STABILITY of the fixed-n w-induction")
    print("="*90)
    # w=2 rung (single constraint) -- reproduces censusA (degree 2)
    run(41, 8, 2, 1, [1])
    # w=4 rung (two constraints) -- the first untested step
    run(17, 8, 3, 1, [1, 2])
    run(41, 8, 2, 1, [1, 2])
    # w=8 rung local-sum identity (degree 8) -- chain skipped (p^5), verify I1/I2 only via a light call
    print("--- w=8 rung: verify only the core-object degree (I1/I2), chain too big ---")
    run_lite(17, 8, [1, 2, 3, 4])


def run_lite(p, n, M):
    """Just I1/I2: confirm the core object is W_M of degree 2*max(M)."""
    h = n//2
    mu_n = subgroup(n, p)
    cs = [mu_n[(2*j) % n] for j in range(h)]
    reps = [mu_n[j] for j in range(h)]
    rep_of = {cs[j]: reps[j] for j in range(h)}
    dM = len(M)

    def f(xi, c):
        return math.cos(2*math.pi*((xi*rep_of[c]) % p)/p)

    def WM(eta, nu):
        s = 0j
        for r in mu_n:
            ph = nu*r
            for mi, m in enumerate(M):
                ph += eta[mi]*pow(r, 2*m, p)
            s += ep(ph, p)
        return s
    e2 = 0.0
    import random
    rng = random.Random(0)
    for _ in range(30):
        eta = tuple(rng.randrange(p) for _ in range(dM))
        for xi in range(6):
            for j in range(0, 4):
                lhs = sum(ep(sum(eta[mi]*pow(c, M[mi], p) for mi in range(dM)), p)*f(xi, c)**j for c in cs)
                rhs = 2**(-(j+1))*sum(math.comb(j, l)*WM(eta, (j-2*l)*xi) for l in range(j+1))
                e2 = max(e2, abs(lhs-rhs))
    print(f"    M={M} w={2*max(M)}: I2 core=W_M degree {2*max(M)}  max err={e2:.2e}  "
          f"{'OK' if e2<1e-9 else 'FAIL'}")


if __name__ == "__main__":
    main()
