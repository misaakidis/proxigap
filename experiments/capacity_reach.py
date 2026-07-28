"""How close to the capacity radius (n-k)/n does the PACKING bound reach?

`Proxigap/Domain/WorstCase.lean: listSize_mul_choose_le` gives, for EVERY
received word, `|Lambda(delta = (n-m)/n)| * C(m,k) <= C(n,k)`.  So the radius
`(n-m)/n` is admissible as soon as

        C(n,k)  <=  eps* * |F| * C(m,k) .

At `m = k` this is the capacity radius `(n-k)/n` and the condition is
`C(n,k) <= eps*|F|`, which `PerCode.capacity_admissible_iff` shows is an EXACT
iff (the list there is exactly C(n,k), by the word `x -> x^k`).  This script
asks how far the bound reaches for the codes where that fails.

All arithmetic in log2 via lgamma; exact `comb` used as a cross-check for small n.
"""
from math import lgamma, log2, comb, sqrt

EPS_EXP = 128           # eps* = 2^-128
LOG2E = 1.4426950408889634

def lg_choose(n, k):
    if k < 0 or k > n:
        return float("-inf")
    if k == 0 or k == n:
        return 0.0
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) * LOG2E

def pack_j(n, k, Fexp):
    """largest j = n-m with (n-m)/n admissible by packing; None if none."""
    budget = Fexp - EPS_EXP            # log2(eps*|F|)
    target = lg_choose(n, k)
    lo, hi = k, n                      # m ranges over [k, n]; condition is monotone in m
    # condition: lg C(n,k) - lg C(m,k) <= budget, easier as m grows
    if target - lg_choose(n, k) > budget and False:
        pass
    m = None
    while lo <= hi:
        mid = (lo + hi) // 2
        if target - lg_choose(mid, k) <= budget:
            m, hi = mid, mid - 1
        else:
            lo = mid + 1
    return None if m is None else n - m

def johnson_j(n, k):
    """largest integer j with j/n <= 1 - sqrt(k/n)."""
    j = int(n - sqrt(k * n))
    while j > 0 and (n - j) ** 2 < k * n:
        j -= 1
    while (n - j - 1) ** 2 >= k * n:
        j += 1
    return j

# cross-check lg_choose against exact comb
for n, k in [(16, 8), (64, 32), (128, 64), (200, 100)]:
    assert abs(lg_choose(n, k) - log2(comb(n, k))) < 1e-6, (n, k)

def row(n, k, Fexp):
    capj, pj, jj = n - k, pack_j(n, k, Fexp), johnson_j(n, k)
    if pj is None:
        return f"{n:>8} {k:>8} {capj/n:>8.4f} {'--':>8} {jj/n:>8.4f}   packing gives nothing"
    tag = ("AT CAPACITY" if pj == capj else
           "past Johnson" if pj > jj else "below Johnson")
    return (f"{n:>8} {k:>8} {capj/n:>8.4f} {pj/n:>8.4f} {jj/n:>8.4f}"
            f"   gap to cap {(capj-pj)/n:>7.4f}   {tag}")

for Fexp in (256, 192, 160):
    print(f"\n=== rho = 1/2,  |F| = 2^{Fexp},  eps* = 2^-128  "
          f"(budget eps*|F| = 2^{Fexp-EPS_EXP}) ===")
    print(f"{'n':>8} {'k':>8} {'cap δ':>8} {'pack δ':>8} {'John δ':>8}")
    for v in range(4, 21):
        n = 2 ** v
        print(row(n, n // 2, Fexp))

print("\n=== fine sweep across the capacity threshold (rho = 1/2, |F| = 2^256) ===")
prev = None
for n in range(96, 560, 4):
    k = n // 2
    capj, pj = n - k, pack_j(n, k, 256)
    at = (pj == capj)
    if prev is not None and prev != at:
        print(f"  --- capacity reachable up to n = {n-4}, lost at n = {n} ---")
    prev = at
    if n % 32 == 0 or abs(n - 128) <= 8 or abs(n - 136) <= 8:
        print("  " + row(n, k, 256))

print("\n=== where does packing stop beating Johnson? (rho = 1/2, |F| = 2^256) ===")
prev = None
for n in range(128, 4096, 4):
    k = n // 2
    pj, jj = pack_j(n, k, 256), johnson_j(n, k)
    better = pj is not None and pj > jj
    if prev is not None and prev != better:
        print(f"  --- packing beats Johnson up to n = {n-4}, loses from n = {n} ---")
        break
    prev = better

print("\n=== other rates, |F| = 2^256 ===")
for rho_num, rho_den in [(1, 4), (1, 2), (3, 4), (7, 8)]:
    print(f"\n  rho = {rho_num}/{rho_den}")
    print(f"  {'n':>8} {'k':>8} {'cap δ':>8} {'pack δ':>8} {'John δ':>8}")
    for v in range(4, 13):
        n = 2 ** v
        k = n * rho_num // rho_den
        if k == 0:
            continue
        print("  " + row(n, k, 256))
