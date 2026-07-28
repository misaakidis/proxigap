"""What the prize budget buys at the two ends of the bracket.

UPPER end (Proxigap/Domain/FirstMoment.lean): the certified gap to capacity is
t_max/n with C(n,k+t) > 2^{(Q-128)+Qt}, so the budget determines it completely
and the gain tends to 1/Q = 1/log2|F|.

LOWER end (Proxigap/Domain/Lower.lean): Johnson certifies delta iff

    (1 - K) - delta  <=  B * ((1 - delta)^2 - K),     K = (k-1)/n,  B = eps*|F|

and `johnson_certifies_lt_radius` proves this forces (1-delta)^2 > K for EVERY
B, i.e. the budget can never reach the Johnson radius 1 - sqrt(K).
`johnson_excess_ge` bounds the shortfall below by ((1-K)-delta)/B.

This script measures whether the budget moves the certified GRID index at all.
Exact rational arithmetic - the effect is around 2^-128 and floats cannot see it.
"""
from fractions import Fraction as Fr

def ideal_index(n, k):
    """largest i with (1 - i/n)^2 > (k-1)/n  -- the Johnson radius, on the grid."""
    K = Fr(k - 1, n)
    lo, hi, best = 0, n, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if (1 - Fr(mid, n)) ** 2 > K:
            best, lo = mid, mid + 1
        else:
            hi = mid - 1
    return best

def certified_index(n, k, B):
    """largest i with (1-K) - i/n <= B * ((1-i/n)^2 - K)."""
    K = Fr(k - 1, n)
    lo, hi, best = 0, n, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        d = Fr(mid, n)
        if (1 - K) - d <= B * ((1 - d) ** 2 - K):
            best, lo = mid, mid + 1
        else:
            hi = mid - 1
    return best

B = Fr(2) ** 128          # eps* * |F| at |F| = 2^256
print("rho = 1/2, eps*|F| = 2^128.  Johnson radius index vs the index the budget certifies:")
print(f"{'n':>9} {'ideal i':>10} {'certified i':>12} {'diff':>6} {'ideal delta':>12} {'certified delta':>16}")
same = True
for v in range(4, 21):
    n, k = 2 ** v, 2 ** (v - 1)
    a, b = ideal_index(n, k), certified_index(n, k, B)
    if a != b:
        same = False
    print(f"{n:>9} {a:>10} {b:>12} {a-b:>6} {float(Fr(a,n)):>12.6f} {float(Fr(b,n)):>16.6f}")
print()
print("identical at every n" if same else "the budget moved the index somewhere")

print()
print("how small does the budget have to get before it moves the index? (n = 2^20)")
n, k = 2 ** 20, 2 ** 19
ideal = ideal_index(n, k)
for e in (128, 64, 32, 16, 8, 4, 2, 1, 0):
    b = certified_index(n, k, Fr(2) ** e)
    print(f"   eps*|F| = 2^{e:<4}  certified i = {b:>7}   (ideal {ideal}, deficit {ideal-b})")

print()
print("CONTRAST -- the same budget on the UPPER end (gap to capacity, in units of 1/n):")
from math import lgamma
LOG2E = 1.4426950408889634
def lg_choose(n, k):
    if k < 0 or k > n: return float('-inf')
    if k == 0 or k == n: return 0.0
    return (lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1)) * LOG2E
Q = 256
for v in (10, 16, 20):
    n, k = 2 ** v, 2 ** (v - 1)
    t = 0
    while k + t <= n and lg_choose(n, k + t) > (Q - 128) + Q * t:
        t += 1
    t -= 1
    print(f"   n = 2^{v:<3}  gap to capacity = {t} steps = {t/n:.6f}   "
          f"(budget-determined; -> 1/{Q})")
print()
print("So: the budget is worth 1/256 of radius at the top of the bracket and")
print("less than one grid step -- in fact nothing at all -- at the bottom.")
