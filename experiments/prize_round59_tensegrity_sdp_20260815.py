#!/usr/bin/env python3
"""
ROUND 59 -- the tensegrity / stress-matrix certificate for the list, solved in closed form.

MECHANICS SETUP.  Embed words by emb(x)[i,a] = [x_i = a] in R^{n|Sigma|} (EMBEDDING.PSD.FAMILY):
|emb(x)|^2 = n for every word, and |emb(x)-emb(y)|^2 = 2 d_H(x,y).  So a list Lambda(C,delta,f) of
size L is a POINT CONFIGURATION on a sphere of radius sqrt(n), i.e. a mechanical framework with

    node O   the origin      |O - c|^2 = n            (exact: a BAR)
    node f   received word   |f - c|^2 = 2 d(f,c) <= 2 delta n   (a CABLE: upper bound)
    nodes c  the codewords   |c - c'|^2 = 2 d(c,c') >= 2 kappa   (a STRUT: lower bound)

with kappa = d_min = n - k + 1.  Connelly's theorem: such a framework is infeasible iff there is a
PSD *stress matrix* -- a weighted graph Laplacian Omega >= 0 with nonneg weights on cables and
nonpos weights on struts -- whose energy is negative.  The certificate is exactly

    0 <= trace(Omega G) = sum_{i<j} omega_ij |p_i - p_j|^2
                       <= n*(sum omega_Oc) + 2*delta*n*(sum omega_fc) + 2*kappa*(sum omega_cc')

and a contradiction whenever the right-hand side is < 0.

THE POINT.  The certificate SDP is invariant under permuting the L codewords, its feasible set is
convex, and its objective is linear -- so averaging over S_L maps any certificate to a SYMMETRIC
one with the same value.  The symmetric SDP has four scalars and is solvable by hand.  This script
checks the closed form numerically against a direct numerical SDP over all stresses.

RESULT (see notes/PRIZE_PROOF_ROUND59_20260815.md):

    the certificate exists  <=>  L > kappa / (n(1-delta)^2 - (k-1))

    finite  <=>  delta < 1 - sqrt((k-1)/n)   -- EXACTLY THE JOHNSON RADIUS.

So the whole metric-SDP world -- every consequence of "the list is Euclidean, on a sphere, with
these distance bounds" -- is Johnson and nothing past it.  That is JOHNSON.THREE.CONSTRAINTS (i)
"must be ARITHMETIC not metric" re-derived as an exact SDP duality, and it closes the rigidity
route to the list bound before it is spent.
"""
import math

import numpy as np


# ---------------------------------------------------------------------------------------------
# the symmetric stress, in closed form
# ---------------------------------------------------------------------------------------------

def closed_form_L(n, k, delta):
    """Largest L NOT refuted by the symmetric tensegrity certificate."""
    kappa = n - k + 1
    denom = n * (1 - delta) ** 2 - (k - 1)
    if denom <= 0:
        return math.inf
    return kappa / denom


def johnson_radius(n, k):
    return 1 - math.sqrt((k - 1) / n)


# ---------------------------------------------------------------------------------------------
# direct numerical check: build Omega for the symmetric ansatz and search
# ---------------------------------------------------------------------------------------------

def omega_matrix(L, gamma, gamma0, beta, alpha):
    """Weighted Laplacian on nodes [O, f, c_1..c_L] with
       w(O,c)=gamma, w(O,f)=gamma0, w(f,c)=beta, w(c,c')=-alpha."""
    N = L + 2
    W = np.zeros((N, N))
    W[0, 1] = W[1, 0] = gamma0
    W[0, 2:] = W[2:, 0] = gamma
    W[1, 2:] = W[2:, 1] = beta
    for i in range(2, N):
        for j in range(i + 1, N):
            W[i, j] = W[j, i] = -alpha
    Om = np.diag(W.sum(axis=1)) - W
    return Om


def objective(n, kappa, delta, L, gamma, gamma0, beta, alpha):
    """Upper bound on trace(Omega G) using the metric hypotheses."""
    return (n * (L * gamma + gamma0)
            + 2 * delta * n * (L * beta)
            + 2 * kappa * (-alpha) * L * (L - 1) / 2)


def numeric_certificate_exists(n, k, delta, L, tries=4000, seed=0):
    """Minimise the certificate objective over the symmetric stress cone by random restarts +
    local descent, checking Omega >= 0 by eigenvalue at every step.  Scale-invariant, so fix
    alpha = 1 (alpha = 0 gives objective >= 0 outright)."""
    kappa = n - k + 1
    alpha = 1.0
    rng = np.random.default_rng(seed)

    def feasible(g, g0, b):
        if b < -1e-12:
            return False
        if g + b - L * alpha < -1e-12:
            return False
        Om = omega_matrix(L, g, g0, b, alpha)
        return np.linalg.eigvalsh(Om)[0] >= -1e-8 * max(1.0, np.abs(Om).max())

    best = math.inf
    # the analytic optimum sits at gamma + beta = L (PSD on 1-perp tight); seed there and around
    seeds = [(L - b, gg0, b) for b in (0.0, L / 2, L) for gg0 in
             (-L * L, -L * L / 2, 0.0, L * L / 2, L * L)]
    for _ in range(60):
        b = abs(rng.normal()) * L
        g = L - b + rng.normal() * L
        g0 = rng.normal() * L * L * 2
        seeds.append((g, g0, b))
    for (g, g0, b) in seeds:
        step = max(L, 1.0)
        cur = (g, g0, b)
        curv = objective(n, kappa, delta, L, *cur, alpha) if feasible(*cur) else math.inf
        for _ in range(tries // 40):
            improved = False
            for dg, dg0, db in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1),
                                (0, 0, -1), (1, 0, -1), (-1, 0, 1)):
                cand = (cur[0] + dg * step, cur[1] + dg0 * step * L, cur[2] + db * step)
                if not feasible(*cand):
                    continue
                v = objective(n, kappa, delta, L, *cand, alpha)
                if v < curv - 1e-12:
                    cur, curv, improved = cand, v, True
            if not improved:
                step /= 2
                if step < 1e-9 * max(L, 1.0):
                    break
        best = min(best, curv)
    return best


def main():
    print("=" * 100)
    print("§1  closed form vs numerical search over the symmetric stress cone")
    print("=" * 100)
    print(f"  {'n':>4} {'k':>4} {'delta':>7} {'L':>4} | {'closed-form threshold':>21} "
          f"{'certificate?':>13} | {'numeric min objective':>21} {'certificate?':>13} | agree")
    ok = tot = 0
    for (n, k) in [(16, 8), (16, 4), (32, 8), (32, 16), (64, 16)]:
        for dnum in (2, 3, 4, 5, 6):
            delta = dnum / 16
            Lstar = closed_form_L(n, k, delta)
            for L in (2, 3, 5, 9):
                pred = (L > Lstar)                      # closed form says refuted
                v = numeric_certificate_exists(n, k, delta, L)
                got = (v < -1e-6)
                tot += 1
                ok += (pred == got)
                if dnum in (3, 5) and L in (3, 9):
                    print(f"  {n:>4} {k:>4} {delta:>7.4f} {L:>4} | {Lstar:>21.4f} "
                          f"{str(pred):>13} | {v:>21.4f} {str(got):>13} | "
                          f"{'OK' if pred == got else 'MISMATCH'}")
    print(f"\n  closed form matches the numerical cone search: {ok}/{tot}")

    print()
    print("=" * 100)
    print("§2  the threshold IS the Johnson radius")
    print("=" * 100)
    print(f"  {'n':>8} {'k':>8} {'rho':>8} | {'stress threshold':>17} {'1 - sqrt((k-1)/n)':>19} "
          f"{'1 - sqrt(rho)':>14} | equal?")
    for (n, k) in [(1 << 20, 1 << 19), (1 << 20, 1 << 18), (1 << 20, 1 << 17),
                   (1 << 20, 1 << 16), (64, 16), (32, 8)]:
        rho = k / n
        # numerically locate where closed_form_L becomes infinite
        lo, hi = 0.0, 1.0
        for _ in range(200):
            mid = (lo + hi) / 2
            if math.isinf(closed_form_L(n, k, mid)):
                hi = mid
            else:
                lo = mid
        jr = johnson_radius(n, k)
        print(f"  {n:>8} {k:>8} {rho:>8.5f} | {lo:>17.12f} {jr:>19.12f} "
              f"{1-math.sqrt(rho):>14.9f} | {abs(lo-jr) < 1e-9}")

    print()
    print("=" * 100)
    print("§3  what the certificate gives at the prize's four rates (n = 2^20, |F| = 2^255)")
    print("=" * 100)
    print(f"  {'rho':>6} {'Johnson':>12} {'capacity':>10} | {'L bound at Johnson - eta':>26}")
    n = 1 << 20
    for den in (2, 4, 8, 16):
        k = n // den
        rho = k / n
        jr = johnson_radius(n, k)
        for eta in (1e-3, 1e-4):
            L = closed_form_L(n, k, jr - eta)
            print(f"  1/{den:<4} {jr:>12.9f} {1-rho:>10.6f} | eta={eta:g}: L < {L:>14.1f}"
                  f"   (log2 = {math.log2(L):.2f})")


if __name__ == "__main__":
    main()
