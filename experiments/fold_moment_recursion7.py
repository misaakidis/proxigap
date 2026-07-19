#!/usr/bin/env python3
"""Direction (b), round 7: COMPOSITION -- the tower, not a single rung.

Rethinking the handoff's (b) after rounds 1-6.  (b) claims: a per-rung
recursion, iterated log n times, reduces w = Theta(n) to w = O(1).  Rounds 1-6
measured ONE rung.  Composition is the untested claim, and two structural facts
I had not named say that is exactly where the risk is.

--------------------------------------------------------------------------
FACT A (new, and it explains round 1): the exact triviality boundary
--------------------------------------------------------------------------
If w >= kappa and p > kappa, the power sums p_1..p_kappa determine e_1..e_kappa
by NEWTON'S IDENTITIES (invertible since the denominators are 1..kappa < p),
hence determine the multiset.  So

    R_kappa(w, mu_n) = D(kappa, n)   EXACTLY,  whenever w >= kappa, p > kappa.

Not "approximately diagonal" -- exactly, and independent of p.  This is why
round 1 (kappa=3, w=4) reported a beautiful rho -> 1 that measured nothing, and
why R_top was byte-identical across all six primes.  T1 below verifies it.

  ** Consequence: ALL of (V)'s content lives strictly at kappa > w. **
  Any rung with kappa <= w is a tautology.  This is a sharper statement of
  round 1's lesson and it should be the first thing checked in any future
  Vinogradov experiment in this corpus.

--------------------------------------------------------------------------
FACT B (the real risk in (b)): the rung does not preserve shape
--------------------------------------------------------------------------
The rung sends (w, n) -> (w/2, n/2) but leaves kappa ALONE (a kappa-tuple folds
to a kappa-tuple).  So kappa/n DOUBLES every rung.  After t rungs the object is
R_kappa(w/2^t, mu_{n/2^t}) with kappa unchanged: the tower necessarily ends deep
in the kappa >> n regime.

That matters because round 2's naive envelope broke by a factor 18 at exactly
(n=8, kappa=12) -- kappa > n -- and was only rescued by replacing the diagonal
ratio "1" with the EXACT permutation diagonal.  So the tower's late rungs live
precisely in the corner that already misbehaved once.

And in the true prize regime this is not a late-rung nuisance but the whole
story: the list/agreement parameter is kappa = m = Theta(n) and w = Theta(n),
so kappa/n is a constant from rung 0 and doubles from there.

--------------------------------------------------------------------------
WHAT ROUND 7 MEASURES
--------------------------------------------------------------------------
The two-rung tower at p=97:   (w=4, mu_32) -> (w=2, mu_16) -> (w=1, mu_8),
kappa = 2..24, so kappa ranges from well below to 3x above the deepest domain.
w=1 is the additive-energy level, which is CLOSED -- so this is a genuine
miniature of (b)'s endgame.

General rung ratios (derived, replacing the w=4-specific ones of rounds 3/6):
  annealed ratio for (w,n)->(w/2,n/2):
     N_top/(2^kappa N_bot) = [n^{2k}/p^w] / [2^k (n/2)^{2k}/p^{w/2}]
                           = 2^kappa / p^{w/2}
  so it is 2^k/p^2 for the w=4 rung and 2^k/p for the w=2 rung.
  diagonal ratio: D(kappa,n) / (2^kappa D(kappa,n/2)).
  envelope = max(diagonal ratio, annealed ratio),  slack = rho / envelope.

PREDICTIONS (registered before running):
T1: R_kappa(w,mu_n) = D(kappa,n) exactly for every kappa <= w tested (and only
    then).  FALSIFIED IF any kappa <= w point differs from D, or if some
    kappa > w point happens to equal D for non-trivial reasons at all n.
T2 [THE COMPOSITION TEST]: slack COMPOSES MULTIPLICATIVELY without blow-up --
    slack_total = rho_total/(env1*env2) stays O(1), and specifically
    slack_total ~ slack_1 * slack_2 with each <= ~1.  This is what (b) needs:
    per-rung constants multiply to C^t, so C must not grow along the tower.
    FALSIFIED IF slack_total >> slack_1*slack_2, or if slack grows as the rung
    gets deeper (i.e. as kappa/n_t grows).
T3: the deep-rung (kappa >> n_t) corner is handled by the EXACT diagonal, not
    by the annealed branch -- i.e. at large kappa the envelope is the diagonal
    ratio and slack stays ~1, confirming round 2's break was purely the
    mis-set diagonal and not a real effect.
T4 [the shape-drift diagnostic]: report kappa/n_t at each level.  If slack
    degrades, it should degrade as a function of kappa/n_t, not of kappa or n
    separately -- that would localise (b)'s real obstruction.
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
            k = len(cur)
            if k > N:
                return
            cnt = Counter(cur)
            ways_vals = math.perm(N, k)
            for v in cnt.values():
                ways_vals //= math.factorial(v)
            multinom = math.factorial(kappa)
            for m in cur:
                multinom //= math.factorial(m)
            total += ways_vals * multinom * multinom
            return
        for m in range(min(rem, maxp), 0, -1):
            parts(rem - m, m, cur + [m])

    parts(kappa, kappa, [])
    return total


def absP2_table(n, p, w, chunk=400_000):
    mu = subgroup(n, p)
    powmat = np.array([[pow(a, j, p) for a in mu] for j in range(1, w + 1)],
                      dtype=np.int64)
    ct = np.cos(2 * np.pi * np.arange(p) / p)
    st = np.sin(2 * np.pi * np.arange(p) / p)
    total = p ** w
    out = np.empty(total, dtype=np.float64)
    base = np.array([p ** (w - 1 - i) for i in range(w)], dtype=np.int64)
    for start in range(0, total, chunk):
        stop = min(start + chunk, total)
        idx = np.arange(start, stop, dtype=np.int64)
        t = (idx[:, None] // base[None, :]) % p
        ph = (t @ powmat) % p
        re = ct[ph].sum(axis=1)
        im = st[ph].sum(axis=1)
        out[start:stop] = re * re + im * im
    return out


def R_exact(n, p, w, kappa):
    """exact integer R by enumeration (used for the T1 Newton check)."""
    mu = subgroup(n, p)
    P = np.array([[pow(a, j, p) for j in range(1, w + 1)] for a in mu],
                 dtype=np.int64)
    acc = np.zeros((1, w), dtype=np.int64)
    for _ in range(kappa):
        acc = (acc[:, None, :] + P[None, :, :]).reshape(-1, w) % p
    key = np.zeros(acc.shape[0], dtype=np.int64)
    for j in range(w):
        key = key * p + acc[:, j]
    _, counts = np.unique(key, return_counts=True)
    return int((counts.astype(np.int64) ** 2).sum())


def main():
    print("=" * 116)
    print("T1 -- NEWTON TRIVIALITY BOUNDARY:  R_kappa(w,mu_n) = D exactly iff w >= kappa")
    print("=" * 116)
    print(f"{'n':>4} {'p':>5} {'w':>3} {'kappa':>6} {'R':>16} {'D':>16} "
          f"{'R==D':>6} {'w>=kappa':>9} {'agree?':>7}")
    t1_ok = True
    for (n, p) in ((8, 73), (16, 97)):
        for w in (2, 3, 4):
            for kappa in range(2, 7):
                if n ** kappa > 3e7:
                    continue
                R = R_exact(n, p, w, kappa)
                D = perm_diagonal(kappa, n)
                eq = (R == D)
                pred = (w >= kappa)
                agree = (eq == pred)
                t1_ok &= agree
                print(f"{n:>4} {p:>5} {w:>3} {kappa:>6} {R:>16d} {D:>16d} "
                      f"{str(eq):>6} {str(pred):>9} {'OK' if agree else 'MISMATCH':>7}")
    print(f"\nT1: {'CONFIRMED' if t1_ok else 'REFUTED'} -- the triviality "
          f"boundary is exactly w >= kappa.")
    print("    => every rung with kappa <= w is a TAUTOLOGY; (V)'s content is")
    print("       entirely at kappa > w.  (This is why round 1 measured nothing.)")

    print()
    print("=" * 116)
    print("T2/T3/T4 -- THE TWO-RUNG TOWER   (w=4, mu_32) -> (w=2, mu_16) -> (w=1, mu_8)")
    print("=" * 116)
    p = 97
    lv0 = absP2_table(32, p, 4)
    lv1 = absP2_table(16, p, 2)
    lv2 = absP2_table(8, p, 1)

    print(f"{'kappa':>5} | {'rho_1':>9} {'env_1':>9} {'slk_1':>7} | "
          f"{'rho_2':>9} {'env_2':>9} {'slk_2':>7} | "
          f"{'slk_1*slk_2':>11} {'slk_total':>10} {'compose?':>9} | "
          f"{'k/n0':>6} {'k/n2':>6}")
    rows = []
    for kappa in range(2, 25):
        R0 = float((lv0 ** kappa).sum() / p ** 4)
        R1 = float((lv1 ** kappa).sum() / p ** 2)
        R2 = float((lv2 ** kappa).sum() / p)
        if R1 <= 0 or R2 <= 0:
            continue
        rho1 = R0 / (2 ** kappa * R1)
        rho2 = R1 / (2 ** kappa * R2)
        D0, D1, D2 = (perm_diagonal(kappa, 32), perm_diagonal(kappa, 16),
                      perm_diagonal(kappa, 8))
        env1 = max(D0 / (2 ** kappa * D1), 2 ** kappa / p ** 2)
        env2 = max(D1 / (2 ** kappa * D2), 2 ** kappa / p)
        s1, s2 = rho1 / env1, rho2 / env2
        rho_tot = R0 / (4 ** kappa * R2)
        s_tot = rho_tot / (env1 * env2)
        compose = abs(s_tot - s1 * s2) < 1e-6 * max(1.0, s1 * s2)
        rows.append((kappa, s1, s2, s_tot))
        print(f"{kappa:>5} | {rho1:>9.4g} {env1:>9.4g} {s1:>7.4f} | "
              f"{rho2:>9.4g} {env2:>9.4g} {s2:>7.4f} | "
              f"{s1*s2:>11.4f} {s_tot:>10.4f} {'exact' if compose else 'DIFFERS':>9} | "
              f"{kappa/32:>6.2f} {kappa/8:>6.2f}")

    print()
    print("=" * 116)
    print("VERDICT")
    print("=" * 116)
    if rows:
        mx_tot = max(r[3] for r in rows)
        mx1 = max(r[1] for r in rows)
        mx2 = max(r[2] for r in rows)
        print(f"T2: max slack rung1 = {mx1:.4f}, rung2 = {mx2:.4f}, "
              f"TWO-RUNG total = {mx_tot:.4f}")
        print(f"    composition {'HOLDS' if mx_tot <= 1.05 else 'BLOWS UP'} "
              f"(total slack {'stays O(1)' if mx_tot <= 1.05 else 'grows'})")
        deep = [r for r in rows if r[0] > 8]
        if deep:
            print(f"T3/T4: deep corner kappa > n_2=8 ({len(deep)} points): "
                  f"slack_2 in [{min(r[2] for r in deep):.4f}, "
                  f"{max(r[2] for r in deep):.4f}]")
            print("    trend of rung-2 slack vs kappa/n_2 (shape drift):")
            for r in rows:
                if r[0] in (4, 8, 12, 16, 20, 24):
                    print(f"      kappa={r[0]:>3}  kappa/n_2={r[0]/8:>5.2f}  "
                          f"slack_2={r[2]:.4f}")


    else:
        print("  VERDICT: VACUOUS -- 0 rows. The T2 check produced no")
        print("  data, so it could not have failed; nothing is confirmed here.")
if __name__ == "__main__":
    main()
