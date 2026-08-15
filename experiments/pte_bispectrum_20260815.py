#!/usr/bin/env python3
"""THE BISPECTRUM PROBE -- the first THREE-POINT statistic in the programme.

WHY.  Every null this programme has measured on the sporadic sector is a TWO-POINT statistic:
Round 25's fold-alignment profile, the corpus's homometry test (0/62), R34's level energies,
R37's tau and sigma^2(R).  Two-point statistics are exactly what homometric structures share --
that is the definition of homometry -- so five nulls at two points are one null, not five.

Crystallographers meet this every time they work with a disordered phase, and their answer is
the TRIPLET INVARIANT: the Sigma_2 relationship and the tangent formula of direct methods
(Karle-Hauptman 1950, Nobel 1985) are built on the triple product

    B(j,k) := Fhat(j) Fhat(k) conj(Fhat(j+k)),

the bispectrum.  Its phase, the triplet phase invariant Phi_3 = arg B, is invariant under
translation of the configuration and carries the phase information the power spectrum loses.
Cochran's distribution says Phi_3 concentrates near 0 for atomic structures, with strength
growing in the normalised amplitudes -- so the control must be a RANDOM SUBSET OF THE SAME
SIZE, never the uniform distribution.

WHAT THE BAND DOES.  Fhat(r) = 0 for r in the band forces B(j,k) = 0 on every triangle with a
side in the band -- a large set of FORCED zeros carrying no information.  All the content is on
triangles that AVOID the band, and that is what this probe measures.

STATISTICS, per class (sporadic / crystal / random control of matched size):
  bicoh   mean bicoherence |B(j,k)| / (|F(j)||F(k)||F(j+k)|) in [0,1] over band-avoiding
          triangles -- the normalised triple-product magnitude.
  cos3    mean cos(Phi_3) over band-avoiding triangles -- the Cochran statistic.  A structure
          with triplet phase concentration has cos3 > 0 well beyond the control.
  |cos3|  mean |cos(Phi_3)|, insensitive to the sign convention.
  zero    fraction of triangles with B = 0 (the forced ones, as a consistency check).

REGISTERED PREDICTION, before running: given five two-point nulls, either the bispectrum nulls
too -- in which case the sporadic sector is structureless to third order and the case hardens --
or it does not, in which case this is the first structure ever found in that sector.

Run:  python3 experiments/pte_bispectrum_20260815.py
"""
import cmath
import functools
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pte_bench_20260815 import Pair, census, is_block_pair, primes_1_mod_n  # noqa: E402

print = functools.partial(print, flush=True)


def dft(F, n):
    return [sum(F[i] * cmath.exp(2j * cmath.pi * i * k / n) for i in range(n))
            for k in range(n)]


def bispectrum_stats(F, n, w, eps=1e-9):
    """Bicoherence and triplet-phase statistics over band-avoiding triangles."""
    Fh = dft(F, n)
    band = set()
    for r in range(1, w + 1):
        band.add(r % n)
        band.add((-r) % n)
    band.add(0)
    bic, cos3, acos3, nz, tot = [], [], [], 0, 0
    for j in range(1, n):
        for k in range(j, n):
            s = (j + k) % n
            tot += 1
            if j in band or k in band or s in band:
                nz += 1
                continue
            B = Fh[j] * Fh[k] * Fh[s].conjugate()
            den = abs(Fh[j]) * abs(Fh[k]) * abs(Fh[s])
            if den < eps:
                continue
            bic.append(abs(B) / den)
            ph = cmath.phase(B)
            cos3.append(math.cos(ph))
            acos3.append(abs(math.cos(ph)))
    if not bic:
        return None
    return (sum(bic) / len(bic), sum(cos3) / len(cos3), sum(acos3) / len(acos3),
            nz / tot, len(bic))


def main():
    print("THE BISPECTRUM PROBE -- first three-point statistic on the sporadic sector")
    print("registered prediction: either it nulls like the five two-point probes, or it is the")
    print("first structure ever found there.")
    print()
    rnd = random.Random(23)
    for (n, w, a) in [(16, 2, 4), (16, 3, 6), (32, 3, 4), (32, 2, 4)]:
        for p in primes_1_mod_n(n, n, 300):
            try:
                prs = census(n, w, a, p)
            except (ValueError, MemoryError):
                continue
            spor = [P for P in prs if not is_block_pair(P)]
            blk = [P for P in prs if is_block_pair(P)]
            if len(spor) < 8:
                continue
            ctrl = []
            for _ in range(300):
                S = rnd.sample(range(n), 2 * a)
                ctrl.append(Pair(n, w, S[:a], S[a:]))
            print(f"=== n={n} w={w} a={a} p={p}   "
                  f"sporadic {len(spor)}  crystal {len(blk)}  random {len(ctrl)}")
            print(f"   {'class':>9} {'bicoh':>8} {'cos3':>9} {'|cos3|':>8} "
                  f"{'forced-0 frac':>14} {'triangles':>10}")
            res = {}
            for tag, ps in (("sporadic", spor), ("crystal", blk), ("random", ctrl)):
                if not ps:
                    continue
                rows = [bispectrum_stats(P.F, n, w) for P in ps]
                rows = [r for r in rows if r]
                if not rows:
                    continue
                m = [sum(r[i] for r in rows) / len(rows) for i in range(4)]
                res[tag] = m
                print(f"   {tag:>9} {m[0]:>8.4f} {m[1]:>9.4f} {m[2]:>8.4f} "
                      f"{m[3]:>14.3f} {rows[0][4]:>10}")
            if "sporadic" in res and "random" in res:
                s, r = res["sporadic"], res["random"]
                print(f"   sporadic/random:  bicoh {s[0]/r[0]:.4f}   "
                      f"cos3 {s[1]:.4f} vs {r[1]:.4f}   |cos3| {s[2]/r[2]:.4f}")
            print()
            break


if __name__ == "__main__":
    main()
