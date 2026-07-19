#!/usr/bin/env python3
"""Direction (b), round 3: the recursion envelope, measured in the gas regime.

Round 1: split exact (F1 48/48), but kappa=3,w=4 is overdetermined -> pure
         diagonal -> F2 untested.
Round 2: S_max = binom(2k,k) exactly at constant tuples [S1 CONFIRMED];
         via characters, reached genuine gas at (n=16,p=17) where N/D crosses
         1, and there rho tracked 2^kappa/p^2 to three digits [G1 CONFIRMED].
         BUT the naive envelope max(1, 2^kappa/p^2) was violated at (n=8,
         kappa=12) by a factor 18 -- diagnosed as kappa > n, where the
         permutation-diagonal is NOT kappa! n^kappa (tuples are repeat-heavy)
         so "1" is the wrong diagonal ratio.

This round fixes the diagonal exactly and tests the envelope in its correct
form, on the n-trend that F2 actually needs.

--------------------------------------------------------------------------
THE ENVELOPE, correctly stated
--------------------------------------------------------------------------
Write D(kappa, N) = #{(a,b) in [N]^{2kappa} : b a permutation of a}
                  = sum over multisets of (multinomial)^2   [computed exactly]
and the annealed terms N_top = n^{2k}/p^4, N_bot = (n/2)^{2k}/p^2.
The rung compares R_top against 2^kappa * R_bot, so the predicted envelope is

  rho  <=  C * max( D(kappa,n) / (2^kappa D(kappa,n/2)) ,  2^kappa / p^2 )

i.e. rho is controlled by whichever of the two extreme regimes dominates.
The first ratio is 1 + O(kappa^2/n) (it is EXACTLY 1 only when tuples are
repeat-free); the second is the annealed ratio.  Round 2's violation was
entirely the first factor being mis-set to 1.

E1 [prediction]: with the exact diagonal ratio, the envelope holds with a
    SMALL absolute constant (predict C <= 3) at every (n,p,kappa) tested,
    including the kappa > n points that broke round 2.
    FALSIFIED IF C must grow with n, p or kappa.

E2 [the F2 question, finally testable]: read the envelope-slack
    rho / envelope DOWN THE n COLUMN at matched N/D (gas regime).  The
    recursion (b) survives iff this slack does not grow with n.
    Gas points available: (8,17), (16,17), (32,97) -- N/D crosses 1 inside
    kappa <= n at each.
    FALSIFIED IF slack grows with n.

E3 [what a rung costs]: report the per-rung factor actually needed,
    rho_max over the tested kappa at fixed (n,p), and compare to the
    tower budget: t = log2(n) rungs may each cost C, giving C^{log n}
    = n^{log2 C}.  For (b) to close we need log2(C) to be an absolute
    constant -- report it as the headline number.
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
    """sum over multisets of size kappa from [N] of (kappa!/prod m!)^2.

    Computed by DP over the multiplicity profile (partitions of kappa),
    so it is exact and cheap even for kappa > N.
    """
    total = 0
    # iterate over partitions of kappa into at most N parts
    def parts(rem, maxp, cur):
        nonlocal total
        if rem == 0:
            k = len(cur)
            if k > N:
                return
            # number of multisets with this multiplicity profile:
            #   choose which distinct values take which multiplicities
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
    """|P(t)|^2 for all t in F_p^w, chunked, with a cos/sin lookup table."""
    mu = subgroup(n, p)
    powmat = np.array([[pow(a, j, p) for a in mu] for j in range(1, w + 1)],
                      dtype=np.int64)                      # (w, n)
    ct = np.cos(2 * np.pi * np.arange(p) / p)
    st = np.sin(2 * np.pi * np.arange(p) / p)
    total = p ** w
    out = np.empty(total, dtype=np.float64)
    base = np.array([p ** (w - 1 - i) for i in range(w)], dtype=np.int64)
    for start in range(0, total, chunk):
        stop = min(start + chunk, total)
        idx = np.arange(start, stop, dtype=np.int64)
        t = (idx[:, None] // base[None, :]) % p            # (c, w)
        ph = (t @ powmat) % p                              # (c, n)
        re = ct[ph].sum(axis=1)
        im = st[ph].sum(axis=1)
        out[start:stop] = re * re + im * im
    return out


def R_from_table(absP2, p, w, kappas):
    out = {}
    for k in kappas:
        out[k] = float((absP2 ** k).sum() / p ** w)
    return out


def main():
    print("=" * 118)
    print("ROUND 3 -- the recursion envelope in the GAS regime")
    print("  envelope(kappa) = max( D(k,n)/(2^k D(k,n/2)) , 2^k/p^2 )")
    print("=" * 118)

    points = [(8, 17), (16, 17), (32, 97)]
    summary = []
    for (n, p) in points:
        w = 4
        try:
            top_tab = absP2_table(n, p, 4)
            bot_tab = absP2_table(n // 2, p, 2)
        except MemoryError:
            print(f"n={n} p={p}: OOM")
            continue
        kmax = min(n, 14)
        ks = list(range(2, kmax + 1))
        top = R_from_table(top_tab, p, 4, ks)
        bot = R_from_table(bot_tab, p, 2, ks)
        print(f"\n--- n={n}  p={p}   (mu_{n} -> mu_{n//2}, w: 4 -> 2) ---")
        print(f"{'kappa':>5} {'R_top':>13} {'R_bot':>13} {'rho':>9} "
              f"{'D-ratio':>9} {'2^k/p^2':>9} {'envelope':>9} {'slack':>8} "
              f"{'N/D top':>9}")
        worst = 0.0
        for k in ks:
            rt, rb = top[k], bot[k]
            rho = rt / (2 ** k * rb)
            Dt = perm_diagonal(k, n)
            Db = perm_diagonal(k, n // 2)
            dratio = Dt / (2 ** k * Db)
            ann = 2 ** k / p ** 2
            env = max(dratio, ann)
            slack = rho / env
            ND = (n ** (2 * k) / p ** 4) / Dt
            worst = max(worst, slack)
            print(f"{k:>5} {rt:>13.4g} {rb:>13.4g} {rho:>9.4g} "
                  f"{dratio:>9.4g} {ann:>9.4g} {env:>9.4g} {slack:>8.3f} "
                  f"{ND:>9.3g}")
        summary.append((n, p, worst, max(rho for rho in
                                         [top[k] / (2 ** k * bot[k]) for k in ks])))
        print(f"  worst slack at n={n}: {worst:.3f}")

    print()
    print("=" * 118)
    print("VERDICT")
    print("=" * 118)
    print(f"{'n':>5} {'p':>5} {'worst slack':>13} {'max rho':>10}")
    for (n, p, worst, mrho) in summary:
        print(f"{n:>5} {p:>5} {worst:>13.3f} {mrho:>10.4g}")
    if len(summary) >= 2:
        slacks = [s[2] for s in summary]
        print()
        print("E1: envelope constant C = max slack = "
              f"{max(slacks):.3f}   (predicted <= 3)")
        print("E2: n-trend of the slack: "
              + " -> ".join(f"n={s[0]}:{s[2]:.3f}" for s in summary))
        trend = "GROWS with n (recursion (b) in trouble)" if slacks[-1] > 1.3 * slacks[0] \
            else "FLAT/DECREASING in n (recursion (b) survives this test)"
        print(f"    verdict: {trend}")
        print(f"E3: per-rung cost C = {max(slacks):.3f}, "
              f"tower exponent log2(C) = {math.log2(max(slacks)):.4f}")
        print("    -> tower loss n^{log2 C}; (b) closes iff this is an absolute constant.")


if __name__ == "__main__":
    main()
