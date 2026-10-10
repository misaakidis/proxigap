"""o026ht -- the tier decomposition of the certificate: tiers interact only at ties, so the tier law bounds the excess (framework section 79).

Setting (o026gx): the certificate of N chiral points is, to more than one turn below its energy floor, the sum over five-point committees S of
t_S = G_5(S) prod_{k not in S} (x_k^-2 - x_k^2), each of depth exactly 4N + n + E(S).  Group the committees by energy into tiers; for a tier at
energy E with c committees let d_E = v(sum of its terms) - (4N + n + E), its own cancellation.  E' = E - E_min, floor = 4N + n + E_min,
excess = v(G) - floor.  Tier law: the energy gap E'_odd to the first tier with an odd number of committees.
Claims (every configuration checked has the expansion valid to the certificate's depth, v(G - sum) > v(G)).
  (1) [T] odd tiers never cancel: d_E = 0 whenever c is odd (residue field F_2).
  (2) [T] even tiers cancel by a multiple of 8, d_E in {8, 16, ..., 200} in the data: 8 is the quantum (the "coherence length" of the
          quasi-phase-matching picture) but not the step; the guess "exactly one coherence length per even tier" is false.
  (3) [T] tiers interact only at ties: whenever min over tiers of (E' + d_E) is attained by one tier, excess = that minimum.
  (4) [P given (1), (3)] / [T] hence, away from ties, excess <= E'_odd: the tier law is an upper bound on the excess.
  (5) [T] ties are the only exceptions: when two tier sums reach the same depth they cancel and the excess lies strictly deeper.  Named, at
          level 64: (21, 45, 61, 69, 77, 97, 101), the cheapest tier (4 committees, d = 32) ties with the single committee at E' = 32 and the
          excess is 48, the next tier sum; (29, 49, 69, 73, 77, 109, 125), the cheapest tier (d = 64) ties with the tier at E' = 16 (d = 48)
          and the excess is 72, one quantum below the tie.
  (6) [T] birth-level transients (toolkit section 42 correction) sit on ties: all 20 transients of the scratch scan of birth level 64
          (seven points, E_min = 88) have a tie between tier sums at levels 64 and 128; the 40 non-transient E_min = 88 configurations have no
          tie; a tie does not force a transient (18 of 20 sampled configurations with stable excess 72 tie).  The largest rise is +48 (52 -> 100
          in tie excess), below one turn of the birth level.  Named: (9, 25, 29, 41, 57, 61, 65) 80 -> 96, (29, 65, 77, 97, 109, 117, 125)
          96 -> 80, and (29, 33, 37, 41, 69, 85, 117) tying with excess 72 at both levels.
  (7) [T] [X] on the reduction "(a) the gap E'_odd <= n + c" of section 79: the gap to the first odd tier is not one turn plus a constant.
          (33, 77, 81, 129, 193, 197, 225), born at level 128: E'_odd = 224 (1.75 turns), excess 96, set by a two-committee even tier at
          E' = 32 cancelling by 64.  (29, 33, 77, 157, 185, 349, 477), born at level 256: E'_odd = 448, excess 128, set by a two-committee
          tier at E' = 64 cancelling by 64.  Scratch search (energies only): largest gaps 224 at level 128 and 480 (1.88 turns) at level 256.
          The tier law is a valid bound away from ties but too weak; the excess is set by even tier sums.
Samples here: 200 seven-point configurations at level 32, 200 seven- and 40 nine-point at level 64, 40 seven-point at level 128.
Longer scratch run (2026-10-10, 111 s): 400 + 400 + 80 + 120 configurations, (1) in 1740/1740 odd tiers, (3) in 992/992 unique minima,
(4) with no violation, ties in 8 of the 400 seven-point configurations at level 64 and nowhere else.
Runtime: about 60 s.
"""
import itertools
import sys
import time
from collections import Counter, defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gw_square_class import admissible  # noqa: E402
from o026gx_committee_expansion import energy, weight  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402


def tiers_of(C, ks):
    n, N = C.n, len(ks)
    G = C.G(list(ks))
    sums, counts, tot = defaultdict(lambda: [0] * n), Counter(), [0] * n
    for S in itertools.combinations(ks, 5):
        t = C.mul(C.G(list(S)), weight(C, ks, S))
        E = energy(S, n)
        counts[E] += 1
        sums[E] = C.add(sums[E], t)
        tot = C.add(tot, t)
    vG = C.val(G)
    vR = C.val(C.sub(G, tot))
    assert vR is None or vR > vG, ("expansion not valid to the depth", ks)
    Emin = min(counts)
    rows = [(E - Emin, counts[E], C.val(sums[E]) - (4 * N + n + E)) for E in sorted(counts)]
    return vG - (4 * N + n + Emin), rows


def check(C, ks, stats):
    excess, rows = tiers_of(C, ks)
    for E1, c, d in rows:
        if c % 2:
            assert d == 0, ("claim 1", ks, E1, c, d)
        else:
            assert d >= 8 and d % 8 == 0, ("claim 2", ks, E1, c, d)
            stats["even d"][d] += 1
    reach = [E1 + d for E1, c, d in rows]
    m = min(reach)
    odd = [E1 for E1, c, d in rows if c % 2]
    law = min(odd) if odd else None                       # nine points: C(9, 5) = 126 committees, all tiers can be even
    if reach.count(m) == 1:
        assert excess == m, ("claim 3", ks, excess, m)
        if law is None:
            stats["no odd tier"][True] += 1
        else:
            assert excess <= law, ("claim 4", ks, excess, law)
        stats["unique"][True] += 1
    else:
        assert excess > m, ("claim 5", ks, excess, m)
        stats["unique"][False] += 1
    return excess, rows


if __name__ == "__main__":
    t0 = time.time()
    stats = defaultdict(Counter)
    jobs = ((32, [ks for ks in admissible(range(1, 64, 4), 32, 7)][:200]),
            (64, random_configs(64, 7, 200, 777)),
            (64, random_configs(64, 9, 40, 779)),
            (128, random_configs(128, 7, 40, 781)))
    for n, cfgs in jobs:
        C = Cyc(n)
        for ks in cfgs:
            check(C, ks, stats)
        print(f"level {n}, {len(cfgs)} configurations of {len(cfgs[0])} points: claims 1-5 hold [{time.time() - t0:.0f} s]")
    print(f"(2) even-tier cancellations seen: {sorted(stats['even d'])}; (3) unique minima {stats['unique'][True]}, ties {stats['unique'][False]}; (4) vacuous (no odd tier) {stats['no odd tier'][True]}")
    assert max(stats["even d"]) > 8 and 8 in stats["even d"]
    C = Cyc(64)
    ex, rows = check(C, (21, 45, 61, 69, 77, 97, 101), stats)
    assert ex == 48 and rows[0] == (0, 4, 32) and (32, 1, 0) in rows
    ex, rows = check(C, (29, 49, 69, 73, 77, 109, 125), stats)
    assert ex == 72 and rows[0] == (0, 4, 64) and (16, 2, 48) in rows
    print("(5) ties at level 64: (21, 45, 61, 69, 77, 97, 101) tie at 32 -> excess 48; (29, 49, 69, 73, 77, 109, 125) tie at 64 -> excess 72")
    C128 = Cyc(128)

    def tie_and_excess(C, ks):
        ex, rows = tiers_of(C, ks)
        reach = [E1 + d for E1, c, d in rows]
        return ex, reach.count(min(reach)) > 1

    for ks, ex64, ex128 in (([9, 25, 29, 41, 57, 61, 65], 80, 96), ([29, 65, 77, 97, 109, 117, 125], 96, 80)):
        assert tie_and_excess(C, ks) == (ex64, True) and tie_and_excess(C128, ks) == (ex128, True), ("claim 6", ks)
    assert tie_and_excess(C, [29, 33, 37, 41, 69, 85, 117]) == (72, True) and tie_and_excess(C128, [29, 33, 37, 41, 69, 85, 117]) == (72, True)
    print("(6) birth-level transients sit on ties: (9, 25, 29, 41, 57, 61, 65) 80 -> 96 and (29, 65, 77, 97, 109, 117, 125) 96 -> 80 tie at "
          "levels 64 and 128; (29, 33, 37, 41, 69, 85, 117) ties at both levels with excess 72 unchanged")
    for n, ks, gap, ex, row in ((128, (33, 77, 81, 129, 193, 197, 225), 224, 96, (32, 2, 64)),
                                (256, (29, 33, 77, 157, 185, 349, 477), 448, 128, (64, 2, 64))):
        excess, rows = tiers_of(Cyc(n), ks)
        assert min(E1 for E1, c, d in rows if c % 2) == gap and excess == ex and row in rows, ("claim 7", n, ks, excess, rows)
        reach = [E1 + d for E1, c, d in rows]
        assert reach.count(min(reach)) == 1 and min(reach) == ex
    print("(7) [X] gap to the first odd tier is not n + c: 224 at level 128 (excess 96) and 448 at level 256 (excess 128), set by even tiers")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
