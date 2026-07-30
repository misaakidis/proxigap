#!/usr/bin/env python3
"""R107 item 3 -- IS THERE A CRYSTAL "QUANTUM OF ACTION"?

The scan sources hbar as "the quantum (the minimal possible amount) of
action".  The corpus's action-shaped functional is banked (R90 item 3):

        Q(c) := sum_{m odd} |chat(m)|^2  =  n * ||P_anti c||^2 ,
        Hess(Q) = 2n * P_anti  (a projection, spectrum {0, 2n}).

CLAIM DERIVED AND CHECKED HERE.  With sigma the half-shift and
P_anti = (I - sigma)/2, put d(x) := c(x) - c(x + n/2).  Then d is
ANTI-symmetric under sigma (d(x + n/2) = -d(x)), so

        ||P_anti c||^2 = (1/4) sum_x d(x)^2 = (1/2) sum_{x < n/2} d(x)^2

and therefore

        Q(c) = (n/2) * sum_{x < n/2} d(x)^2 .

FOR INTEGER c THE SUM IS A NON-NEGATIVE INTEGER, so

        Q IS QUANTIZED IN UNITS OF n/2, AND THE MINIMAL NONZERO VALUE
        IS EXACTLY n/2.

The quantum exists and is n/2 -- but its ORIGIN IS INTEGRALITY OF THE
CONFIGURATION SPACE, not quantization of a continuum, which is the
honest difference from hbar and composes with R99 (relaxing away from
the 0/1 points removes no point and buys nothing).

VERIFIED THREE WAYS, all exact (Fraction / integer, no floats):
  (i)   Q from the direct Fourier definition sum_{m odd}|chat(m)|^2,
        computed exactly in the cyclotomic integers via the integer
        autocorrelation, against
  (ii)  Q from the derived formula (n/2) sum_{x<n/2} d(x)^2, and
  (iii) the quantization: every realised Q is a multiple of n/2, and the
        minimum over non-sigma-invariant integer c is exactly n/2.

Run: python3 experiments/r107_action_quantum.py
"""
import json
import sys
from fractions import Fraction as Fr
from itertools import product

OUT_JSON = "/home/user/proxigap/experiments/results_r107_action_quantum.json"


def Q_fourier(c, n):
    """sum_{m odd} |chat(m)|^2, EXACTLY, with no complex arithmetic.

    |chat(m)|^2 = sum_{k} A(k) zeta^{-mk} with A the integer
    autocorrelation A(k) = sum_x c(x) c(x+k).  Summing over ODD m:
        sum_{m odd} zeta_n^{-mk} = n/2 if k = 0 mod n
                                 = -n/2 if k = n/2 mod n
                                 = 0    otherwise
    (the odd characters sum to n/2 times the sign of the sigma-action),
    so Q = (n/2) * (A(0) - A(n/2)) -- an exact integer identity.
    """
    A0 = sum(c[x] * c[x] for x in range(n))
    Ah = sum(c[x] * c[(x + n // 2) % n] for x in range(n))
    return Fr(n, 2) * (A0 - Ah)


def Q_derived(c, n):
    """(n/2) * sum_{x < n/2} d(x)^2 with d(x) = c(x) - c(x+n/2)."""
    h = n // 2
    return Fr(n, 2) * sum((c[x] - c[x + h]) ** 2 for x in range(h))


def sigma_invariant(c, n):
    h = n // 2
    return all(c[x] == c[x + h] for x in range(h))


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    out = {"agreement": [], "quantization": []}

    print("(i)+(ii)  THE TWO FORMULAS AGREE, EXACTLY")
    import random
    rng = random.Random(11)
    bad = 0
    checked = 0
    for n in (4, 8, 16, 32, 64):
        for _ in range(400):
            c = [rng.randint(-3, 3) for _ in range(n)]
            checked += 1
            if Q_fourier(c, n) != Q_derived(c, n):
                bad += 1
        print(f"    n={n:>3}: 400 random integer vectors, "
              f"mismatches so far {bad}")
    out["agreement"] = dict(checked=checked, mismatches=bad)
    print(f"    TOTAL {checked} vectors, MISMATCHES = {bad}")

    print()
    print("(iii)  QUANTIZATION: every Q is a multiple of n/2, and the")
    print("       minimum over non-sigma-invariant integer c is n/2")
    for n, mode in ((4, "exhaustive"), (8, "exhaustive"),
                    (16, "sampled"), (32, "sampled")):
        vals = set()
        if mode == "exhaustive":
            # exhaustive over c in {-1,0,1}^n (the corpus's own value set)
            for c in product((-1, 0, 1), repeat=n):
                vals.add(Q_derived(list(c), n))
        else:
            # 3^16 and 3^32 are out of reach; sample, plus force the
            # minimal-support witnesses that realise the claimed quantum
            for _ in range(200000):
                c = [rng.choice((-1, 0, 1)) for _ in range(n)]
                vals.add(Q_derived(c, n))
            w = [0] * n
            w[0] = 1                       # d supported on one antipodal pair
            vals.add(Q_derived(w, n))
        quantum = Fr(n, 2)
        all_mult = all((v / quantum).denominator == 1 for v in vals)
        nz = sorted(v for v in vals if v != 0)
        row = dict(n=n, mode=mode, quantum=str(quantum),
                   distinct_values=len(vals),
                   all_multiples_of_quantum=all_mult,
                   min_nonzero=str(nz[0]) if nz else None,
                   min_nonzero_equals_quantum=(bool(nz) and nz[0] == quantum),
                   first_values=[str(v) for v in sorted(vals)[:6]])
        out["quantization"].append(row)
        print(f"    n={n:>3} [{mode}]: quantum = n/2 = {quantum}   "
              f"{len(vals)} distinct Q values over {{-1,0,1}}^n   "
              f"all multiples: {all_mult}   min nonzero = {nz[0]}   "
              f"= quantum: {row['min_nonzero_equals_quantum']}")
        print(f"          first values: {row['first_values']}")

    print()
    print("  GROUND STATES: Q(c) = 0 iff c is sigma-INVARIANT, i.e. constant")
    print("  on the mu_2-blocks.  At D = 2 that IS block-periodic, so")
    print("  'extremals = crystals' holds THERE; at D > 2, mu_D-periodicity")
    print("  IMPLIES mu_2-invariance but not conversely, so Q = 0 is STRICTLY")
    print("  WEAKER than crystallinity and the reading must be fenced to D = 2.")
    for n in (8, 16):
        z = [c for c in product((-1, 0, 1), repeat=n)
             if Q_derived(list(c), n) == 0]
        allsig = all(sigma_invariant(list(c), n) for c in z)
        print(f"    n={n:>3}: {len(z)} configurations with Q = 0, "
              f"all sigma-invariant: {allsig}   "
              f"(= 3^{n//2} = {3**(n//2)}: {len(z) == 3**(n//2)})")

    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwrote {OUT_JSON}")


if __name__ == "__main__":
    main()
