#!/usr/bin/env python3
"""What does duality buy the packing bound?

`Proxigap/Domain/WorstCase.lean` now proves two packing bounds on the same
quantity:

    direct        Lambda_max(m,w) * C(m, k)    <= C(n, k)     k  = m - w
    complementary Lambda_max(m,w) * C(n-m, k') <= C(n, k')    k' = n - m - w

The second is the first composed with `Duality.lambdaMax_compl`
(Lambda_max(m,w) = Lambda_max(n-m,w)) -- a metric packing count and an algebraic
syndrome symmetry, proved for unrelated reasons, composing into a strictly
better bound.

Packing is sharper when the agreement set is small, and complementation makes it
small, so the complementary bound wins above half agreement. This script says by
how much, and where the resulting bracket

    condensate C(B, m/d0)  <=  Lambda_max(m,w)  <=  min(direct, complementary)

is tightest -- i.e. where the two proved sides come closest to pinning the
value.

Run:  python3 experiments/dual_packing_gain.py
"""

from math import comb, log2


def d0(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def lg(x):
    return log2(x) if x > 0 else float("-inf")


def bounds(n, m, w):
    """(log2 direct, log2 complementary) packing bounds on Lambda_max(m,w)."""
    k = m - w
    direct = float("inf")
    if 0 <= k <= m:
        direct = lg(comb(n, k)) - lg(comb(m, k))
    kp = n - m - w
    compl = float("inf")
    if 0 <= kp <= n - m:
        compl = lg(comb(n, kp)) - lg(comb(n - m, kp))
    return direct, compl


def condensate(n, m, w):
    """C(B, m/d0) when d0 | m, else the largest aligned t below m."""
    d = d0(w)
    if n % d or m % d:
        return None
    return comb(n // d, m // d)


def report(n, rho):
    k = int(rho * n)
    print(f"\nn = {n}, rho = {rho}  (k = {k}), capacity delta = {1 - rho:.3f}, "
          f"Johnson delta = {1 - rho ** 0.5:.3f}")
    print(f"  {'delta':>7} {'m':>6} {'w':>5} {'direct':>9} {'compl':>9} "
          f"{'gain':>8} {'best':>9} {'condens':>9} {'bracket':>9}")
    for pct in range(30, 51, 2):
        delta = pct / 100
        m = int((1 - delta) * n)
        w = m - k
        if w <= 0 or w >= n - m:
            continue
        direct, compl = bounds(n, m, w)
        best = min(direct, compl)
        cond = condensate(n, m, w)
        condtxt = f"{lg(cond):9.1f}" if cond else f"{'-':>9}"
        brack = f"{best - lg(cond):9.1f}" if cond else f"{'-':>9}"
        print(f"  {delta:>7.2f} {m:>6} {w:>5} {direct:>9.1f} {compl:>9.1f} "
              f"{direct - compl:>8.1f} {best:>9.1f} {condtxt} {brack}")


if __name__ == "__main__":
    for n in (256, 1024, 4096):
        for rho in (0.5, 0.25):
            report(n, rho)
