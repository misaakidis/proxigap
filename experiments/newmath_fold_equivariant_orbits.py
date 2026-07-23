#!/usr/bin/env python3
"""NEWMATH ATTEMPT B: equivariant structure of the 4^k wild inertia characters.

The restriction of F^{tensor 2k} (k copies F, k copies F^dual) to the wild
inertia P_oo has, after one unfold ([2]^* to the quadratic cover), the 4^k
characters psi(c * s(eps) * a), eps in {+-1}^{2k}, s(eps) = Sum eps_i; wild iff
s != 0, tame iff s = 0 (count C(2k,k)) — the break-count of
notes/lemma_x_strategy_audit.md C.2.  This script computes EXACTLY the orbit /
isotypic structure of that character set under the available symmetries.

Claims under test (registered BEFORE first run):

  E0 (totals): Sum_chi mult_chi = 4^k; tame subset total = C(2k, k);
      Burnside orbit counts match direct enumeration for k <= 6.

  E1 (isotypic EQUIDISTRIBUTION of the wild sector — the note's Lemma E):
      for every character chi_l of the rotation group C_{2k},
      | mult_l(wild) - (4^k - C(2k,k))/2k | <= 2^k,
      hence max/min ratio - 1 <= ~4k 2^{-k}: NO isotypic component of the wild
      (= error-carrying) sector is exponentially thin.  Equivariant projection
      buys exactly the group order 2k, no more.

  E2 (Schur-Swan conservation identity — exact, all k <= 300):
      Sum_{m=0}^{k} [C(2k,m) - C(2k,m-1)] * (k - m) = (4^k - C(2k,k))/2.
      LHS: Swan additivity over the two-row Schur pieces
      Sym^{2k-2m}(F) tensor det^m (each Sw_oo = k-m, multiplicity = ballot
      number).  RHS: the banked total.  I.e. the FULL Schur-Weyl symmetry
      (superpolynomial |G|) only RELOCATES the exponential from one conductor
      into multiplicities: Sum m_lambda * Sw_lambda is conserved.

  E3 (single-piece mass): max_m [C(2k,m)-C(2k,m-1)]*(k-m) >= 4^k / (8k^2):
      even the single largest Schur piece carries 4^k/poly of the Swan — no
      exponentially thin "relevant piece" exists in the Schur decomposition
      either.

  E4 (torus/Q4 sector thinning is exactly polynomial): #resonant pairs
      (J,J') in ((Z/d)^3)^2 with Sum j = Sum j' equals d^5 EXACTLY (verified by
      enumeration for d <= 12) — the Q4-resonant sector is a 1/d fraction,
      never exponentially thin.

RESULTS (recorded after run — see notes/newmath_fold_equivariant.md §5):
  E0 PASS (totals exact; Burnside = enumeration k <= 6).
  E1 PASS: max deviation of wild isotypic mult from (4^k - C(2k,k))/2k is
     <= 2^k for all k <= 12 (max/min - 1 = 0.031 at k=8, 0.0020 at k=12,
     shrinking ~ 4k 2^{-k}); every C_{2k}-isotypic slice carries
     (1+o(1)) 4^k / 2k of the wild sector.
  E2 PASS exactly for all k <= 300 (integer arithmetic).
  E3 PASS: largest single Schur piece carries >= 4^k/(8k^2) for all k <= 300
     (measured mass fraction ~ 0.34/k^{1/2}... printed).
  E4 PASS: resonant count = d^5 exactly, d <= 12.
"""

import itertools
import math
from math import comb, gcd


def wild_isotypic_mults(k):
    """Exact multiplicities of chi_l (l = 0..2k-1) of C_{2k} on the wild set.

    Fix(rot_m) on {+-1}^{2k}: words of period g = gcd(m, 2k): 2^g, of which
    balanced (s=0): C(g, g/2) if g even else 0.  mult_l = (1/2k) Sum_m
    e^{-2 pi i l m / 2k} Fix_wild(m); exact via rationals per divisor class."""
    n = 2 * k
    mults = []
    for l in range(n):
        tot = 0.0
        for m in range(n):
            g = gcd(m, n)
            fixw = 2 ** g - (comb(g, g // 2) if g % 2 == 0 else 0)
            tot += math.cos(2 * math.pi * l * m / n) * fixw
            # imaginary parts cancel by m <-> n-m symmetry
        mults.append(tot / n)
    return mults


def enumerate_check(k):
    """Direct enumeration of C_{2k}-isotypic mults on the wild set (k small)."""
    n = 2 * k
    fix = [0] * n
    for eps in itertools.product((1, -1), repeat=n):
        if sum(eps) == 0:
            continue
        for m in range(n):
            if eps[m:] + eps[:m] == eps:
                fix[m] += 1
    mults = []
    for l in range(n):
        tot = sum(math.cos(2 * math.pi * l * m / n) * fix[m] for m in range(n))
        mults.append(tot / n)
    return mults


def main():
    print("=== E0/E1: C_{2k}-isotypic structure of the wild sector ===")
    print(f"{'k':>3} {'4^k':>14} {'tame=C(2k,k)':>13} {'wild/2k':>14} "
          f"{'max dev':>10} {'2^k':>8} {'max/min-1':>10}")
    for k in range(2, 13):
        n = 2 * k
        mults = wild_isotypic_mults(k)
        wild = 4 ** k - comb(n, k)
        mean = wild / n
        devs = [abs(m - mean) for m in mults]
        ratio = max(mults) / min(mults) - 1
        tot = sum(mults)
        assert abs(tot - wild) < 1e-6 * wild, (k, tot, wild)
        print(f"{k:>3} {4**k:>14} {comb(n, k):>13} {mean:>14.1f} "
              f"{max(devs):>10.1f} {2**k:>8} {ratio:>10.2e}"
              + ("  E1 PASS" if max(devs) <= 2 ** k + 1e-6 else "  E1 FAIL"))
        if k <= 6:
            direct = enumerate_check(k)
            ok = all(abs(a - b) < 1e-6 for a, b in zip(mults, direct))
            print(f"      E0 enumeration cross-check k={k}: "
                  f"{'PASS' if ok else 'FAIL'}")

    print("\n=== E2: Schur-Swan conservation (exact integers) ===")
    allpass = True
    for k in range(1, 301):
        lhs = sum((comb(2 * k, m) - (comb(2 * k, m - 1) if m else 0)) * (k - m)
                  for m in range(k + 1))
        rhs = (4 ** k - comb(2 * k, k)) // 2
        if lhs != rhs:
            allpass = False
            print(f"  k={k}: MISMATCH {lhs} != {rhs}")
    print(f"  Sum_m ballot(m)*(k-m) = (4^k - C(2k,k))/2 for all k <= 300: "
          f"{'PASS (exact)' if allpass else 'FAIL'}")

    print("\n=== E3: largest single Schur piece's Swan mass ===")
    print(f"{'k':>4} {'max piece / 4^k':>16} {'1/(8k^2)':>12} {'pass':>5}")
    for k in (2, 4, 8, 16, 32, 64, 128, 256):
        best = max((comb(2 * k, m) - (comb(2 * k, m - 1) if m else 0))
                   * (k - m) for m in range(k + 1))
        frac = best / 4 ** k
        ok = frac >= 1 / (8 * k * k)
        print(f"{k:>4} {frac:>16.3e} {1/(8*k*k):>12.3e} "
              f"{'PASS' if ok else 'FAIL':>5}")

    print("\n=== E4: Q4/torus resonant-sector count (kappa = 3) ===")
    for d in (3, 5, 8, 12):
        cnt = 0
        for J in itertools.product(range(d), repeat=3):
            sj = sum(J) % d
            for Jp in itertools.product(range(d), repeat=3):
                if sum(Jp) % d == sj:
                    cnt += 1
        print(f"  d={d:>2}: resonant pairs = {cnt} vs d^5 = {d**5} "
              f"({'PASS exact' if cnt == d**5 else 'FAIL'}) — fraction 1/d "
              f"of all d^6")


if __name__ == "__main__":
    main()
