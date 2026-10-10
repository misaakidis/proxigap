"""o026ia -- log base 2 counts and bounds the accidents; the exact replacements of e by 2 (toolkit section 43).

Claims.
  (1) [T] counting: over all 11440 seven-point class sets at level 64 (one lift each; couple sets included), log_2 N(excess >= k) decreases by about
          one bit per 8 ticks (one digit pair) from k = 32 on (mean drop per 8 ticks between 0.7 and 1.5 bits), i.e. the tail is a fair coin per
          digit pair; the entropy extrapolation of the maximum (the k at which the count would reach 1) exceeds the observed maximum (by 8 ticks
          with one lift per class set, 120 against 112; by 24 in the 4-lift scan dist64.py, 136 against 112 = n + 48; at conductor 256 by more
          than a turn, about 300 against 144): the wall at the top of the tail is structure, not counting.
  (2) [P] classical / [T]: Stirling in base 2 is Legendre, v_2(n!) = n - s_2(n) (n <= 256); Euler's identity in the fold plane is (1 + i)^2 = 2i, click
          squared is a turn times i; continuous compounding 2-adically gives 1, not e: 3^(2^k) = 1 + 2^(k+2) + ... -> 1 (k <= 10); and the Euler factor
          of zeta at 2, (1 - 2^-s)^-1 = sum_k 2^(-ks), is the geometric fold series (the 2-adic L-function is zeta with it removed).
  (3) [P] the valuation is the base-2 logarithm of size: |x|_2 = 2^(-v(x)), so v = -log_2 |.|_2 counts the factors of 2 exactly; the accidents are counted
          by log_2 with no approximation, and bounded by it only up to the entropy of the family (toolkit section 40).
Runtime: about 2 min.
"""
import itertools
import math
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def claim_1():
    n, N = 64, 7
    C = Cyc(n)
    hist = Counter()
    for cls in itertools.combinations(range(1, n, 4), N):
        ks = list(cls)
        exc = C.val(C.G(ks)) - (4 * N + n + min(energy(S, n) for S in itertools.combinations(ks, 5)))
        hist[exc] += 1
    ks_sorted = sorted(hist)
    cum = {k: sum(c for kk, c in hist.items() if kk >= k) for k in range(0, max(hist) + 8, 8)}
    bits = {k: math.log2(cum[k]) for k in cum if cum[k] > 0}
    drops = [bits[k] - bits[k + 8] for k in range(32, max(bits) - 8 + 1, 8) if k + 8 in bits]
    mean = sum(drops) / len(drops)
    assert 0.7 <= mean <= 1.5, (mean, drops)
    extrap = 32 + 8 * round(bits[32])
    assert extrap >= max(hist) + 8, (extrap, max(hist))
    return dict(sorted(hist.items())), round(mean, 2), extrap, max(hist)


def claim_2():
    for m in range(1, 257):
        assert v2(math.factorial(m)) == m - bin(m).count("1")
    assert (1 + 1j) ** 2 == 2j
    for k in range(1, 11):
        assert pow(3, 2 ** k, 2 ** (k + 3)) == 1 + 2 ** (k + 2)
    s = 2
    assert abs(sum(2 ** (-k * s) for k in range(60)) - 1 / (1 - 2 ** (-s))) < 1e-15


if __name__ == "__main__":
    import time

    t0 = time.time()
    hist, mean, extrap, mx = claim_1()
    print(f"(1) level 64 excess histogram {hist}; mean drop of log2 N(excess >= k) per 8 ticks from k = 32: {mean} bits; entropy extrapolation {extrap} vs observed maximum {mx}")
    claim_2()
    print("(2) v_2(n!) = n - s_2(n); (1 + i)^2 = 2i; 3^(2^k) = 1 + 2^(k+2) mod 2^(k+3) -> 1; Euler factor at 2 = fold series")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
