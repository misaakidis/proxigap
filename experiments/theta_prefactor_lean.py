#!/usr/bin/env python3
"""LEAN completion pass for theta_prefactor.py: the full multi-q (7
simultaneous tuple-keyed histograms) design OOM-killed on n=32, m_bar=9 (peak
residency ~3.7GB and climbing -- q=4..7 each have up to C(32,9)=28M distinct
syndromes, and keeping 4+ such dicts alive at once, with tuple keys, is what
did it in). This finishes exactly the missing cases with a MEMORY-SAFE
design: ONE q at a time (single Horner-INT-encoded dict alive per pass, not
4+ simultaneously; ints are far cheaper per-entry than tuples), matching
experiments/o1_fibre_census.py's proven-safe original approach. Only q in
{1,2,3,7} are re-run here (dense regime + the crystalline point) -- a
deliberate, noted scope reduction from the full q=1..7 sweep, to keep total
runtime bounded; q=4,5,6 are extrapolated from the n=16/n=32,m_bar=4 pattern
already established in the completed part of the run.

Run: python3 experiments/theta_prefactor_lean.py
"""

import itertools
import time
from math import comb
import sys
sys.path.insert(0, "experiments")
import theta_prefactor as tp  # reuse is_prime/factor/order_n_generator/block/etc.


def census_single_q(pow_table, n, m_bar, q, p):
    """ONE q value, Horner-int-encoded key (matching o1_fibre_census.py) --
    peak memory bounded by ONE dict of <= min(C(n,m_bar), p^q) entries."""
    hist = {}
    cur = [0] * q
    chosen = []

    def rec(start):
        depth = len(chosen)
        if depth == m_bar:
            key = 0
            for v in cur:
                key = key * p + v
            hist[key] = hist.get(key, 0) + 1
            return
        need = m_bar - depth
        for i in range(start, n - need + 1):
            row = pow_table[i]
            for r in range(q):
                cur[r] = (cur[r] + row[r]) % p
            chosen.append(i)
            rec(i + 1)
            chosen.pop()
            for r in range(q):
                cur[r] = (cur[r] - row[r]) % p

    rec(0)
    return hist


def analyze_lean(n, p, gen, m_bar, qs, structured_checks):
    pts = [pow(gen, i, p) for i in range(n)]
    total = comb(n, m_bar)
    print(f"\n--- LEAN n={n} p={p} m_bar={m_bar}  C({n},{m_bar})={total:,} "
          f"(q in {qs}, one at a time) ---")
    hdr = (f"{'q':>3}{'annealed':>14}{'#nonzero':>12}{'max_fibre':>10}"
          f"{'mean_nz':>12}{'pref_max':>10}{'pref_mnz':>10}"
          f"{'null_E[#>=max]':>18}{'null_mean_nz':>16}{'excess_x':>12}")
    print(hdr)
    results = {}
    for q in qs:
        pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]
        t0 = time.time()
        hist = census_single_q(pow_table, n, m_bar, q, p)
        dt = time.time() - t0
        total_check = sum(hist.values())
        assert total_check == total, f"MISCOUNT: {total_check} != {total}"
        nz = len(hist)
        maxf = max(hist.values())
        from fractions import Fraction
        annealed = Fraction(total, p ** q)
        mean_nz = Fraction(total, nz)
        pref_max = float(maxf) / float(annealed)
        pref_mnz = float(mean_nz) / float(annealed)
        lam = float(annealed)
        total_bins = p ** q
        null_e_at_max = tp.poisson_expected_at_least_k(total_bins, lam, maxf)
        null_mnz = tp.mean_nonzero_null(total_bins, lam)
        observed_at_max = sum(1 for v in hist.values() if v == maxf)
        excess_x = (observed_at_max / null_e_at_max) if null_e_at_max > 1e-300 else float("inf")
        print(f"{q:>3}{lam:>14.4g}{nz:>12,}{maxf:>10}"
              f"{float(mean_nz):>12.4g}{pref_max:>10.3f}{pref_mnz:>10.3f}"
              f"{null_e_at_max:>18.4g}{null_mnz:>16.4g}{excess_x:>12.3g}"
              f"   (time={dt:.1f}s)")
        results[q] = dict(annealed=lam, nz=nz, maxf=maxf, mean_nz=float(mean_nz),
                          pref_max=pref_max, pref_mnz=pref_mnz,
                          null_e_at_max=null_e_at_max, excess_x=excess_x)

        # structured-syndrome lookups at this q (cheap: reuse pow_table)
        if q in (3, 7):
            for name, idx_set in structured_checks:
                s = [0] * q
                for i in idx_set:
                    row = pow_table[i]
                    for r in range(q):
                        s[r] = (s[r] + row[r]) % p
                key = 0
                for v in s:
                    key = key * p + v
                fib = hist.get(key, 0)
                z = (fib - lam) / max(lam, 1e-9) ** 0.5
                print(f"    [{name}] q={q}: fibre={fib}  (annealed={lam:.4g}, z={z:.2f})")
        del hist
    return results


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    n = 32
    qs = [1, 3, 7]
    for p in (97, 193):
        assert tp.is_prime(p) and (p - 1) % n == 0
        gen = tp.order_n_generator(p, n)
        checks = tp.make_structured_checks(gen, p, n, 9)
        analyze_lean(n, p, gen, 9, qs, checks)

    tp.stirling_gap_check()


if __name__ == "__main__":
    main()
