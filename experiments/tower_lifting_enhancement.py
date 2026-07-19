"""Tower induction: is the per-level lifting enhancement O(1), uniformly?

THE PROPOSED LEMMA (handoff, findings Sec 14).  Formulate privacy per level and
induct on v (s = 2^v).  The single needed step is: the lifting rate of excess
pairs from level v-1 to level v exceeds its expectation by at most an ABSOLUTE
constant C, for every prime.  Then total excess <= C^{log_2 s} = poly(s), which is
the slack the conjecture grants.

THE QUANTITY.  With phi: mu_s -> mu_{s/2}, a -> a^2, each folded pair (C,D) has
8*8 = 64 preimages, and y = 0 holds exactly when the fold matches.  So

    #{(A,B) : y = 0 mod p}  =  64 * E_first(p, s/2),

and among those the fraction with x = 0 is the lifting rate, whose naive value is
1/p.  Restricting to the EXCESS on both sides (the char-0 parts fold to char-0
parts and carry their own exact relation):

    ENH(p, s)  :=  excess_v(p, s) * p  /  ( 64 * excess_1(p, s/2) )

    excess_v(p,s)   = R_3(F_p, s) - R_3(C, s)
    excess_1(p,s/2) = E_first(p, s/2) - E_first(C, s/2)

ENH = 1 means the lifting rate is exactly its expectation.  The lemma asks for
ENH <= C uniformly in p AND in s.

NOTE this is a DIFFERENT normalisation from targetEprime.md Sec 9.3's "6.4", which
counted distinct folded PAIRS rather than tuples; the two differ by the mean
number of orbits per folded pair (~1.7 there).  ENH as defined here is the
quantity the induction actually needs, since it compounds multiplicatively.

DISCIPLINE (findings Sec 9.4): report the DISTRIBUTION across many primes, not the
maximum; flag ENH = infinity separately (excess_v > 0 while excess_1 = 0 would
break the induction outright); and treat any apparent ceiling as unproven until
the sample is varied by an order of magnitude.
"""

import numpy as np

from experiments.targetE_growth import excess_and_types, primes_window
from experiments.targetEprime_decomposition import E_first, primes_mod


def char0_E(s):
    return min(E_first(q, s) for q in primes_mod(s, 60 * s * s, 400 * s * s, cap=6))


def enhancements(s, nprimes):
    half = s // 2
    EC = char0_E(half)
    rows = []
    for p in primes_window(s, 0.5, 2.0)[:nprimes]:
        ev, _ = excess_and_types(p, s)
        e1 = E_first(p, half) - EC
        rows.append((p, ev, e1))
    return rows


if __name__ == "__main__":
    print("ENH(p,s) = excess_v * p / (64 * excess_1(lower));  ENH = 1 is 'no enhancement'")
    print(f"{'s':>5}{'#p':>5}{'both>0':>8}{'inf':>5}{'zero':>6}"
          f"{'median':>9}{'q75':>9}{'q90':>9}{'max':>9}{'mean':>9}")
    for s, n in [(32, 40), (64, 30), (128, 12)]:
        rows = enhancements(s, n)
        finite, ninf, nzero = [], 0, 0
        for p, ev, e1 in rows:
            if ev == 0:
                nzero += 1
            elif e1 <= 0:
                ninf += 1
            else:
                finite.append(ev * p / (64.0 * e1))
        if finite:
            f = np.array(finite)
            print(f"{s:>5}{len(rows):>5}{len(f):>8}{ninf:>5}{nzero:>6}"
                  f"{np.median(f):>9.2f}{np.quantile(f,0.75):>9.2f}"
                  f"{np.quantile(f,0.90):>9.2f}{f.max():>9.2f}{f.mean():>9.2f}",
                  flush=True)
        else:
            print(f"{s:>5}{len(rows):>5}{0:>8}{ninf:>5}{nzero:>6}"
                  f"{'-':>9}{'-':>9}{'-':>9}{'-':>9}{'-':>9}", flush=True)

    print("\n  'inf' = excess_v > 0 while excess_1(lower) = 0 -- would break the")
    print("  induction outright, so it is counted separately rather than dropped.")
    print("  'zero' = no excess at level v (ENH undefined, not a failure).")
