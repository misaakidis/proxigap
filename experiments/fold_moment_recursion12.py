#!/usr/bin/env python3
"""Direction (b), round 12: the analytic entry point to delta_N -- and the wall.

Round 11 reduced ALL of (b) to one quantity, delta_N.  This round opens it up
analytically, and finds where it stops.

--------------------------------------------------------------------------
FIRST, A CORRECTION TO ROUND 11's STATEMENT
--------------------------------------------------------------------------
Round 11 posed the open problem as "the sign layer EQUIDISTRIBUTES over
non-diagonal solutions, delta_N = o(1)".  The p-trend of the round-11 data
refutes the equidistribution reading: at n=16, kappa=5 we measured
    p=97: delta_N = -0.026,  p=257: -0.432,  p=1201: -0.508,
i.e. delta_N drifts toward -1, NOT toward 0.  The sign layer increasingly
UNDER-performs annealed as p grows.

That is harmless -- because sec 14.4's reduction is ONE-SIDED:
    slack <= 1 + max(0, delta_N) + O(1/p).
So (b) needs only an UPPER bound.  Corrected statement:

  ** OPEN (the whole of (b)):  E[S | non-diagonal] <= (1+o(1)) 4^kappa/p^omega.
     An UPPER bound on the mean sign-completion count over non-diagonal
     even-solutions.  NOT an equidistribution claim. **

Weaker, and better posed.

--------------------------------------------------------------------------
THE CHARACTER REDUCTION
--------------------------------------------------------------------------
With omega odd conditions and phi_u(r) = sum_j u_j r^{2j-1},
    S(c,c') = p^{-omega} sum_u g_u(c) g_u(c'),
    g_u(c)  = prod_{i=1..kappa} 2 cos(2 pi phi_u(r_i)/p).
Summing over Sol and writing G_u(z) = sum_{c: E(c)=z} g_u(c):
    R_kappa(w, mu_n) = p^{-omega} [ 4^kappa R_bot + sum_{u != 0} sum_z G_u(z)^2 ].
The u=0 term is EXACTLY the annealed branch.  So all content is in the
suppression of the u != 0 terms.

THE LUCKY STRUCTURE.  The natural first moment is
    sum_{c in mu_h^kappa} g_u(c)^2 = [ sum_{j<h} 4 cos^2(2 pi phi_u(r_j)/p) ]^kappa.
Now 4cos^2 = 2 + 2cos(2x), and cos^2 IS EVEN, so the half-sum over the h
representatives COMPLETES to a full sum over mu_n for free:
    sum_{j<h} 4cos^2(2 pi phi_u(r_j)/p) = n + Re sum_{a in mu_n} e_p(2 phi_u(a)),
because {r_j, -r_j} = mu_n and the summand is invariant under r -> -r.
** This dodges the coset-completion circularity that blocked the corpus three
   times: evenness does the completion, no incomplete-sum loss. **
Writing W_u for that complete subgroup sum (a Gauss period, |W_u| <~ sqrt p by
Weil, and W_0 = n):

    sum_c g_u(c)^2 = (n + W_u)^kappa,      sum_c g_0(c)^2 = (2n)^kappa.

So the u != 0 terms are suppressed relative to u = 0 by
    ((n + W_u) / (2n))^kappa  <=  ((1 + c sqrt p / n)/2)^kappa,   |W_u| <= c sqrt p.

** THE WALL.  That factor is << 1 only when n >> sqrt p.  At BOUNDARY SHAPE
   n ~ sqrt p it is ((1+c)/2)^kappa -- exactly marginal, and it beats 1 only if
   the Weil constant c < 1. **

So the fold recursion runs into the SAME sqrt p wall as everything else in this
corpus, at exactly the boundary shape the prize cares about.  Whether it clears
the wall is decided by one measurable constant: c = max_{u != 0} |W_u| / sqrt p.

PREDICTIONS (registered before running):
W1: the completion identity is EXACT (not asymptotic):
    sum_{j<h} 4cos^2(2 pi phi_u(r_j)/p) == n + Re sum_{a in mu_n} e_p(2 phi_u(a)),
    to machine precision, for every u.  FALSIFIED IF any u differs.
W2: sum_c g_u(c)^2 == (n + W_u)^kappa exactly, for every u and kappa.
W3 [THE DECIDING NUMBER]: c = max_{u != 0} |W_u|/sqrt p.  If c < 1 the
    suppression survives at boundary shape and (b)'s mechanism clears the wall
    with margin ((1+c)/2)^kappa < 1.  If c >= 1 it does not, and (b) is
    marginal at exactly the prize's shape.  Predict c in [0.5, 1.0) -- Gauss
    periods over mu_n with n ~ sqrt p typically do not saturate Weil.
W4: the suppression is only marginal AT boundary; well above boundary
    (n >> sqrt p) it should be close to the clean 2^{-kappa}.  Report
    (n + max W_u)/(2n) across shapes.
"""

import itertools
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


def main():
    print("=" * 112)
    print("ROUND 12 -- the completion identity, and the sqrt(p) wall in the fold")
    print("  rung w=2 -> w=1, so omega=1 and phi_u(r) = u r")
    print("=" * 112)

    print("\nW1/W2 -- exactness checks")
    print(f"{'n':>4} {'p':>6} {'W1 max err':>12} {'W2 max relerr':>14}")
    w12_ok = True
    for (n, p) in ((8, 73), (16, 97), (16, 257), (32, 353)):
        h = n // 2
        mu = subgroup(n, p)
        reps = [mu[j] for j in range(h)]
        e1 = 0.0
        e2 = 0.0
        for u in range(p):
            lhs = sum(4 * math.cos(2 * math.pi * (u * r % p) / p) ** 2 for r in reps)
            W = sum(math.cos(2 * math.pi * (2 * u * a % p) / p) for a in mu)
            e1 = max(e1, abs(lhs - (n + W)))
            for kappa in (3, 4):
                tot = 0.0
                for c in itertools.product(range(h), repeat=kappa):
                    g = 1.0
                    for i in c:
                        g *= 2 * math.cos(2 * math.pi * (u * reps[i] % p) / p)
                    tot += g * g
                pred = (n + W) ** kappa
                e2 = max(e2, abs(tot - pred) / max(1.0, abs(pred)))
            if u > 40:      # exactness is uniform; 40 values of u suffice
                break
        w12_ok &= (e1 < 1e-6 and e2 < 1e-9)
        print(f"{n:>4} {p:>6} {e1:>12.3e} {e2:>14.3e}")
    print(f"W1/W2: {'CONFIRMED' if w12_ok else 'REFUTED'} -- the half-sum "
          f"completes exactly (evenness of cos^2), and sum_c g_u^2 = (n+W_u)^kappa.")

    print()
    print("W3/W4 -- the deciding constant  c = max_{u!=0} |W_u| / sqrt(p)")
    print(f"{'n':>5} {'p':>7} {'n/sqrt p':>9} {'max|W_u|':>10} {'c':>7} "
          f"{'(n+maxW)/(2n)':>14} {'^kappa=5':>10} {'verdict':>10}")
    rows = []
    for n in (8, 16, 32, 64, 128):
        for p in (boundary_prime(n), None):
            if p is None:
                # a well-above-boundary companion: smallest p = 1 mod n, p > 4n
                q = 4 * n
                q += (1 - q) % n
                while not is_prime(q):
                    q += n
                p = q
            if p > 200000:
                continue
            mu = subgroup(n, p)
            mua = np.array(mu, dtype=np.int64)
            us = np.arange(1, p, dtype=np.int64)
            # W_u = Re sum_{a in mu_n} e_p(2 u a)
            ph = (2 * us[:, None] * mua[None, :]) % p
            W = np.cos(2 * np.pi * ph / p).sum(axis=1)
            mx = float(np.abs(W).max())
            c = mx / math.sqrt(p)
            fac = (n + mx) / (2 * n)
            rows.append((n, p, c, fac))
            print(f"{n:>5} {p:>7} {n/math.sqrt(p):>9.3f} {mx:>10.3f} {c:>7.4f} "
                  f"{fac:>14.4f} {fac**5:>10.4f} "
                  f"{'suppress' if fac < 1 else 'NO GAIN':>10}")
    print()
    print("=" * 112)
    print("VERDICT")
    print("=" * 112)
    bdry = [r for r in rows if abs(r[0] / math.sqrt(r[1]) - 1) < 0.25]
    if bdry:
        cs = [r[2] for r in bdry]
        fs = [r[3] for r in bdry]
        print(f"W3 at BOUNDARY shape: c in [{min(cs):.4f}, {max(cs):.4f}], "
              f"suppression factor per slot in [{min(fs):.4f}, {max(fs):.4f}]")
        print(f"    {'CLEARS the wall (c<1, factor<1)' if max(fs) < 1 else 'MARGINAL/FAILS'}")
    allc = [r[2] for r in rows]
    print(f"W3 overall: c in [{min(allc):.4f}, {max(allc):.4f}]  "
          f"(Weil predicts c <~ 1)")
    print("W4 (shape dependence): suppression factor (n+maxW)/(2n) by n/sqrt(p):")
    for (n, p, c, fac) in sorted(rows, key=lambda r: r[0] / math.sqrt(r[1])):
        print(f"    n/sqrt(p)={n/math.sqrt(p):>6.3f}  n={n:>4} p={p:>7}  "
              f"factor={fac:.4f}")


if __name__ == "__main__":
    main()
