#!/usr/bin/env python3
"""Round 13 -- SELF-REVIEW of round 12, and the redirect that rescues it.

Reviewing my own sec 15 I find THREE overclaims, one of them serious.

OVERCLAIM A (conflation).  I wrote that the completion identity "dodges the
coset-completion circularity that blocked the corpus three times".  FALSE.
The corpus's wall (handoff sec 10(a)) is about summing over the TWIST family --
"sum over twists = the subgroup indicator", a MULTIPLICATIVE-character sum.
My identity completes a half-sum over REPRESENTATIVES in the ADDITIVE variable.
Different objects.  The identity is a real but minor technical convenience; it
does not breach the known wall.

OVERCLAIM B (unsupported scope).  "First place in the corpus where boundary
shape is not marginal" -- a claim about the whole corpus I never checked, and
false in substance once C is fixed.

OVERCLAIM C (SERIOUS -- the result was contingent, and I stated it as cleared).
I wrote "the sqrt(p) wall is CLEARED, with margin improving with n", on the
strength of measured c = max_u |W_u|/sqrt(p) in [0.26, 0.71].  But:
  - the PROVED bound on |W_u| = |Re sum_{a in mu_n} e_p(v a)| is ~ sqrt p by
    Weil (Gauss-period / Heath-Brown-Konyagin territory), and the TRIVIAL bound
    is n.  At BOUNDARY SHAPE n ~ sqrt p these coincide;
  - so the proved suppression factor is (n + n)/(2n) = 1 -- NO PROVED
    SUPPRESSION AT BOUNDARY;
  - and beating sqrt p for subgroup sums with n ~ sqrt p is exactly the classical
    open problem (corpus: lit_sweep7 "HBK/Konyagin E_2 ... w=1 only",
    lit_sweep11 HBK Q. J. Math. 51 (2000)).
So round 12's headline rests on a known-hard conjecture -- precisely the
circularity the handoff warns about.  It should have been labelled contingent.

--------------------------------------------------------------------------
THE REDIRECT (and it is the program's own recurring lesson, again)
--------------------------------------------------------------------------
The suppression does NOT need max_u |W_u|.  It needs the AVERAGE over u of
(n + W_u)^kappa.  And the moments of W are EXACTLY w=1 subgroup Vinogradov
counts, which are CLOSED:

    sum_{v in F_p} | sum_{a in mu_n} e_p(v a) |^{2k}  =  p * R_k(w=1, mu_n).

(Expand and use additive orthogonality; exact, including v=0.)

So an average-based bound needs only w=1 subgroup energy -- known technology --
whereas the max-based bound needs an open Gauss-period estimate.  This is the
SAME "aggregate, not pointwise" lesson as sec 4.1 (the binom(2k,k) extremal) and
sec 12.2 (the corner tautologies).  Third appearance.

PREDICTIONS (registered before running):
V1: the moment identity sum_v |sum_a e_p(va)|^{2k} = p R_k(1,mu_n) is EXACT.
V2: the AVERAGE suppression avg_u[(n+W_u)^kappa]/(2n)^kappa is far below the
    MAX-based ((n+max W)/(2n))^kappa, and stays small at boundary shape.
    Predict avg-based <= 2^{-kappa} * (small factor), i.e. essentially the clean
    2^{-kappa}, while the max-based is the marginal ((1+c)/2)^kappa.
    FALSIFIED IF the average-based factor is comparable to the max-based one
    (then the redirect buys nothing and round 12's contingency stands).
V3: the average-based factor is DOMINATED by the u's with |W_u| small, i.e. the
    heavy tail of large W_u contributes negligibly -- report the fraction of
    avg[(n+W)^kappa] coming from the top 1% of |W_u|.
"""

import math

import numpy as np


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


def boundary_prime(n):
    p = n * n
    p += (1 - p) % n
    while not is_prime(p):
        p += n
    return p


def R_w1(mu, p, k):
    """R_k(w=1, mu_n) by direct fiber count."""
    import itertools
    from collections import Counter
    fib = Counter()
    for t in itertools.product(mu, repeat=k):
        fib[sum(t) % p] += 1
    return sum(v * v for v in fib.values())


def main():
    print("=" * 104)
    print("ROUND 13 -- self-review: the max-based bound is CONTINGENT; the")
    print("            average-based bound uses only closed w=1 technology")
    print("=" * 104)

    print("\nV1 -- moment identity  sum_v |sum_a e_p(va)|^{2k} = p * R_k(1,mu_n)")
    print(f"{'n':>4} {'p':>6} {'k':>3} {'char sum':>16} {'p*R_k':>16} {'relerr':>10}")
    v1_ok = True
    for (n, p) in ((8, 73), (16, 97), (16, 257)):
        mu = np.array(subgroup(n, p), dtype=np.int64)
        v = np.arange(p, dtype=np.int64)
        ph = (v[:, None] * mu[None, :]) % p
        Z = np.exp(2j * np.pi * ph / p).sum(axis=1)
        A2 = np.abs(Z) ** 2
        for k in (2, 3):
            lhs = float((A2 ** k).sum())
            rhs = p * R_w1(list(mu), p, k)
            rel = abs(lhs - rhs) / rhs
            v1_ok &= (rel < 1e-9)
            print(f"{n:>4} {p:>6} {k:>3} {lhs:>16.4f} {rhs:>16d} {rel:>10.2e}")
    print(f"V1: {'CONFIRMED' if v1_ok else 'REFUTED'}")

    print()
    print("V2/V3 -- average vs max suppression, at BOUNDARY shape")
    print(f"{'n':>5} {'p':>7} {'k':>3} {'max-based':>11} {'avg-based':>11} "
          f"{'clean 2^-k':>11} {'avg/clean':>10} {'top1% share':>12}")
    for n in (8, 16, 32, 64, 128):
        p = boundary_prime(n)
        if p > 40000:
            continue
        mu = np.array(subgroup(n, p), dtype=np.int64)
        us = np.arange(1, p, dtype=np.int64)
        ph = (2 * us[:, None] * mu[None, :]) % p
        W = np.cos(2 * np.pi * ph / p).sum(axis=1)
        mxW = float(np.abs(W).max())
        for k in (3, 5, 8):
            max_based = ((n + mxW) / (2 * n)) ** k
            terms = ((n + W) / (2 * n)) ** k
            avg_based = float(terms.mean())
            clean = 2.0 ** (-k)
            idx = np.argsort(np.abs(W))[::-1]
            top = idx[: max(1, len(idx) // 100)]
            share = float(terms[top].sum() / terms.sum())
            print(f"{n:>5} {p:>7} {k:>3} {max_based:>11.3e} {avg_based:>11.3e} "
                  f"{clean:>11.3e} {avg_based/clean:>10.4f} {share:>12.4f}")

    print()
    print("=" * 104)
    print("VERDICT")
    print("=" * 104)
    print("V2: compare the avg-based column to clean 2^-k.  If avg/clean is O(1)")
    print("    and flat in n, the AVERAGE suppression is essentially the clean")
    print("    2^{-kappa} with NO dependence on an unproved Gauss-period bound,")
    print("    and round 12's contingency is removed for the averaged form.")
    print("V3: top1% share -- if small, the heavy tail of |W_u| is irrelevant,")
    print("    which is exactly why the average survives where the max does not.")


if __name__ == "__main__":
    main()
