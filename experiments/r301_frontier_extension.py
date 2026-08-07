#!/usr/bin/env python3
"""R301 -- HOW FAR DOES THE COMPUTABLE FRONTIER MOVE ON THE FIELD-DEGREE AXIS?

Section 5 of r301_reprice_128_2.py re-derived the (128,2) q=1 cost and found
it 0.01 core-hours rather than "outside the budget".  The deliverable this
round owes is BY HOW MANY CELLS the frontier moves, on each of its two axes.
That cannot be answered from one cell: it needs the cost curve along the
degree axis, MEASURED at each rung and extrapolated only with the label
attached (R287: an extrapolation is not a bound).

RUNGS: (n,2) q=1 for n = 32, 64, 128, 256, 512, 1024.  phi = n/2 = 16, 32,
64, 128, 256, 512.

FACTORING HONESTY.  P_max needs the largest ADMISSIBLE prime factor.  Above
n = 128 the values reach 2^192 and beyond, where a hard semiprime cofactor
can defeat Pollard rho.  Any value that resists is recorded as UNFACTORED
and the cell's P_max is reported as a LOWER BOUND with the count of
unfactored residues printed.  A capped search is never reported as exact.

Run: python3 experiments/r301_frontier_extension.py [max_minutes_per_cell]
"""
import sys
import time
from math import comb, log2, gcd
from itertools import combinations

sys.path.insert(0, "/home/user/proxigap")
from experiments.r301_reprice_128_2 import (        # noqa: E402
    witness_norm, is_probable_prime, _sieve)

PRIMES = [
    ("BabyBear",   2 ** 31 - 2 ** 27 + 1),
    ("Mersenne31", 2 ** 31 - 1),
    ("Goldilocks", 2 ** 64 - 2 ** 32 + 1),
    ("BN254-Fr",   21888242871839275222246405745257275088548364400416034343698204186575808495617),
    ("Stark252",   2 ** 251 + 17 * 2 ** 192 + 1),
]

import os
CAP = int(os.environ.get("R301_RHO_CAP", "150000"))   # rho iterations per c
NCS = int(os.environ.get("R301_RHO_CS", "4"))         # distinct c values tried

# THE CAP IS A DECLARED BUDGET, NOT A HIDDEN ONE.  Above n = 128 the ledger
# values reach 2^192 and beyond, where a hard semiprime cofactor defeats
# Pollard rho at any budget this round can afford.  Rather than run
# unboundedly and report whatever came back, the search is CAPPED and every
# value that resists is COUNTED and printed, so a capped cell is graded
# LOWER BOUND and never reported as exact.  The first run of this file used
# CAP = 4e6 / 11 c-values and did not finish (128,2) -> (256,2) inside the
# round; that run's ENUMERATION output is in the transcript and agrees with
# this one exactly on V and on the attained bound.


def rho_capped(n, c, cap):
    x = y = 2
    d = 1
    it = 0
    while d == 1:
        it += 1
        if it > cap:
            return None
        x = (x * x + c) % n
        y = (y * y + c) % n
        y = (y * y + c) % n
        d = gcd(abs(x - y), n)
    return d if d != n else 1     # 1 signals "retry with new c"


def factor_capped(n):
    """Returns (primes, unfactored_composites)."""
    primes, stuck = [], []
    for p in _sieve(100000):
        if p * p > n:
            break
        while n % p == 0:
            primes.append(p)
            n //= p
    if n == 1:
        return primes, stuck
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_probable_prime(m):
            primes.append(m)
            continue
        d = None
        for c in range(1, NCS + 1):
            r = rho_capped(m, c, CAP)
            if r and r != 1:
                d = r
                break
        if d is None:
            stuck.append(m)
            continue
        stack.append(d)
        stack.append(m // d)
    return primes, stuck


def sweep(n, t=2, time_cap=None):
    """Quotiented sweep: 2t-subsets containing 0, all sign-classed splits."""
    k = 2 * t
    vals = set()
    tic = time.time()
    idxsets = [ix for ix in combinations(range(k), t) if 0 in ix]
    cnt = 0
    for S in combinations(range(1, n), k - 1):
        S = (0,) + S
        for Aidx in idxsets:
            A = [S[i] for i in Aidx]
            B = [S[i] for i in range(k) if i not in Aidx]
            N = witness_norm(A, B, n)
            if N:
                vals.add(N)
            cnt += 1
        if time_cap and (cnt & 0xFFFF) == 0 and time.time() - tic > time_cap:
            return vals, cnt, time.time() - tic, False
    return vals, cnt, time.time() - tic, True


def rule(s):
    print("\n" + "=" * 78)
    print(s)
    print("=" * 78)


def main():
    cap_min = float(sys.argv[1]) if len(sys.argv) > 1 else 25.0
    rule("A  THROUGHPUT ALONG THE FIELD-DEGREE AXIS, MEASURED AT EVERY RUNG")
    print("""  A short timed probe at each rung.  This is the quantity R292's cost
  sentence estimated and R289's rule says must be re-derived.  A probe is
  a MEASUREMENT of this implementation on this machine; it is not a claim
  about the cell's intrinsic complexity.
""")
    print(f"  {'cell':>12} {'phi':>5} {'evaluations':>16} {'log2':>7} "
          f"{'norms/s':>11} {'projected':>14}")
    plan = []
    for n in (32, 64, 128, 256, 512, 1024):
        k, t = 4, 2
        total = comb(n - 1, k - 1) * (comb(k, t) // 2)
        tic = time.time()
        cnt = 0
        idxsets = [ix for ix in combinations(range(k), t) if 0 in ix]
        for S in combinations(range(1, n), k - 1):
            S = (0,) + S
            for Aidx in idxsets:
                A = [S[i] for i in Aidx]
                B = [S[i] for i in range(k) if i not in Aidx]
                witness_norm(A, B, n)
                cnt += 1
            if cnt >= 1200:
                break
        el = time.time() - tic
        rate = cnt / el
        proj = total / rate
        pr = (f"{proj:.0f} s" if proj < 3600 else
              f"{proj/3600:.2f} h" if proj < 86400 else f"{proj/86400:.1f} d")
        print(f"  {f'({n},2) q=1':>12} {n//2:>5} {total:>16,} "
              f"{log2(total):>7.2f} {rate:>11,.0f} {pr:>14}")
        plan.append((n, total, rate, proj))
    print()
    print("  THE SCALING, READ OFF THE MEASURED COLUMN (labelled, not fitted")
    print("  into a bound): evaluations grow like n^3 and per-norm cost grows")
    print("  with phi, so the rung-to-rung factor is measured below.")
    for i in range(1, len(plan)):
        f = plan[i][3] / plan[i - 1][3]
        print(f"    ({plan[i-1][0]},2) -> ({plan[i][0]},2):  "
              f"x{f:,.1f} in projected time")

    rule("B  THE RUNGS, RUN AS FAR AS THE BUDGET REACHES")
    results = {}
    for n, total, rate, proj in plan:
        if proj / 60 > cap_min:
            print(f"\n  ({n},2) q=1 : projected {proj/3600:.2f} h > "
                  f"{cap_min:.0f} min cap.  NOT RUN (cost stated above).")
            continue
        print(f"\n  ({n},2) q=1 : projected {proj:.0f} s -- running.")
        vals, cnt, el, complete = sweep(n, 2)
        bound = (4 * 2) ** (n // 4)
        mx = max(vals)
        print(f"    {cnt:,} evaluations in {el:.0f}s; "
              f"distinct nonzero norms V = {len(vals):,}")
        print(f"    max |N| = 2^{log2(mx):.4f} ; R281 bound 2^"
              f"{log2(bound):.0f} ; satisfied {mx <= bound} ; "
              f"attained {mx == bound}")
        assert mx <= bound, "R281 VIOLATED"
        tic = time.time()
        pmax = 0
        stuck_tot = 0
        for N in vals:
            ps, stuck = factor_capped(N)
            stuck_tot += len(stuck)
            for p in set(ps):
                if p % n == 1 and p > pmax:
                    pmax = p
        exact = (stuck_tot == 0)
        print(f"    factored in {time.time()-tic:.0f}s ; "
              f"unfactored composite residues: {stuck_tot}")
        print(f"    P_max({n},2) q=1 = {pmax:,} = 2^{log2(pmax):.4f}"
              f"   [{'EXACT' if exact else 'LOWER BOUND'}]")
        results[n] = (pmax, exact, len(vals), log2(mx))

    rule("C  THE FRONTIER, AND THE CROSSING MARKS")
    print(f"  {'cell':>12} {'log2 P_max':>12} {'grade':>12} {'V':>8} "
          f"{'R281 bound':>11} {'slack':>8}")
    for n in sorted(results):
        pmax, exact, V, mxb = results[n]
        b = (n / 4) * log2(8)
        print(f"  {f'({n},2) q=1':>12} {log2(pmax):>12.4f} "
              f"{'EXACT' if exact else 'LOWER BND':>12} {V:>8,} "
              f"{b:>11.0f} {b - log2(pmax):>8.2f}")
    print()
    print(f"  {'cell':>12} " + " ".join(f"{nm:>11}" for nm, _ in PRIMES))
    for n in sorted(results):
        pmax = results[n][0]
        row = []
        for nm, p in PRIMES:
            if p % n != 1:
                row.append(f"{'n/a':>11}")
            else:
                row.append(f"{'BELOW' if p <= pmax else 'ABOVE':>11}")
        print(f"  {f'({n},2) q=1':>12} " + " ".join(row))
    print()
    print("""  SCOPE FENCE, CARRIED VERBATIM FROM pmax_crossing.py: 'a cell marked
  BELOW is NOT a vulnerability and is not worded as one: BELOW means only
  that THE CUTOFF DOES NOT EXCLUDE a collision at that (cell, prime), and
  whether one exists is a further exact check this file does not perform.'""")


if __name__ == "__main__":
    main()
