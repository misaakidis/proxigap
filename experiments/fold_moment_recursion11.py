#!/usr/bin/env python3
"""Direction (b), round 11: the ANALYTIC framework, and where the one open
   quantity actually sits.

Ten rounds of measurement are done (note secs 1-13).  This round stops measuring
and derives, then verifies the derivation.

--------------------------------------------------------------------------
THE DERIVATION
--------------------------------------------------------------------------
The split identity (note sec 1) says
    R_kappa(w, mu_n) = sum over (c,c') in Sol_{w/2}(mu_{n/2}) of S(c,c'),
and by definition |Sol_{w/2}(mu_{n/2})| = R_kappa(w/2, mu_{n/2}).  Therefore

    rho = R_kappa(w,mu_n) / (2^kappa R_kappa(w/2,mu_{n/2}))
        = E_{Sol}[ S ] / 2^kappa.                                      (*)

** The entire recursion is one statement: the MEAN sign-layer count over the
   even-layer solution set is at most (1+o(1)) 2^kappa. **

Now split Sol into its diagonal part (c' a rearrangement of c) and the rest.
Write theta = |diag| / |Sol|, and omega = ceil(w/2) = number of odd conditions.

 - DIAGONAL pairs.  If c' is a rearrangement of c then the multiset of
   representatives is the same, so the sign-sum distribution D_c is the same,
   and S(c,c') = sum_v D_c[v]^2 -- INDEPENDENT of which rearrangement.  For a
   repeat-free c this is 2^kappa (only eps'=eps matches).  Repeats inflate it;
   the extreme is the constant tuple, S = binom(2 kappa, kappa) (note sec 4).
   So  E[S | diag] = 2^kappa (1 + delta_D),  delta_D driven by repeat density,
   expected ~ c * kappa^2 / h  with h = n/2.
 - NON-DIAGONAL pairs.  Annealed value is 2^{2 kappa}/p^omega = 4^kappa/p^omega.
   So  E[S | non-diag] = (4^kappa/p^omega)(1 + delta_N).

Substituting into (*):

    rho = theta (1 + delta_D) + (1 - theta) (2^kappa / p^omega)(1 + delta_N).

** This is a CONVEX COMBINATION of exactly the two envelope branches, 1 and
   2^kappa/p^omega. **  It derives, in one line, everything the ten measurement
   rounds found:
   - theta -> 1 (deep diagonal): rho -> 1.               [round 1's tautology]
   - theta -> 0 (deep gas): rho -> 2^kappa/p^omega.      [round 8's tautology]
   - in between: rho is BETWEEN the branches, so slack = rho/max(branches) <= 1
     up to the delta's.  The measured overshoot IS delta_D and delta_N.
   - and it explains why the smooth envelope D+N did WORSE (round 10): the
     correct interpolation is by theta, the diagonal FRACTION OF Sol, not by
     the sizes of D and N.

So the sole open quantity is delta_N: do the NON-DIAGONAL solutions of the even
system have annealed sign-layer counts?  That is sec 8.1's aggregate bound, now
in sharp form:

  ** OPEN (the whole of (b)): the sign layer EQUIDISTRIBUTES over the
     non-diagonal solutions of the even system, i.e. delta_N = o(1). **

This is a Weil-type equidistribution statement about a degree-1 signed object
over an explicit solution set -- the shape the corpus's Layer-1 machinery is
built for, and much better posed than "R ~ D+N" (refuted in round 10).

--------------------------------------------------------------------------
WHAT THIS SCRIPT VERIFIES
--------------------------------------------------------------------------
Rung (w=2, mu_n) -> (w=1, mu_{n/2}), so omega = 1 and the annealed sign value is
4^kappa/p.  Even system: sum c_i = sum c'_i on mu_h, h = n/2.  Content needs
kappa > w = 2, so kappa >= 3.

Key computational shortcut (used and checked): D_c depends only on the MULTISET
of c, so S(c,c') = sum_v D_c[v]^2 for EVERY rearrangement c', and
  sum over diagonal pairs of S = sum over ordered c of (kappa!/prod m_i!) * sum_v D_c[v]^2.

PREDICTIONS (registered before running):
P1: the identity (*) is exact -- sum over Sol of S equals R_kappa(2,mu_n)
    computed directly.  FALSIFIED IF they differ.
P2: E[S|diag]/2^kappa = 1 + delta_D with delta_D > 0, small, and SHRINKING in h
    at fixed kappa (repeat density ~ kappa^2/h).  Report the fitted constant.
P3: E[S|non-diag]/(4^kappa/p) = 1 + delta_N with |delta_N| small.  THE open
    quantity.  FALSIFIED (interestingly!) IF delta_N is large or grows -- that
    would locate (b)'s obstruction concretely, in the sign layer.
P4: the idealised model rho_pred = theta + (1-theta) 2^kappa/p reproduces the
    measured rho to within the deltas, i.e. |rho/rho_pred - 1| <~ max(delta).
"""

import itertools
import math
from collections import Counter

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


def perm_diagonal(kappa, N):
    total = 0

    def parts(rem, maxp, cur):
        nonlocal total
        if rem == 0:
            if len(cur) > N:
                return
            wv = math.perm(N, len(cur))
            for v in Counter(cur).values():
                wv //= math.factorial(v)
            mn = math.factorial(kappa)
            for m in cur:
                mn //= math.factorial(m)
            total += wv * mn * mn
            return
        for m in range(min(rem, maxp), 0, -1):
            parts(rem - m, m, cur + [m])

    parts(kappa, kappa, [])
    return total


def R_direct(dom, p, w, kappa):
    P = np.array([[pow(a, j, p) for j in range(1, w + 1)] for a in dom],
                 dtype=np.int64)
    acc = np.zeros((1, w), dtype=np.int64)
    for _ in range(kappa):
        acc = (acc[:, None, :] + P[None, :, :]).reshape(-1, w) % p
    key = np.zeros(acc.shape[0], dtype=np.int64)
    for j in range(w):
        key = key * p + acc[:, j]
    _, cnt = np.unique(key, return_counts=True)
    return int((cnt.astype(np.int64) ** 2).sum())


def analyse(n, p, kappa):
    """Rung (w=2, mu_n) -> (w=1, mu_h).  Returns the decomposition."""
    h = n // 2
    zeta = subgroup(n, p)
    r_val = [zeta[j] for j in range(h)]                 # representatives
    c_val = [zeta[(2 * j) % n] for j in range(h)]       # mu_h elements

    signs = list(itertools.product((1, -1), repeat=kappa))

    # D_c depends only on the MULTISET of c -> index by sorted tuple
    dcache = {}

    def dvec(idx_sorted):
        if idx_sorted in dcache:
            return dcache[idx_sorted]
        d = Counter()
        for eps in signs:
            d[sum(eps[t] * r_val[idx_sorted[t]] for t in range(kappa)) % p] += 1
        dcache[idx_sorted] = d
        return d

    buckets = {}
    diag_S = 0
    diag_pairs = 0
    for idx in itertools.product(range(h), repeat=kappa):
        ekey = sum(c_val[i] for i in idx) % p
        buckets.setdefault(ekey, []).append(idx)
        srt = tuple(sorted(idx))
        d = dvec(srt)
        selfS = sum(v * v for v in d.values())
        nperm = math.factorial(kappa)
        for m in Counter(srt).values():
            nperm //= math.factorial(m)
        diag_S += nperm * selfS
        diag_pairs += nperm

    total_S = 0
    for members in buckets.values():
        agg = Counter()
        for idx in members:
            for v, cnt in dvec(tuple(sorted(idx))).items():
                agg[v] += cnt
        total_S += sum(v * v for v in agg.values())

    R_bot = sum(len(m) ** 2 for m in buckets.values())
    return dict(total_S=total_S, diag_S=diag_S, diag_pairs=diag_pairs,
                R_bot=R_bot, h=h)


def main():
    print("=" * 118)
    print("ROUND 11 -- analytic decomposition:  rho = theta(1+dD) + (1-theta)(2^k/p^w)(1+dN)")
    print("  rung (w=2, mu_n) -> (w=1, mu_{n/2}); omega=1; annealed sign value 4^kappa/p")
    print("=" * 118)
    print(f"{'n':>4} {'p':>6} {'k':>3} {'theta':>9} {'E[S|diag]':>11} "
          f"{'/2^k':>8} {'E[S|off]':>11} {'/(4^k/p)':>9} {'rho':>9} "
          f"{'rho_pred':>9} {'ratio':>7} {'P1':>4}")
    rows = []
    for (n, p) in ((16, 97), (16, 257), (16, 1201), (32, 97), (32, 353)):
        for kappa in (3, 4, 5):
            if (n // 2) ** kappa > 4e5:
                continue
            a = analyse(n, p, kappa)
            R_top = R_direct(subgroup(n, p), p, 2, kappa)
            p1 = (a["total_S"] == R_top)
            theta = a["diag_pairs"] / a["R_bot"]
            eS_d = a["diag_S"] / a["diag_pairs"]
            off_pairs = a["R_bot"] - a["diag_pairs"]
            eS_o = ((a["total_S"] - a["diag_S"]) / off_pairs) if off_pairs else float("nan")
            ann = 4 ** kappa / p
            rho = a["total_S"] / (2 ** kappa * a["R_bot"])
            rho_pred = theta + (1 - theta) * 2 ** kappa / p
            rows.append((n, p, kappa, theta, eS_d / 2 ** kappa, eS_o / ann,
                         rho, rho_pred, a["h"]))
            print(f"{n:>4} {p:>6} {kappa:>3} {theta:>9.5f} {eS_d:>11.2f} "
                  f"{eS_d/2**kappa:>8.4f} {eS_o:>11.3f} {eS_o/ann:>9.4f} "
                  f"{rho:>9.4f} {rho_pred:>9.4f} {rho/rho_pred:>7.4f} "
                  f"{'OK' if p1 else 'FAIL':>4}")

    print()
    print("=" * 118)
    print("VERDICT")
    print("=" * 118)
    print("P2 -- delta_D = E[S|diag]/2^kappa - 1, vs the predicted ~ c kappa^2/h:")
    for (n, p, k, th, dD, dN, rho, rp, h) in rows:
        if p == 97:
            pred = k * k / h
            print(f"    n={n:>3} h={h:>3} kappa={k}: delta_D={dD-1:+.5f}  "
                  f"kappa^2/h={pred:.4f}  ratio={(dD-1)/pred:.4f}")
    print()
    print("P3 -- delta_N = E[S|off-diag]/(4^kappa/p) - 1   [THE OPEN QUANTITY]:")
    for (n, p, k, th, dD, dN, rho, rp, h) in rows:
        print(f"    n={n:>3} p={p:>5} kappa={k}: delta_N={dN-1:+.5f}   "
              f"theta={th:.5f}")
    print()
    ratios = [r[6] / r[7] for r in rows]
    print(f"P4 -- rho/rho_pred in [{min(ratios):.4f}, {max(ratios):.4f}]  "
          f"(idealised convex model vs measured)")


if __name__ == "__main__":
    main()
