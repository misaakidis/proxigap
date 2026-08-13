#!/usr/bin/env python3
r"""ATTACK ON THE ARITHMETIC TRANSVERSALITY PRINCIPLE -- the provability phase map and
the measured Fourier floor.

The principle (CLASSIFICATION note section 3): away from the common ramification at 2, the
multiplicative structure (mu_n) and additive/polynomial structure of F_p meet generically --
pointwise, at every split place.  Two proof mechanisms exist:

  HEIGHT (Theorem B'):  p^h | Res(P_A, x^n - 1) and |Res| <= s^{n/2}: bites iff
      h * b > (n/2) log2 min(j, n-j).      Multiplicative, exact, RANGE-LIMITED.
  FOURIER (BGK-type):  N(j,v) = C(n,j)/p^h + Err,  |Err| <= p^{-h} sum_{t != 0} |S_j(t)|,
      S_j(t) = [x^j] prod_{a in mu_n} (1 + x e_p(f_t(a))).  With subgroup cancellation
      |sum_a e_p(f_t(a))| <= n^{1-d} off crystal directions (Bourgain-Mordell regime,
      n = p^eps with eps ~ 0.08 at the prize), the saddle/Erdos-Turan route gives
      |S_j(t)| <= C(n,j) * exp(-c n^d polylog) ... i.e. an ADDITIVE ERROR FLOOR of order
      C(n,j) exp(-n^{1-o(1)})-ish; in the best imaginable case exp(O(n^{1-d})).
      Additive, RANGE-COMPLETE, but the floor cannot go below exp(n^{1-d}).

THE DICHOTOMY.  The prize budget is 2^{b-128} ~ exp(88).  Fourier error floor exp(n^{1-d})
>> exp(88) for any d < 1: Fourier can prove transversality only where the MAIN TERM exceeds
its floor -- i.e. delta > r_E + Theta~(n^{-d}) (the gas phase).  Height proves it for
delta <= 1 - rho - log2(delta n)/(2b) (deep crystal phase).  THE OPEN WINDOW IS EXACTLY THE
STRIP BETWEEN THEM, and this script computes it per rate, plus a small-scale measurement of
the Fourier decomposition (n = 32, h = 1) to validate the mechanism and exhibit the floor.
"""
import cmath
import itertools
import math
from math import comb, log2


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def rE(rho, b):
    lo, hi = 0.0, 1.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if H2(mid) < b * (1 - rho - mid):
            lo = mid
        else:
            hi = mid
    return lo


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def main():
    n, b = 2 ** 20, 255
    print("=" * 100)
    print("(1) THE PROVABILITY PHASE MAP OF TRANSVERSALITY AT THE PRIZE (n = 2^20, b = 255)")
    print("=" * 100)
    print("  HEIGHT zone: delta <= delta_B = 1 - rho - log2(n*min(delta,1-delta))/(2b)")
    print("  FOURIER zone: delta >= r_E (+ Theta~(n^-d), BGK constants ineffective)")
    print("  OPEN WINDOW: (delta_B, r_E) -- where neither mechanism can reach the budget exp(88).\n")
    print(f"  {'rho':>7} {'delta_B (height)':>17} {'r_E (Fourier)':>14} {'window width':>13}"
          f" {'in grid steps':>14} {'h at delta_B':>13} {'h at r_E':>10}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        d = 1 - rho - 0.04
        for _ in range(300):
            d = 1 - rho - log2(n * min(d, 1 - d)) / (2 * b)
        re = rE(rho, b)
        print(f"  {rho:>7.4f} {d:>17.5f} {re:>14.5f} {re - d:>13.5f} {round((re-d)*n):>14}"
              f" {round(n*(1-rho-d)):>13} {round(n*(1-rho-re)):>10}")
    print("\n  The budget comparison: Fourier floor >= exp(c n^{1-d}) with n^{1-d} >= ~5e5^{0.9}")
    print("  ~ 2^17 nats even at d = 0.1, versus budget 2^{b-128} = exp(88).  4+ orders of")
    print("  magnitude in the exponent: no BGK-type cancellation short of d -> 1 closes it.")
    print("  Height's bite is SCALE-INVARIANT under the fold (h*b vs (n/2)log s both halve),")
    print("  so descent alone cannot move delta_B either.")

    print("\n" + "=" * 100)
    print("(2) MEASURED FOURIER DECOMPOSITION, n = 32, h = 1, j = 8")
    print("=" * 100)
    print("  N(j,0) = (1/p) sum_t S_j(t);  S_j(0) = C(n,j) (main term).")
    print("  Measures: exact N (census), main/p, the error bound (1/p) sum_{t!=0} |S_j(t)|,")
    print("  the max |S_j(t)| over t != 0, and whether the argmax t is crystal (t*a^2-type\n"
          "  directions have |sum_a e_p(ta)| with no cancellation).\n")
    n32, j = 32, 8
    print(f"  {'p':>7} {'N exact':>9} {'C(n,j)/p':>10} {'err bound':>11} {'max|S|,t!=0':>12}"
          f" {'C(n,j)':>9} {'floor ratio':>12}")
    for p in (97, 193, 353, 641, 1153, 12289):
        if (p - 1) % n32:
            continue
        w = pow(primitive_root(p), (p - 1) // n32, p)
        dom = [pow(w, a, p) for a in range(n32)]
        # exact census
        N = 0
        for A in itertools.combinations(range(n32), j):
            if sum(dom[a] for a in A) % p == 0:
                N += 1
        # Fourier terms
        z = [cmath.exp(2j * cmath.pi * k / p) for k in range(p)]
        tot_err = 0.0
        mx, mxt = 0.0, None
        for t in range(1, p):
            # S_j(t) = [x^j] prod_a (1 + x z^{t*dom[a] mod p})   via DP
            coef = [complex(1)] + [complex(0)] * j
            for a in range(n32):
                za = z[(t * dom[a]) % p]
                for i in range(min(j, a + 1), 0, -1):
                    coef[i] += coef[i - 1] * za
            S = abs(coef[j])
            tot_err += S
            if S > mx:
                mx, mxt = S, t
        main = comb(n32, j) / p
        print(f"  {p:>7} {N:>9} {main:>10.2f} {tot_err/p:>11.2f} {mx:>12.2f}"
              f" {comb(n32, j):>9} {mx/comb(n32, j):>12.6f}")
    print("\n  READING (corrected after the run -- the pre-registered text guessed the bound")
    print("  was loose; the data says otherwise): the error bound (1/p)sum|S| is NEARLY TIGHT")
    print("  at every p (within a few % of the true N - main).  The floor max|S| grows from")
    print("  ~200 to ~190000 (1.8% of C(n,j)) as p grows while the main term collapses --")
    print("  by p = 12289 the 'error' EXCEEDS the main term and is in fact mostly the crystal")
    print("  arriving through the crystal-direction t's.  The Fourier mechanism is exact as an")
    print("  identity, sharp as a bound, and structurally floored: it cannot see below the")
    print("  crystal directions' mass.  This is the additive floor of (1), measured at n = 32.")


if __name__ == "__main__":
    main()
