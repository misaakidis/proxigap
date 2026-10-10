"""o026hw -- the carry chain crossing one octave boundary: content excess versus order excess, and the combinatorial gap to the first odd tier
(framework section 82).

Theorem C: v(G) = n * content + order, order < n.  Writing the floor 4N + n + E_min = n c0 + o0 likewise, the excess is n (content - c0) + (order - o0):
a content excess (wraps of the digit helix of section 81, octave boundaries crossed) and an order excess in (-n, n).
Claims.
  (1) [T] level 64, all 11440 seven-point class sets (one lift): content excess 0 for 9776 sets, 1 for 1656, 2 for 8; the content-2 sets are the
          deep tail (total excess 80 to 112) and all contain a quarter-turn couple; all 1024 couple-free sets have content excess 0.  Level 128, 1000 seven-point samples: content excess <= 1
          throughout, with order excess <= 8 whenever the wrap is crossed (total excess <= n + 8 in the sample).
  (2) [T] the combinatorial gap from E_min to the first tier with an odd committee count, a function of the dyadic tree alone: at level 64 (N = 7, all
          class sets) the maximum is 96 = n + 32 and 31.3% have gap 0 (odd cheapest tier); at level 128 (N = 7, 20000 samples) the maximum is at
          least 200 and 34% have gap 0; for N = 9 some class sets have no odd tier at all (80 of 11440 at level 64).  Since the census maximum of the
          excess at conductor 256 is 144 (toolkit section 40), the gap to the first odd tier is NOT the bound: when the gap is large the even tiers'
          own cancellation d_E is small, and the excess is min over tiers of (E - E_min + d_E) (peer section 79).
  (3) [D] hence "the carry chain crosses at most one octave boundary" is, in the data at level 128, the statement content excess <= 1, and it is
          decided by the smallest (E - E_min + d_E), not by the parity structure alone: the open bound is on the own cancellation of even tier sums.
Runtime: about 2 min.
"""
import itertools
import math
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def content_order(C, ks):
    n = C.n
    c_e = C.G(list(ks))
    g = 0
    for x in c_e:
        g = math.gcd(g, x)
    c = v2(g)
    M = [e for e in range(n) if (c_e[e] >> c) & 1]
    o = min(k for k in range(n) if sum(1 for e in M if (k & ~e) == 0) % 2 == 1)
    return c, o


def split(C, ks):
    n, N = C.n, len(ks)
    c, o = content_order(C, ks)
    floor = 4 * N + n + min(energy(S, n) for S in itertools.combinations(ks, 5))
    c0, o0 = divmod(floor, n)
    assert n * c + o - floor == n * (c - c0) + (o - o0)
    return c - c0, o - o0


def gap(ks, n):
    Es = Counter(energy(S, n) for S in itertools.combinations(ks, 5))
    Emin = min(Es)
    odd = [E for E, c in Es.items() if c % 2 == 1]
    return (min(odd) - Emin) if odd else None


def claim_1():
    n = 64
    C = Cyc(n)
    tab = Counter()
    for cls in itertools.combinations(range(1, n, 4), 7):
        dc, do_ = split(C, list(cls))
        couple = any((a - b) % n == n // 2 for a, b in itertools.combinations(cls, 2))
        tab[(dc, couple)] += 1
        if dc == 2:
            assert couple and 80 <= 2 * n + do_ <= 112, (cls, do_)
    assert tab == {(0, True): 8752, (1, True): 1656, (0, False): 1024, (2, True): 8}, tab
    C128 = Cyc(128)
    rng = random.Random(82)
    worst = (-1, -200)
    for _ in range(1000):
        ks = sorted(rng.sample(range(1, 128, 4), 7))
        dc, do_ = split(C128, ks)
        assert dc <= 1 and (dc == 0 or do_ <= 8), (ks, dc, do_)
        worst = max(worst, (dc, do_))
    return dict(tab), worst


def claim_2():
    out = {}
    g64 = Counter(gap(list(cls), 64) for cls in itertools.combinations(range(1, 64, 4), 7))
    assert max(k for k in g64 if k is not None) == 96 and None not in g64
    out[(64, 7)] = (96, round(g64[0] / sum(g64.values()), 3))
    g64_9 = Counter(gap(list(cls), 64) for cls in itertools.combinations(range(1, 64, 4), 9))
    assert g64_9[None] == 80
    out[(64, 9)] = ("no odd tier in 80 of 11440",)
    rng = random.Random(1282)
    g128 = Counter(gap(rng.sample(range(1, 128, 4), 7), 128) for _ in range(20000))
    mx = max(k for k in g128 if k is not None)
    assert mx >= 200 and abs(g128[0] / 20000 - 0.34) < 0.02, (mx, g128[0])
    out[(128, 7)] = (mx, round(g128[0] / 20000, 3))
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    tab, worst = claim_1()
    print(f"(1) level 64 content excess (dc, has couple) -> count: {tab}; level 128 (1000 samples): content excess <= 1, worst (dc, do) = {worst}")
    print(f"(2) gap to the first odd tier: {claim_2()} (max gap 96 = n + 32 at 64, >= 200 at 128, versus census maximum excess 144 at 128)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
