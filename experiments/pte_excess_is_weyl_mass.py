#!/usr/bin/env python3
"""The PTE excess over the chance null is EXACTLY the non-trivial Weyl mass.  Derived, then verified.

WHY THIS EXISTS.  The 14-prime sweep refuted the chance null for the non-block PTE family
(8/14 primes against E = 1.34).  Before inventing an arithmetic condition on p to explain it, ask
the prior question a physicist would ask: *is the null itself right?*  It is not, and the correction
is an exact identity, not an estimate.

THE DERIVATION.
  Fix n, w, a.  For xi in F_p^w put  Q_xi(x) = sum_{r=1..w} xi_r x^r   and   eps_xi(x) = e_p(Q_xi(x))
  for x in mu_n, and let  E_a(xi) := e_a( eps_xi(x) : x in mu_n )  be the a-th elementary symmetric
  function of those n unit complex numbers.  Then

     sum_{|A|=a} e_p( sum_r xi_r p_r(A) )  =  sum_{|A|=a} prod_{x in A} eps_xi(x)  =  E_a(xi),

  so orthogonality over xi gives, with R_a := #{ORDERED pairs (A,B) of a-subsets of mu_n with
  p_r(A) = p_r(B) for r = 1..w},

     (1)      R_a  =  p^{-w}  sum_{xi in F_p^w}  |E_a(xi)|^2          [EXACT]

  Split off xi = 0, where every eps is 1 and E_a(0) = C(n,a):

     (2)      R_a  =  C(n,a)^2 / p^w   +   p^{-w} sum_{xi != 0} |E_a(xi)|^2 .
                      \___________/         \_____________________________/
                       the chance null            a sum of NONNEGATIVE terms

  Two consequences, both structural and neither guessed:

  (a) THE CHANCE NULL IS A STRICT LOWER BOUND.  R_a >= C(n,a)^2/p^w always, with equality only if
      E_a vanishes identically off zero.  So an observed EXCESS of PTE solutions over the random-
      syndrome count is not evidence of a construction -- it is forced.  Every "surprising" excess
      in this corpus's PTE census has to be measured against (2), not against C(n,a)^2/p^w.

  (b) THE EXCESS IS A WEYL FUNCTIONAL.  Newton's identities give a E_a = sum_{j=1..a} (-1)^{j-1}
      E_{a-j} p_j, and the power sums are p_j(xi) = sum_x eps_xi(x)^j = sum_x e_p(Q_{j xi}(x))
      = P(j xi), where P is the SAME Weyl sum over mu_n whose large values Lambda_max / R_3 /
      Conj:SA are about.  So E_a(xi) is an explicit polynomial in P(xi), P(2xi), ..., P(a xi) --
      the Weyl sums along the line through xi.  The PTE side-quest and the main object are one
      object: the PTE excess MEASURES the non-randomness of P.

WHAT THIS SCRIPT DOES.
  A. Verifies (1) exactly, two independent routes (subset enumeration vs the xi-sum).
  B. Verifies the Newton route: E_a rebuilt from P(xi), P(2xi), ..., P(a xi) alone.
  C. Splits (2) into null + excess and compares both to the true count.
  D. THE DECISIVE SCALING.  At fixed (n,w,a), does the RELATIVE excess (R_a - null)/null decay as
     p -> infinity, or tend to a positive constant?  A constant means the observed "conditional
     family" needs no arithmetic condition at all -- it is a structural constant-factor excess.
     Decay means the non-decaying 8/14 at n=32 is genuinely something else.

Usage:
    python3 experiments/pte_excess_is_weyl_mass.py
    python3 experiments/pte_excess_is_weyl_mass.py --n 16 --w 2 --a 5 --nprimes 12
"""

import argparse
import itertools
import math
import sys

import numpy as np


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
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
    raise RuntimeError(p)


def mu(p, n):
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    return np.array([pow(h, t, p) for t in range(n)], dtype=np.int64)


def true_counts(p, n, w, a):
    """Brute force: R_a (ordered, incl. diagonal), M (unordered A != B), M_disjoint."""
    xs = mu(p, n)
    pows = np.stack([pow_mod_vec(xs, r, p) for r in range(1, w + 1)])  # w x n
    syn = {}
    for A in itertools.combinations(range(n), a):
        key = tuple(int(pows[r, list(A)].sum() % p) for r in range(w))
        syn.setdefault(key, []).append(A)
    R = sum(len(v) ** 2 for v in syn.values())
    M = sum(len(v) * (len(v) - 1) // 2 for v in syn.values())
    Md = 0
    for v in syn.values():
        if len(v) < 2:
            continue
        for i in range(len(v)):
            si = set(v[i])
            for j in range(i + 1, len(v)):
                if not (si & set(v[j])):
                    Md += 1
    return R, M, Md, len(syn)


def pow_mod_vec(xs, r, p):
    return np.array([pow(int(x), r, p) for x in xs], dtype=np.int64)


def E_a_all_xi(p, n, w, a, chunk=1 << 18):
    """sum_xi |E_a(xi)|^2 and the xi != 0 part, by direct product over x in mu_n."""
    xs = mu(p, n)
    pw = np.stack([pow_mod_vec(xs, r, p) for r in range(1, w + 1)])  # w x n
    total = 0.0
    grid = p ** w
    for start in range(0, grid, chunk):
        stop = min(grid, start + chunk)
        idx = np.arange(start, stop, dtype=np.int64)
        # decode idx -> xi in F_p^w
        xi = np.empty((w, stop - start), dtype=np.int64)
        t = idx.copy()
        for r in range(w - 1, -1, -1):
            xi[r] = t % p
            t //= p
        # Q[c, i] = sum_r xi[r,c] * x_i^r  mod p
        Q = (xi.T @ pw) % p                      # (chunk, n)
        eps = np.exp(2j * np.pi * Q / p)         # (chunk, n)
        # elementary symmetric e_a by rolling convolution, truncated at degree a
        e = np.zeros((stop - start, a + 1), dtype=np.complex128)
        e[:, 0] = 1.0
        for i in range(n):
            col = eps[:, i]
            for j in range(min(a, i + 1), 0, -1):
                e[:, j] += e[:, j - 1] * col
        total += float((np.abs(e[:, a]) ** 2).sum())
    zero = float(math.comb(n, a) ** 2)
    return total, total - zero


def newton_check(p, n, w, a, ntest=200, seed=0):
    """E_a(xi) rebuilt from P(xi), P(2xi), ..., P(a xi) via Newton.  Max abs error."""
    rng = np.random.default_rng(seed)
    xs = mu(p, n)
    pw = np.stack([pow_mod_vec(xs, r, p) for r in range(1, w + 1)])
    worst = 0.0
    for _ in range(ntest):
        xi = rng.integers(0, p, size=w)
        Q = (xi @ pw) % p
        eps = np.exp(2j * np.pi * Q / p)
        # direct e_a
        e = np.zeros(a + 1, dtype=np.complex128)
        e[0] = 1.0
        for i in range(n):
            for j in range(min(a, i + 1), 0, -1):
                e[j] += e[j - 1] * eps[i]
        direct = e[a]
        # Newton route: p_j = P(j xi) = sum_x e_p(Q_{j xi}(x))
        P = []
        for j in range(1, a + 1):
            Qj = ((j * xi) % p @ pw) % p
            P.append(np.exp(2j * np.pi * Qj / p).sum())
        en = np.zeros(a + 1, dtype=np.complex128)
        en[0] = 1.0
        for k in range(1, a + 1):
            s = sum((-1) ** (j - 1) * en[k - j] * P[j - 1] for j in range(1, k + 1))
            en[k] = s / k
        worst = max(worst, abs(direct - en[a]))
    return worst


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--w", type=int, default=2)
    ap.add_argument("--a", type=int, default=5)
    ap.add_argument("--nprimes", type=int, default=10)
    args = ap.parse_args()
    n, w, a = args.n, args.w, args.a

    print("=" * 100)
    print(f"PTE excess = Weyl mass.   n = {n}, w = {w}, a = {a}.   C(n,a) = {math.comb(n,a)}")
    print("=" * 100)

    # --- A/B on the smallest prime -------------------------------------------------
    ps = [q for q in range(n * n // 4, 40 * n * n) if isprime(q) and (q - 1) % n == 0]
    p0 = ps[0]
    print(f"\nA. Identity (1) at p = {p0}, two independent routes:")
    R, M, Md, nsyn = true_counts(p0, n, w, a)
    tot, exc = E_a_all_xi(p0, n, w, a)
    print(f"   brute force   R_a = {R}")
    print(f"   xi-sum        R_a = {tot/p0**w:.9f}")
    print(f"   agreement     |diff| = {abs(R - tot/p0**w):.3e}   ->  "
          f"{'IDENTITY VERIFIED' if abs(R - tot/p0**w) < 1e-4 * max(1,R) else 'MISMATCH'}")
    err = newton_check(p0, n, w, a)
    print(f"\nB. Newton route (E_a from P(xi),...,P(a xi) only): max abs error over 200 random xi "
          f"= {err:.3e}")

    # --- C/D scaling ---------------------------------------------------------------
    print(f"\nC/D. The scaling test.  null := C(n,a)^2 / p^w  (the chance model);  "
          f"excess := p^-w sum_{{xi != 0}} |E_a|^2.")
    print(f"{'p':>7} {'R_a (true)':>12} {'null':>12} {'excess':>12} {'excess/null':>12} "
          f"{'M (A!=B)':>10} {'M_null':>10} {'M/M_null':>9} {'M_disj':>8}")
    for p in ps[: args.nprimes]:
        R, M, Md, nsyn = true_counts(p, n, w, a)
        tot, exc = E_a_all_xi(p, n, w, a)
        null = math.comb(n, a) ** 2 / p ** w
        excess = exc / p ** w
        Mnull = (math.comb(n, a) ** 2 - math.comb(n, a)) / (2 * p ** w)
        print(f"{p:>7} {R:>12} {null:>12.4f} {excess:>12.4f} {excess/null:>12.4f} "
              f"{M:>10} {Mnull:>10.3f} {M/Mnull if Mnull else float('nan'):>9.3f} {Md:>8}")
        sys.stdout.flush()

    print("\nREAD: 'excess' is a sum of |E_a|^2 over xi != 0, hence >= 0 ALWAYS -- the chance null "
          "is a strict\nlower bound on R_a, so an observed PTE surplus is structural, not evidence "
          "of a construction.\nIf excess/null tends to a positive constant, the surplus needs no "
          "arithmetic condition on p at all.")


if __name__ == "__main__":
    main()
