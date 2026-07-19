"""Third moment of the gas: pairwise-disjoint TRIPLES with equal E_w.

The pair statistic (gas_correct_condensate.py, gas_s64.py) says the accidental
part is annealed in VARIANCE at s=32,64.  (K) is an l-infinity statement, so the
next constraint on the tail is the third moment:

    T_j = #{ (A,B,C) pairwise disjoint j-sets : E_w(A) = E_w(B) = E_w(C) }

annealed prediction (two independent matching conditions, each 1/p^w):

    E[T_j] = C(s,j) C(s-j,j) C(s-2j,j) / (6 p^{2w})

CONDENSATE SPLIT, same char-0 signature as before: a triple is called GAS only if
no two of its members share a char-0 signature (i.e. every one of the three
pairwise matches is accidental).  Triples containing a structural pair are
reported separately -- they are condensate, not gas.

ORBIT UNITS, applied from the start this time.  mu_s acts on triples as it does
on subsets and fibers (Rigidity.fiber_card_twist), so triple-collisions arrive in
clumps of s.  The effective sample size is T/s, and the error bar is
sqrt(expected/s) -- NOT sqrt(expected).  Getting this wrong at the pair level
turned a 1.9-sigma fluctuation into an apparent 15-sigma anomaly.

VERDICT RULE (fixed in advance): gas/annealed within ~2 sigma in ORBIT units, at
both scales and across p  ->  gas is annealed at third order too.  A systematic
positive excess would be the first sign of a heavy tail, which is what would
actually bear on l-infinity.
"""

import itertools
import math
from collections import defaultdict

from sympy import primitive_root


def signature(A, s, w):
    half = s // 2
    out = bytearray(b"\x80" * (w * half))
    for idx, i in enumerate(range(1, w + 1)):
        base = idx * half
        for a in A:
            k = (i * a) % s
            if k < half:
                out[base + k] += 1
            else:
                out[base + k - half] -= 1
    return bytes(out)


def triples(p, s, w, j):
    g = primitive_root(p)
    z = pow(g, (p - 1) // s, p)
    mu = [pow(z, e, p) for e in range(s)]
    pw = [[pow(a, i, p) for i in range(1, w + 1)] for a in mu]
    buckets = defaultdict(list)
    for A in itertools.combinations(range(s), j):
        key = [0] * w
        for a in A:
            r = pw[a]
            for i in range(w):
                key[i] += r[i]
        mask = 0
        for a in A:
            mask |= 1 << a
        buckets[tuple(k % p for k in key)].append((mask, signature(A, s, w)))

    tot = gas = 0
    for lst in buckets.values():
        if len(lst) < 3:
            continue
        for (ma, sa), (mb, sb), (mc, sc) in itertools.combinations(lst, 3):
            if (ma & mb) or (ma & mc) or (mb & mc):
                continue
            tot += 1
            if sa != sb and sa != sc and sb != sc:
                gas += 1
    return tot, gas


def main():
    print("Third moment of the gas: pairwise-disjoint triples, char-0 split.")
    print("Reported in ORBIT units (/s), sigma = sqrt(expected/s).\n")
    print(f"{'s':>4} {'p':>6} {'j':>2} {'T':>8} {'gas':>8} {'ann':>10} "
          f"{'gasO':>8} {'annO':>8} {'sigma':>7} {'dev':>7}")
    for s, ps, w, j in [(32, [97, 193, 449], 2, 4),
                        (64, [449, 1153, 2689], 2, 4)]:
        for p in ps:
            if p % s != 1:
                continue
            tot, gas = triples(p, s, w, j)
            ann = (math.comb(s, j) * math.comb(s - j, j) * math.comb(s - 2 * j, j)
                   / (6.0 * p ** (2 * w)))
            gasO, annO = gas / s, ann / s
            sig = math.sqrt(annO) if annO > 0 else float("nan")
            dev = (gasO - annO) / sig if sig and sig == sig and sig > 0 else float("nan")
            print(f"{s:4d} {p:6d} {j:2d} {tot:8d} {gas:8d} {ann:10.1f} "
                  f"{gasO:8.1f} {annO:8.1f} {sig:7.2f} {dev:+7.2f}", flush=True)
        print(flush=True)
    print("|dev| <~ 2 everywhere -> gas annealed at THIRD order as well as second.")
    print("systematic positive dev -> heavy tail; the first thing that would bear")
    print("on the l-infinity statement (K) rather than just the variance.")


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# POSTSCRIPT (result of running the above, then correcting it).
#
# The disjoint-triple statistic T above reported a +5.88 sigma EXCESS at
# (s,p)=(64,449).  THAT WAS AN ARTIFACT OF THE NULL, not a heavy tail.
#
# T counts only PAIRWISE-DISJOINT triples but normalises by the random
# disjoint-triple count, which assumes disjointness is independent of matching.
# It is not: collision separation (|A xor B| > 2w) correlates them.  Measured
# disjoint fraction among colliding triples = 0.518 vs 0.444 random -- a 17%
# enrichment, which is what produced the apparent excess.
#
# Measured directly instead -- all triples in a bucket, against an ORBIT-LEVEL
# null (throw C(s,j)/s orbit-balls into p^w/s orbit-cells; fixed total, so the
# null is multinomial, already slightly under-dispersed vs Poisson):
#
#   s=64 p=449   sum C(k,2)  obs/null = 0.9695   -3.76 sigma
#                sum C(k,3)  obs/null = 0.9185   -3.16 sigma
#   s=32 p= 97   sum C(k,2)  obs/null = 0.9343   -3.01 sigma
#                sum C(k,3)  obs/null = 0.8237   -2.60 sigma
#
# DEFICITS, not excesses: the fiber distribution is UNDER-DISPERSED -- more
# uniform than random.  Direction matters: under-dispersion means large fibers
# are RARER than annealed, which is evidence in (K)'s FAVOUR, and stronger than
# "annealed".  The suppression is larger at third order than second (0.92 vs
# 0.97, and 0.82 vs 0.93), i.e. the tail is suppressed more than the variance --
# the direction one wants for an l-infinity bound.
#
# HONEST LIMITS: 2.6-3.8 sigma is suggestive, not decisive; two scales, one prime
# each; and the "suppression grows with moment order" reading rests on moments 2
# and 3 only.  My error bars in this session were wrong twice before this
# simulated null, so treat even these with care.
