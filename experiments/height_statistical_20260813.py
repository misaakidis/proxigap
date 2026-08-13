#!/usr/bin/env python3
r"""THE MISSING MECHANISM, INSTANTIATED: the height bound used STATISTICALLY.

DIAGNOSIS.  Every mechanism the program owns is one of two kinds:
  (a) POINTWISE obstructions (Theorems B, S, U'', V, W, dyadic rigidity): a
      single solution must have property X.  These can only ever yield the
      count 0 -- they say "impossible", never "rare".
  (b) ANNEALED estimates (Fourier/BGK): the average is right, with an additive
      error floor that exceeds the crystal count inside the strip.
The strip is exactly where the truth is STRICTLY BETWEEN 0 and annealed
(crystal-many, 2^127, with annealed ~ 0).  So neither kind can reach it.  The
missing bridge is a mechanism that converts a pointwise obstruction into a
COUNT: not "no solution has property X" but "few subsets have property X".

THE INSTANCE.  Theorem B: p^h | Res(P_A, x^n - 1) and |Res| <= s^{n/2}, so a
solution needs |Res| >= p^h.  Used pointwise this gives emptiness for
delta <= delta_B.  Used statistically it gives a COUNT everywhere:

    #solutions  <=  #{A : |Res(P_A, x^n-1)| >= p^h}  =  C(n,j) * P(flat enough)

because |Res| = prod_zeta |P_A(zeta)| is large only when the Fourier profile of A
is atypically FLAT, and flatness is exponentially rare (Littlewood territory).

TWO SHARPENINGS COMPUTED HERE.

(1) SEPARATE THE TRIVIAL CHARACTER.  Parseval says sum_zeta |P_A(zeta)|^2 = n*j.
    The old AM-GM spends that budget over all n characters, giving |Res| <=
    j^{n/2}.  But |P_A(1)|^2 = j^2 is DETERMINISTIC and eats j/n ~ 54% of the
    budget.  The remaining n-1 characters share only j(n-j), so
        |Res|  <=  j * sigma^{(n-1)/2},     sigma := j(n-j)/n,
    which is strictly sharper and moves delta_B up.

(2) THE LARGE-DEVIATION COUNT.  Model the nontrivial profile as |P_A(zeta)|^2 =
    sigma * E_zeta with E ~ Exp(1) conditioned on the Parseval constraint
    mean(E) = 1 (the Dirichlet ensemble; its flat point E == 1 reproduces
    exactly the AM-GM extremal, and its mean of log E is -gamma, reproducing the
    typical resultant).  Then with x := mean(log E),
        log2|Res| ~ log2 j + ((n-1)/2)(log2 sigma + x/ln 2),
    and Cramer for the pair (log E, E) gives the rate
        I(x) = sup_theta [ theta*x - theta - lgamma(1+theta) + (1+theta)ln(1+theta) ],
    so   #solutions <= C(n,j) * exp(-n I(x_req)),   x_req = ln2*(2hb/n - log2 sigma).
    Requiring that to fall under the budget 2^{b-128} defines a THIRD threshold
    delta_LD.

STATUS.  (1) is a theorem (Parseval + AM-GM on n-1 terms).  (2) is a heuristic
LDP: the marginals and the Parseval constraint are right, but independence
across characters is not exact, so the rate constant needs proof.  Both are
reported separately, and the point of the round is the MECHANISM, not the
numbers.
"""
import math


def digamma(x):
    r = 0.0
    while x < 6:
        r -= 1 / x
        x += 1
    f = 1 / (x * x)
    return (r + math.log(x) - 0.5 / x
            + f * (-1 / 12 + f * (1 / 120 + f * (-1 / 252 + f * (1 / 240 + f * (-1 / 132))))))


def theta_of_x(x):
    """Solve psi(1+theta) - ln(1+theta) = x  (LHS is negative, increasing to 0)."""
    lo, hi = -1 + 1e-12, 1.0
    while digamma(1 + hi) - math.log(1 + hi) < x:
        hi *= 2
        if hi > 1e12:
            return hi
    for _ in range(200):
        mid = (lo + hi) / 2
        if digamma(1 + mid) - math.log(1 + mid) < x:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


GAMMA = 0.5772156649015329


def rate(x):
    """UPPER-tail rate for mean(log E) = x (E ~ Exp(1), conditioned on mean(E) = 1).

    The Cramer rate is two-sided: it vanishes at the typical x = -gamma and grows
    in BOTH directions.  We need P(profile at least as FLAT as x), so only the
    upper tail x > -gamma gives a saving; for x <= -gamma typical subsets already
    qualify and the probability is ~1.  (An earlier version applied the two-sided
    rate everywhere and reported bounds like 2^(-1.7e6) solutions -- nonsense on
    its face, and the resulting delta_LD was spurious.)
    """
    if x >= 0:
        return float("inf")        # mean log E <= 0 when mean E = 1: impossible
    if x <= -GAMMA:
        return 0.0                 # typical already qualifies: no saving
    th = theta_of_x(x)
    return th * x - th - math.lgamma(1 + th) + (1 + th) * math.log(1 + th)


def H2(u):
    if u <= 0 or u >= 1:
        return 0.0
    return -u * math.log2(u) - (1 - u) * math.log2(1 - u)


def rE(rho, b):
    lo, hi = 0.0, 1.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if H2(mid) < b * (1 - rho - mid):
            lo = mid
        else:
            hi = mid
    return lo


def main():
    n, b, budget = 2 ** 20, 255, 127.0
    ln2 = math.log(2)
    print("=" * 104)
    print(f"HEIGHT USED STATISTICALLY  (n = 2^20, b = {b}, budget 2^{budget:.0f})")
    print("=" * 104)
    print("  delta_B   : old pointwise height flank, |Res| <= s^{n/2}, s = min(j, n-j)")
    print("  delta_B'  : sharpened -- separate the deterministic character,"
          " |Res| <= j*sigma^{(n-1)/2}")
    print("  delta_LD  : large-deviation count  C(n,j)*exp(-n I(x_req)) <= 2^127")
    print("  r_E       : the gas flank\n")
    print(f"  {'rho':>7} {'delta_B':>9} {'delta_B prime':>10} {'delta_LD':>9}"
          f" {'delta_typ':>10} {'r_E':>9} {'old strip':>10} {'new strip':>10} {'closed':>7}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        # old delta_B: h*b = (n/2) log2 min(j, n-j)
        d = 1 - rho - 0.04
        for _ in range(400):
            d = 1 - rho - math.log2(n * min(d, 1 - d)) / (2 * b)
        dB = d

        def sigma_bits(dd):
            return math.log2(dd * (1 - dd) * n)

        # delta_B': (n/2) log2 sigma  vs  h*b   [+ the log2 j term, negligible]
        lo, hi = 0.0, 1 - rho
        for _ in range(300):
            mid = (lo + hi) / 2
            if 0.5 * sigma_bits(mid) < (1 - rho - mid) * b:
                lo = mid            # bound still bites -> empty
            else:
                hi = mid
        dBp = lo

        # delta_LD: n*H2(delta) - n*I(x_req)/ln2 <= budget
        def slack(dd):
            x_req = ln2 * (2 * (1 - rho - dd) * b - sigma_bits(dd))
            return n * H2(dd) - n * rate(x_req) / ln2 - budget

        lo, hi = dBp, 1 - rho
        for _ in range(300):
            mid = (lo + hi) / 2
            if slack(mid) < 0:
                lo = mid            # counting bound still under budget
            else:
                hi = mid
        dLD = lo
        # delta_typ: where the requirement equals the TYPICAL flatness -gamma
        lo2, hi2 = 0.0, 1 - rho
        for _ in range(300):
            mid = (lo2 + hi2) / 2
            xr = ln2 * (2 * (1 - rho - mid) * b - sigma_bits(mid))
            if xr > -GAMMA:
                lo2 = mid
            else:
                hi2 = mid
        dtyp = lo2
        re = rE(rho, b)
        old, new = re - dB, re - dLD
        print(f"  {rho:>7.4f} {dB:>9.5f} {dBp:>10.5f} {dLD:>9.5f}"
              f" {dtyp:>10.5f} {re:>9.5f} {old:>10.5f} {new:>10.5f} {1 - new / old:>6.1%}")

    print("\n  The counting bound along the strip at rho = 1/2 (how the mechanism dies):")
    print(f"  {'delta':>9} {'x_req':>9} {'I(x_req)':>10} {'log2 C(n,j)':>13}"
          f" {'log2 bound':>12} {'vs budget':>10}")
    dB2 = 0.46296
    for dd in (0.46400, 0.46472, 0.46500, 0.46550, 0.46600, 0.46635, 0.46700, 0.47000,
               0.48000, 0.49608):
        x_req = ln2 * (2 * (0.5 - dd) * b - math.log2(dd * (1 - dd) * n))
        I = rate(x_req)
        lb = n * H2(dd) - n * I / ln2
        print(f"  {dd:>9.5f} {x_req:>9.4f} {I:>10.4f} {n * H2(dd):>13.4g}"
              f" {lb:>12.4g} {'UNDER' if lb <= budget else 'over':>10}")
    print("\n  x_req >= 0 is impossible (mean log E <= 0 when mean E = 1): those delta are")
    print("  EMPTY by the sharpened pointwise bound (delta <= delta_B').  As delta grows,")
    print("  x_req falls toward the typical -gamma = -0.5772; at delta_typ the requirement")
    print("  becomes typical, I = 0, and the count degrades to the trivial C(n,j).")
    print("  So the statistical height mechanism lives ONLY on (delta_B', delta_typ), and")
    print("  delta_LD is where inside that window the count first exceeds the budget.")


if __name__ == "__main__":
    main()
