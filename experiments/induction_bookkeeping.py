#!/usr/bin/env python3
"""Verify the induction bookkeeping for the conditioned-R_k route.

QUESTION (conditioned_Rk_route.md sec 6.1): expanding E[R_k(rho)] over the
conditioned family, WHICH local objects appear -- are they all w <= 2 sums on
mu_n, or is something stronger needed?

THE EXPANSION (derived here, verified below).
  R_k(rho) = (4^k/p) sum_xi C_xi(rho)^{2k},   C_xi = sum_{i=1}^{2kappa} cos(2 pi xi rho_i/p).
  rho = (r(c), r(c')) splits, so C_xi = A_xi(c) + A_xi(c'), A_xi(c) = sum_i f_xi(c_i),
  f_xi(c) = cos(2 pi xi r(c)/p).  Binomially,
  C_xi^{2k} = sum_j binom(2k,j) A_xi(c)^j A_xi(c')^{2k-j}.
  Detecting sum c = sum c' with frequency eta makes the c and c' sums factor:
      sum_{Sol} A_xi(c)^j A_xi(c')^{2k-j}
        = (1/p) sum_eta Phi_j(eta,xi) Phi_{2k-j}(-eta,xi),
      Phi_j(eta,xi) = sum_{c in mu_h^kappa} e_p(eta sum c_i) A_xi(c)^j.
  Expanding A^j multinomially, Phi_j is a polynomial in the LOCAL SUM
      L(eta,xi,m) = sum_{c in mu_h} e_p(eta c) f_xi(c)^m.

THE TWO CLAIMS TO CHECK.
  (I)  FREE COMPLETION.  f_xi(c)^m = cos^m(2 pi xi r(c)/p) is EVEN in r (cos is
       even, so every power is), and e_p(eta r^2) is even in r, so the summand is
       invariant under r -> -r.  Since {reps} u {-reps} = mu_n,
           L(eta,xi,m) = (1/2) sum_{r in mu_n} e_p(eta r^2) cos^m(2 pi xi r/p).
       -- the half-sum over representatives completes for FREE, at EVERY m.
  (II) ONLY w=2 OBJECTS.  Expanding cos^m = 2^{-m} sum_l binom(m,l) e^{i(m-2l)theta},
           L(eta,xi,m) = 2^{-(m+1)} sum_l binom(m,l) W(eta, (m-2l) xi),
           W(eta,nu) := sum_{r in mu_n} e_p(eta r^2 + nu r).
       So the ONLY local object is the w=2 subgroup Weil sum on mu_n.  No
       higher-degree phase ever appears.

  If both hold, the bookkeeping answer is YES -- only w <= 2 on mu_n -- but with
  a REFINEMENT that matters: the W's appear in PRODUCTS at CORRELATED frequencies
  (same eta; nu's all integer multiples of a common xi), i.e. a sums-of-products
  object, not a plain moment sum_t |P(t)|^{2kappa}.

PREDICTIONS (registered before running):
I1: the free-completion identity (I) holds exactly, for every m tested
    (including ODD m, where the summand's evenness is not obvious).
    FALSIFIED IF any m differs.
I2: identity (II) holds exactly -- L is a binomial combination of W(eta, j*xi).
I3: the full chain reproduces sum_{Sol} R_k(rho) computed by brute force.
    THIS IS THE DECISIVE CHECK.  FALSIFIED IF they differ.
I4 [the bookkeeping verdict]: the multiset of (eta, nu) arguments appearing has
    nu ALWAYS an integer multiple j*xi with |j| <= 2k, and eta shared across the
    factors of a single term -- i.e. correlated, not free.  Report the coupling
    explicitly.
"""

import cmath
import itertools
import math
from collections import Counter


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    return all(m % d for d in range(2, int(m ** 0.5) + 1))


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


def ep(x, p):
    return cmath.exp(2j * math.pi * (x % p) / p)


def main():
    p, n, kappa, k = 41, 8, 2, 1
    h = n // 2
    mu_n = subgroup(n, p)
    reps = [mu_n[j] for j in range(h)]
    cs = [mu_n[(2 * j) % n] for j in range(h)]      # mu_h
    rep_of = {cs[j]: reps[j] for j in range(h)}

    def f(xi, c):
        return math.cos(2 * math.pi * ((xi * rep_of[c]) % p) / p)

    def W(eta, nu):
        return sum(ep(eta * pow(r, 2, p) + nu * r, p) for r in mu_n)

    print("=" * 96)
    print(f"induction bookkeeping   p={p} n={n} h={h} kappa={kappa} k={k}")
    print("=" * 96)

    # ---- I1: free completion ------------------------------------------------
    e1 = 0.0
    for eta in range(p):
        for xi in range(p):
            for m in range(0, 6):
                lhs = sum(ep(eta * c, p) * f(xi, c) ** m for c in cs)
                rhs = 0.5 * sum(ep(eta * pow(r, 2, p), p)
                                * math.cos(2 * math.pi * ((xi * r) % p) / p) ** m
                                for r in mu_n)
                e1 = max(e1, abs(lhs - rhs))
    print(f"I1 free completion (all m=0..5, all eta,xi): max err = {e1:.3e}  "
          f"{'CONFIRMED' if e1 < 1e-9 else 'REFUTED'}")

    # ---- I2: L is a binomial combination of W(eta, j*xi) --------------------
    e2 = 0.0
    for eta in range(p):
        for xi in range(p):
            for m in range(0, 6):
                lhs = sum(ep(eta * c, p) * f(xi, c) ** m for c in cs)
                rhs = 2 ** (-(m + 1)) * sum(math.comb(m, l) * W(eta, (m - 2 * l) * xi)
                                            for l in range(m + 1))
                e2 = max(e2, abs(lhs - rhs))
    print(f"I2 L = 2^-(m+1) sum_l C(m,l) W(eta,(m-2l)xi): max err = {e2:.3e}  "
          f"{'CONFIRMED' if e2 < 1e-9 else 'REFUTED'}")

    # ---- I3: full chain vs brute force -------------------------------------
    def R_k_direct(rho):
        tot = 0
        for idx in itertools.product(range(len(rho)), repeat=2 * k):
            for sg in itertools.product((1, -1), repeat=2 * k):
                if sum(sg[t] * rho[idx[t]] for t in range(2 * k)) % p == 0:
                    tot += 1
        return tot

    brute = 0
    for c in itertools.product(cs, repeat=kappa):
        for c2 in itertools.product(cs, repeat=kappa):
            if sum(c) % p != sum(c2) % p:
                continue
            rho = [rep_of[x] for x in c] + [rep_of[x] for x in c2]
            brute += R_k_direct(rho)

    def A(xi, c):
        return sum(f(xi, x) for x in c)

    def Phi(j, eta, xi):
        return sum(ep(eta * sum(c), p) * A(xi, c) ** j
                   for c in itertools.product(cs, repeat=kappa))

    chain = 0j
    for xi in range(p):
        inner = 0j
        for eta in range(p):
            for j in range(2 * k + 1):
                inner += math.comb(2 * k, j) * Phi(j, eta, xi) * Phi(2 * k - j, -eta, xi)
        chain += inner / p
    chain *= 4 ** k / p

    print(f"I3 DECISIVE: brute force = {brute}, character chain = "
          f"{chain.real:.6f} (imag {chain.imag:+.2e})")
    ok3 = abs(chain.real - brute) < 1e-6 and abs(chain.imag) < 1e-6
    print(f"   {'CONFIRMED' if ok3 else 'REFUTED'}")

    # ---- I4: the coupling ---------------------------------------------------
    print()
    print("I4 -- which (eta, nu) arguments appear, and how are they coupled?")
    print("   From I2, every local factor is W(eta, (m-2l)*xi) with 0<=l<=m<=2k.")
    print(f"   For k={k}: m ranges 0..{2*k}, so the multiplier j=m-2l lies in")
    print(f"   {{{', '.join(str(j) for j in range(-2*k, 2*k+1))}}}.")
    print("   Within ONE term of the expansion:")
    print("     * eta is SHARED by all factors (one constraint frequency),")
    print("     * every nu is an integer multiple of the SAME xi.")
    print("   => the error is a SUMS-OF-PRODUCTS object in the w=2 Weil sums")
    print("      W(eta,nu) at CORRELATED frequencies -- not a free moment")
    print("      sum_t |P(t)|^{2 kappa}.")

    print()
    print("=" * 96)
    print("VERDICT")
    print("=" * 96)
    print("Bookkeeping answer: only w=2 subgroup sums W(eta,nu) = sum_{r in mu_n}")
    print("e_p(eta r^2 + nu r) ever appear -- NO higher-degree phase, at any m,")
    print("and the half-sum over representatives completes for FREE at every m")
    print("(cos^m is even).  REFINEMENT: they occur in products at correlated")
    print("frequencies, i.e. the FKM sums-of-products shape, not a plain moment.")


if __name__ == "__main__":
    main()
