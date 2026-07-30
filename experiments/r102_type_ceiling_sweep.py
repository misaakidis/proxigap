#!/usr/bin/env python3
"""R102 (task #165) -- the TYPE-CEILING sweep and the sigma-parity check.

R102 proves (see ROUTES sec R102) that at D=2 (equivalently q=1), t=2 the
full-wreath type count of syndrome-matching not-both-full-block pairs is
AT MOST 2, for EVERY even n and EVERY valid prime p:

  (i)  lex-min forces A = {0, 2^a} with a = v2(diff), and 2^a <= n/4 < n/2,
       so the first side's block-shape key is ALWAYS ((0,),(0,)) = ALIGNED;
  (ii) hence at most three keys AL/AL, AL/ST, AL/A1 are possible at all;
  (iii) AL/A1 (both of B's points in the upper half, A's in the lower)
       happens only for B = A + n/2, and at q=1 that forces
       syn(B) = -syn(A), so syn(A) = 0, so A is a full block --
       contradicting sporadicity.  So AL/A1 CANNOT occur, leaving <= 2.

This script (a) re-verifies the exhaustive type count at MANY more (n,p)
cells than #161's four, and (b) records the sigma-parity statistic that
distinguishes the two surviving types.

sigma = the involution x -> x + n/2 on Z/n (the mu_2 / antipodal
symmetry).  For a configuration A, anti(1_A) = 1_A - 1_{sigma A} is the
projection of A's indicator onto the sigma-ANTI-fixed sector.  Its
coefficient sum over any set of coset representatives of <sigma>
(equivalently: (#points of A in [0,n/2)) - (#points in [n/2,n))) is
    +2 or -2  for ALIGNED  (both points in one half)
     0        for STRADDLING (one point in each half).
So ALIGNED vs STRADDLING is literally the anti-fixed-sector coefficient
sum at t=2 -- the t=2 shadow of the R89/R93 sigma-parity decomposition.

Exact integer arithmetic. Run: python3 experiments/r102_type_ceiling_sweep.py
"""
import json
import sys
from itertools import combinations

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, d0, is_block_config)
from experiments.critical_pairs_mod_symmetry import (  # noqa: E402
    agl_group, canonical_full, bits)

OUT_JSON = "/home/user/proxigap/experiments/results_r102_type_ceiling.json"

KEYNAME = {((0,), (0,)): "AL", ((0,), (1,)): "ST", ((1,), (1,)): "A1",
           ((0, 1),): "BL"}


def anti_coeff_sum(S, n):
    """(#points of S in the lower half) - (#points in the upper half);
    = the coefficient sum of anti(1_S) = 1_S - 1_{sigma S} on lower-half
    representatives."""
    m = n // 2
    return sum(1 if x < m else -1 for x in S)


def cell(n, p):
    """exhaustive t=2, q=1 (D=2) type count at (n,p)."""
    assert is_prime(p) and (p - 1) % n == 0
    D = d0(1)
    assert D == 2
    g = order_n_generator(p, n)
    pts = [pow(g, i, p) for i in range(n)]
    by_syn = {}
    for S in combinations(range(n), 2):
        by_syn.setdefault((pts[S[0]] + pts[S[1]]) % p, []).append(S)
    group = agl_group(n)
    keys = {}
    n_block = 0
    n_sporadic = 0
    anti_profile = {}
    for _, v in by_syn.items():
        for A, B in combinations(v, 2):
            if set(A) & set(B):
                continue
            bmA = (1 << A[0]) | (1 << A[1])
            bmB = (1 << B[0]) | (1 << B[1])
            if is_block_config(bmA, n, D) and is_block_config(bmB, n, D):
                n_block += 1
                continue
            n_sporadic += 1
            cf = canonical_full(bmA, bmB, n, group, D)
            lab = "/".join(KEYNAME.get(s, str(s)) for s in cf)
            keys[lab] = keys.get(lab, 0) + 1
            ap = tuple(sorted((abs(anti_coeff_sum(A, n)),
                               abs(anti_coeff_sum(B, n)))))
            anti_profile.setdefault(lab, {})
            k2 = f"|anti|={ap}"
            anti_profile[lab][k2] = anti_profile[lab].get(k2, 0) + 1
    return dict(n=n, p=p, block_pairs_unordered=n_block,
                sporadic_unordered=n_sporadic,
                types=len(keys), key_counts=keys,
                anti_coeff_profile=anti_profile)


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    # cost is O(#sporadic * n * phi(n)) per cell (canonical_agl is a full
    # group minimisation), so n = 128 is deliberately out of scope here --
    # the CEILING is a theorem (see the docstring), this sweep only widens
    # the empirical base for the "exactly 2" (existence) half.
    cells = []
    for n in (8, 16, 32):
        ps = [p for p in range(3, 4000) if is_prime(p) and (p - 1) % n == 0]
        for p in ps[:8]:
            cells.append((n, p))
    for p in (193, 257, 641):
        cells.append((64, p))
    out = []
    print(f"{'n':>5} {'p':>6} {'blockPairs':>11} {'sporadic':>10} "
          f"{'TYPES':>6}  keys")
    for n, p in cells:
        r = cell(n, p)
        out.append(r)
        print(f"{n:>5} {p:>6} {r['block_pairs_unordered']:>11} "
              f"{r['sporadic_unordered']:>10} {r['types']:>6}  "
              f"{sorted(r['key_counts'])}")
    ceiling_ok = all(r["types"] <= 2 for r in out)
    exactly2 = [r for r in out if r["types"] == 2]
    print(f"\n  cells run: {len(out)}   ceiling (<=2) holds: {ceiling_ok}   "
          f"exactly 2: {len(exactly2)}   fewer than 2: "
          f"{[(r['n'], r['p'], r['types']) for r in out if r['types'] < 2]}")
    print(f"  AL/A1 key ever seen: "
          f"{any('AL/A1' in r['key_counts'] for r in out)}")

    print("\n  SIGMA-PARITY: |anti(1_A)| coefficient sums by type "
          "(sample cell n=32 p=193)")
    for r in out:
        if r["n"] == 32 and r["p"] == 193:
            for lab in sorted(r["anti_coeff_profile"]):
                print(f"    {lab:<8} {r['anti_coeff_profile'][lab]}")

    with open(OUT_JSON, "w") as f:
        json.dump(dict(cells=out, ceiling_holds=ceiling_ok), f, indent=1)
    print(f"\nwrote {OUT_JSON}")


if __name__ == "__main__":
    main()
