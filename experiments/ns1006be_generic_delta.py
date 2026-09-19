"""delta* as a function of the prime, in Proth form p = k 2^v + 1.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 65.   n = 2^20, rate 1/2, eps* = 2^-128.
  alias threshold  a0(p): first rung at which the expected number of alias certificates of a random line, C(n, N-a) p^(1-a), drops below 1
  census staircase: at rungs a in (M/2, M] the structured census lives on the folded circle of size nh = n/M.  Proxies:  T9(nh) = (2^nh - C(nh, nh/2))/2  (the foldable bound of section 25)
                    and  known(nh) = 1.35 C(nh, nh/2 - 2)  (the extremal family known at nh = 128; used as a proxy for other nh)
  a*(p) = M + 1 for the smallest power of two M whose census is below the budget  log2 p - 128.
CONDITIONAL on the census being the truth (Step B); the table shows how the two thresholds move with p, and that both tend to capacity as k -> infinity."""
import math
n = 2 ** 20; N = n // 2
def lb(a, b): return (math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)) / math.log(2)
def a0(lp):
    lo, hi = 1, N - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if lb(n, N - mid) - (mid - 1) * lp < 0: hi = mid
        else: lo = mid + 1
    return lo
def T9(nh): return nh - 1 + math.log2(1 - 2 ** (lb(nh, nh // 2) - nh))
def known(nh): return lb(nh, nh // 2 - 2) + math.log2(1.35)
if __name__ == "__main__":
    print(" log2 p    budget |  a0 (aliases)   n/log2p |  M by T9   M by known-census proxy |  a* (proxy)   delta* = 1/2 - a*/n    1/(log2 p - 128)")
    for lp in (200.0, 254.857, 254.9, 256.0, 320.0, 384.0, 512.0, 1024.0, 4096.0):
        B = lp - 128; Ms = {}
        for name, c in (("T9", T9), ("known", known)):
            M = 2
            while c(n // M) > B: M *= 2
            Ms[name] = M
        astar = Ms["known"] + 1
        print(f"{lp:8.3f} {B:9.3f} | {a0(lp):8d} {n / lp:12.1f} | {Ms['T9']:8d} {Ms['known']:12d}            | {astar:8d} {0.5 - astar / n:18.6f} {1 / B:18.6f}")
    print("\nProth form p = k 2^v + 1 on mu_32 (section 54 data): accident sheets per record vs h/p ~ 1/(2k):")
    for p, tot in ((97, 15648), (193, 6656), (257, 6368), (449, 3200), (641, 1504)):
        print(f"    p={p}  k={(p - 1) // 32:3d}   measured {tot / 99150:.4f}   1/(2k) = {16 / (p - 1):.4f}")
