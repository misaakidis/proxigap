#!/usr/bin/env python3
"""How much does the coupling facet actually buy?  (G-TERWILLIGER)

The base-pointed frame of `Proxigap/Domain/Terwilliger.lean` asks for a facet
coupling different spheres of the profile `a_i = #{c in Lambda : d(f,c) = i}`.
The natural one is the SECOND MOMENT of the covering multiplicity

        N(x) = #{c in Lambda : c(x) = f(x)} ,

because it sees `S = sum_i a_i (n-i) = sum_x N(x)` -- which weights each sphere
by its own radius -- and not just `L = sum_i a_i`.  Double counting gives

        sum_x N(x)^2  =  sum_{c,c'} |A_c cap A_c'|  <=  S + L(L-1)(k-1) ,

and any lower bound on `sum_x N(x)^2` in terms of `S` closes the loop:

  (J)  Cauchy-Schwarz      sum_x N(x)^2 >= S^2/n            -> the Johnson bound
  (I)  integrality         sum_x N(x)^2 >= (2q+1)S - n q(q+1),  q = floor(S/n)

(I) is strictly stronger whenever n does not divide S, since
(2q+1)S - n q(q+1) - S^2/n = r(1 - r/n) with r = S - qn.  It is the
Johnson-Schoenheim FLOOR mechanism, and it is arithmetic rather than metric --
exactly what JOHNSON.THREE.CONSTRAINTS says an improvement has to be.

This script measures whether it moves the answer.  Exact integer arithmetic
throughout: the effect we are chasing is O(1) against L ~ 2^128 and floats
cannot see it.

Run: python3 experiments/coupling_facet_gain.py
"""

EPS_F = 1 << 128           # eps* |F| = 2^-128 * 2^256
RHO_NUM, RHO_DEN = 1, 2    # rate rho = k/n


def johnson_max_L(n, k, e):
    """Largest L allowed by  S^2 <= n(S + L(L-1)(k-1))  at the collapsed
    profile S = L(n-e).  Rearranges to a linear condition on L:

        L[(n-e)^2 - n(k-1)]  <=  n(n-e) - n(k-1) .

    Returns None when the bracket is <= 0 (the method is dead at or above the
    Johnson radius) -- there the constraint bounds nothing.
    """
    m = n - e
    denom = m * m - n * (k - 1)
    if denom <= 0:
        return None
    return (n * m - n * (k - 1)) // denom


def integral_feasible(n, k, e, L):
    """Is L consistent with the INTEGRAL second-moment constraint

        2qS - n q(q+1)  <=  L(L-1)(k-1),     S = L(n-e),  q = S // n ?

    The collapsed profile S = L(n-e) minimises the left side (S is minimal
    there and the left side is increasing in S), so it is the adversary's
    optimum and the right test for a worst-case bound.
    """
    S = L * (n - e)
    q = S // n
    return 2 * q * S - n * q * (q + 1) <= L * (L - 1) * (k - 1)


def integral_max_L(n, k, e):
    """Largest L passing `integral_feasible`, by doubling then bisection.
    Feasibility is monotone in L in the regime of interest (below the Johnson
    radius); we verify monotonicity at the returned point."""
    if not integral_feasible(n, k, e, 1):
        return 0
    lo = 1
    hi = 2
    cap = 1 << 300
    while integral_feasible(n, k, e, hi):
        hi *= 2
        if hi > cap:
            return None          # unbounded: at or above the Johnson radius
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if integral_feasible(n, k, e, mid):
            lo = mid
        else:
            hi = mid
    return lo


def certified_radius(n, k, bound_fn):
    """Largest distance e whose bound certifies |Lambda| <= eps*|F|."""
    best = -1
    lo, hi = 0, n
    # the bound is increasing in e, so bisect on the predicate "still certified"
    while lo <= hi:
        mid = (lo + hi) // 2
        b = bound_fn(n, k, mid)
        ok = (b is not None) and (b <= EPS_F)
        if ok:
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return best


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    print("rho = 1/2,  eps*|F| = 2^128,  collapsed (worst-case) profile")
    print()
    hdr = f"{'n':>10} {'e_John':>10} {'e_integ':>10} {'gain':>6}   {'L_John(e*)':>14} {'L_integ(e*)':>14} {'ΔL':>6}"
    print(hdr)
    print("-" * len(hdr))

    for lg in range(4, 21):
        n = 1 << lg
        k = n * RHO_NUM // RHO_DEN
        if k < 2:
            continue
        eJ = certified_radius(n, k, johnson_max_L)
        eI = certified_radius(n, k, integral_max_L)
        # at the Johnson-certified radius, compare the two bounds directly
        LJ = johnson_max_L(n, k, eJ) if eJ >= 0 else None
        LI = integral_max_L(n, k, eJ) if eJ >= 0 else None
        dL = (LJ - LI) if (LJ is not None and LI is not None) else None
        print(f"{n:>10} {eJ:>10} {eI:>10} {eI - eJ:>6}   "
              f"{LJ if LJ is not None else '-':>14} "
              f"{LI if LI is not None else '-':>14} "
              f"{dL if dL is not None else '-':>6}")

    print()
    print("READING THE TABLE")
    print("  e_John / e_integ : largest distance whose bound certifies 2^128.")
    print("  gain             : grid steps bought by integrality.")
    print("  ΔL               : how many codewords the floor removes, at the")
    print("                     Johnson-certified radius.")
    print()
    print("The floor gain in sum_x N(x)^2 is r(1 - r/n) <= n/4.  Near the")
    print("Johnson radius the certified L is ~2^128, so an O(n) gain in a")
    print("quantity of size ~L^2 n moves L by O(1/(L(mu^2-K))) = O(1).  The")
    print("facet is real and strictly stronger than Johnson; the question this")
    print("table answers is whether 'strictly stronger' is worth anything at")
    print("the prize parameters.")


if __name__ == "__main__":
    main()
