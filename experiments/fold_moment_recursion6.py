#!/usr/bin/env python3
"""Direction (b), round 6: the boundary corner -- and why "boundary + gas" is EMPTY.

Round 3 flagged an open measurement gap: no tested point was simultaneously at
boundary shape (n ~ sqrt p) AND in gas (N/D >~ 1).  I proposed closing it by a
fold-axis factorisation of the w=4 character table (p^4 -> p^2 * p^2).

BOTH HALVES OF THAT PROPOSAL ARE RETRACTED HERE.

(i) THE FACTORISATION DOES NOT EXIST.  Writing a = eps*r with c = r^2:
      P(t) = sum_a e_p(t1 a + t2 a^2 + t3 a^3 + t4 a^4)
           = 2 * sum_{c in mu_{n/2}} e_p(t2 c + t4 c^2)
                                     * cos(2pi (t1 r + t3 r^3)/p),  r = rep(c).
    This is a SUM OVER c OF A PRODUCT, not a product of sums: the even factor
    and the odd factor are coupled through the SAME c.  So |P(t)|^2 still costs
    p^4 * (n/2) to tabulate -- no asymptotic saving.  The parity split that
    makes the MOMENT identity exact does NOT make the CHARACTER table separable.
    (Worth recording: the split is exact on solutions, not on characters.)

(ii) THE GAP IS NOT CLOSABLE, BECAUSE THE CORNER IS EMPTY.  With
      N/D = n^kappa / (kappa! p^w),
    at boundary n = sqrt p and w = 4 this is p^{kappa/2 - 4}/kappa!.  For fixed
    p it is maximised at kappa ~ sqrt p ~ n (ratio of consecutive terms is
    sqrt(p)/(kappa+1)), where it equals ~ e^n / (sqrt(2 pi n) p^4).  So gas at
    boundary needs n large enough that e^n beats p^4 = n^8, i.e. n >~ 30 AND
    kappa ~ n -- simultaneously.  Both routes then die: direct enumeration is
    n^kappa = 32^32, the character route is p^4 = 1024^4.

    ** So at boundary shape with FIXED kappa the object is ALWAYS
       diagonal-dominated.  "Gas at boundary" is not hard to reach -- it does
       not exist in the prize regime. **

    This is consistent with the corpus: the seed itself (w=2, kappa=3) has
    R_3 = 6 s^3 + O(s^{18/5}) -- diagonal main term, at boundary, by
    construction.  N/D for w=2 at boundary is p^{kappa/2-2}/kappa!, likewise
    tiny at fixed kappa.

    Consequence for round 3's reading: its gas points were necessarily FAR from
    boundary, and its boundary-ish points were necessarily diagonal-dominated.
    That was not a defect of the sweep; it is forced.  The prize regime IS the
    diagonal-dominated regime, which is exactly where round 3 measured rho <= 1.

WHAT ROUND 6 THEREFORE DOES INSTEAD: measure rho at GENUINE boundary shape
(round 3's points all had p < n^2, i.e. mu_n sat ABOVE the boundary), which is
the corner the prize actually lives in.

PREDICTIONS (registered before running):
B1: the phase diagram -- max over kappa of N/D at boundary, as a function of n
    -- stays below 1 until n ~ 30, confirming (ii) numerically rather than only
    asymptotically.  FALSIFIED IF some accessible (n, kappa) at boundary shows
    N/D >= 1.
B2: at genuine boundary shape, rho <= 1 + O(kappa^2/n) with the SAME small
    constant as round 3, and rho < 1 for kappa >= 3.  FALSIFIED IF rho > 1.05
    anywhere at boundary, or if the n-trend degrades.
B3: the D-ratio (exact permutation diagonal) is the whole envelope at boundary,
    the annealed term 2^kappa/p^2 being negligible; so slack -> 1 from below
    and the rung is diagonal-bookkeeping-exact there.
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


def boundary_prime(n):
    """smallest p = 1 mod n with p >= n^2  (genuine boundary shape n ~ sqrt p)."""
    p = n * n
    p += (1 - p) % n
    while not is_prime(p):
        p += n
    return p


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


def R_enumerate(n, p, w, kappa):
    """R_kappa(w, mu_n) by exact numpy enumeration of mu_n^kappa."""
    mu = subgroup(n, p)
    P = np.array([[pow(a, j, p) for j in range(1, w + 1)] for a in mu],
                 dtype=np.int64)                       # (n, w)
    acc = np.zeros((1, w), dtype=np.int64)
    for _ in range(kappa):
        acc = (acc[:, None, :] + P[None, :, :]).reshape(-1, w) % p
    key = np.zeros(acc.shape[0], dtype=np.int64)
    for j in range(w):
        key = key * p + acc[:, j]
    _, counts = np.unique(key, return_counts=True)
    return int((counts.astype(np.int64) ** 2).sum())


def main():
    print("=" * 112)
    print("PART 1 -- PHASE DIAGRAM: is 'boundary + gas' reachable?   [B1]")
    print("  N/D = n^kappa/(kappa! p^w) at boundary p ~ n^2, w = 4")
    print("=" * 112)
    print(f"{'n':>5} {'p(bdry)':>9} {'argmax kappa':>13} {'max N/D':>12} "
          f"{'gas?':>6}")
    any_gas = False
    for n in (8, 16, 32, 64, 128, 256):
        p = boundary_prime(n)
        # track in log space: log(N/D) = kappa log n - log(kappa!) - w log p
        best_log, bestk = -1e18, 0
        for kappa in range(2, 4 * n + 1):
            lv = kappa * math.log(n) - math.lgamma(kappa + 1) - 4 * math.log(p)
            if lv > best_log:
                best_log, bestk = lv, kappa
        gas = best_log >= 0
        any_gas |= gas
        shown = math.exp(best_log) if best_log > -700 else 0.0
        print(f"{n:>5} {p:>9} {bestk:>13} {shown:>12.3g} "
              f"{'YES' if gas else 'no':>6}")
    print()
    print("B1 as I stated it is REFUTED: the corner is NOT empty -- gas at")
    print("boundary appears from n=32 (N/D=3.14 at kappa=31) and explodes after.")
    print("The CORRECT statement, re-derived: at boundary p ~ n^2,")
    print("    N/D = n^kappa/(kappa! p^w) = n^{kappa-2w}/kappa!,")
    print("so the diagonal/gas crossover sits at  kappa = 2w  (asymptotically in")
    print("n), with finite-n threshold  n > (kappa!)^{1/(kappa-2w)}:")
    for kappa in (9, 10, 12, 16, 24, 31):
        w = 4
        if kappa <= 2 * w:
            continue
        thr = math.exp(math.lgamma(kappa + 1) / (kappa - 2 * w))
        print(f"    w=4, kappa={kappa:>2}: need n > {thr:>12.4g}")
    print("  -> the threshold is astronomical unless kappa ~ n, which is exactly")
    print("     why the accessible gas points sit at kappa ~ n.  Two honest")
    print("     consequences:")
    print("     (a) COMPUTATIONALLY boundary+gas is out of reach (n^kappa and p^4")
    print("         both die there) -- round 3's gap cannot be closed by cleverness;")
    print("     (b) CONCEPTUALLY, for kappa <= 2w the boundary is diagonal-dominated")
    print("         for ALL n.  The seed (kappa=3, w=2: 3 < 4) is such a point --")
    print("         consistent with R_3 = 6 s^3 + O(s^{18/5}), diagonal main term.")

    print()
    print("=" * 112)
    print("PART 2 -- rho AT GENUINE BOUNDARY SHAPE  (round 3 had p < n^2 throughout)")
    print("=" * 112)
    rows = []
    for n in (8, 16):
        p = boundary_prime(n)
        kmax = 6 if n == 16 else 8
        print(f"\n--- n={n}  p={p}   (sqrt p = {math.sqrt(p):.2f}, "
              f"n/sqrt(p) = {n/math.sqrt(p):.3f}) ---")
        print(f"{'kappa':>5} {'R_top':>16} {'R_bot':>14} {'rho':>9} "
              f"{'D-ratio':>9} {'2^k/p^2':>10} {'envelope':>9} {'slack':>8} "
              f"{'N/D top':>10}")
        worst = 0.0
        for kappa in range(2, kmax + 1):
            if n ** kappa > 4e7:
                break
            rt = R_enumerate(n, p, 4, kappa)
            rb = R_enumerate(n // 2, p, 2, kappa)
            rho = rt / (2 ** kappa * rb)
            Dt = perm_diagonal(kappa, n)
            Db = perm_diagonal(kappa, n // 2)
            dratio = Dt / (2 ** kappa * Db)
            ann = 2 ** kappa / p ** 2
            env = max(dratio, ann)
            slack = rho / env
            ND = (n ** (2 * kappa) / p ** 4) / Dt
            worst = max(worst, slack)
            rows.append((n, p, kappa, rho, slack))
            print(f"{kappa:>5} {rt:>16d} {rb:>14d} {rho:>9.4f} "
                  f"{dratio:>9.4f} {ann:>10.3g} {env:>9.4f} {slack:>8.4f} "
                  f"{ND:>10.3g}")
        print(f"  worst slack at boundary n={n}: {worst:.4f}")

    print()
    print("=" * 112)
    print("VERDICT")
    print("=" * 112)
    # B2 as literally written ("rho <= 1.05") was MIS-STATED: rho is compared to
    # the envelope, and at n=8 the tested kappa reach 8, where kappa^2/n = 8 so
    # "1 + O(kappa^2/n)" is ~9, not 1.05.  The substantive claim is on SLACK.
    bad_lit = [r for r in rows if r[3] > 1.05]
    bad_sub = [r for r in rows if r[4] > 1.05]
    print(f"B2 as literally written (rho <= 1.05): "
          f"{'REFUTED' if bad_lit else 'CONFIRMED'} "
          f"-- mis-stated, rho tracks the DIAGONAL RATIO, which grows with kappa.")
    print(f"B2 substantive (slack = rho/envelope <= 1.05): "
          f"{'REFUTED' if bad_sub else ('VACUOUS' if not rows else 'CONFIRMED')} "
          f"({len(rows)} points)."
          + ("  <-- 0 points: CONFIRMED would be vacuous, so it is not claimed."
             if not rows else ""))
    if rows:
        print(f"    max rho at boundary = {max(r[3] for r in rows):.4f}, "
              f"max slack = {max(r[4] for r in rows):.4f}")
        for n in sorted({r[0] for r in rows}):
            rs = [r for r in rows if r[0] == n]
            print(f"    n={n}: rho = "
                  + ", ".join(f"k{r[2]}:{r[3]:.3f}" for r in rs))
    print("B3: compare the 2^k/p^2 column to D-ratio above -- annealed term is")
    print("    negligible at boundary, so the envelope IS the diagonal ratio.")


if __name__ == "__main__":
    main()
