#!/usr/bin/env python3
"""Direction (b), round 15: delta_N IS a Littlewood-Offord problem -- and it
   splits into two independently measurable effects.

Round 14 closed every character route; what remains is delta_N as a pure
COUNTING statement.  Writing it out, it is a classical object.

--------------------------------------------------------------------------
THE REFORMULATION
--------------------------------------------------------------------------
For the rung (w=2, mu_n) -> (w=1, mu_h), omega = 1 and
    S(c,c') = #{(eps,eps') : sum eps_i r_i = sum eps'_i r'_i}.
Set delta = (eps, -eps') and rho = (r_1..r_kappa, r'_1..r'_kappa).  The map
(eps,eps') -> delta is a bijection onto {+-1}^{2 kappa}, and the condition
becomes sum_j delta_j rho_j = 0.  Hence

  ** S(c,c') = #{ delta in {+-1}^{2 kappa} : sum_j delta_j rho_j = 0 in F_p } **

which is EXACTLY a Littlewood-Offord / anticoncentration count for the signed
sum with atom vector rho, at the point 0.  Annealed value 2^{2 kappa}/p =
4^kappa/p -- matching the normalisation used for delta_N throughout.

So the open problem of note sec 14.4 reads, in classical language:

  ** OPEN: the AVERAGE LO concentration probability at 0, over the NON-DIAGONAL
     solutions (c,c') of the even system, is <= (1+o(1))/p. **

This is sweep #10's object (`lit_sweep10_Littlewood_Offord_signlayer.md`,
Ferber-Jain-Luh-Samotij Halasz over F_p) re-aimed from the ell-infinity object
to the moment object, and from full support to NON-DIAGONAL support.

--------------------------------------------------------------------------
THE SPLIT THIS ROUND MEASURES
--------------------------------------------------------------------------
LO says concentration is ~1/p unless the atoms are additively structured.  Here
the atoms are elements of mu_n -- a MULTIPLICATIVE subgroup -- and they are
further CONDITIONED to solve the even system.  Two distinct effects, and they
can be separated by measuring three ensembles with identical (kappa, p):

  A. rho from NON-DIAGONAL pairs of Sol  (the real object)
  B. rho from (c,c') drawn freely from mu_h^kappa x mu_h^kappa, NO even
     constraint                          (isolates the CONDITIONING effect)
  C. rho drawn uniformly from F_p^*      (isolates the SUBGROUP effect)

Then
    delta_N^{cond}   = mean(A)/mean(B) - 1     [does the even system hurt?]
    delta_N^{struct} = mean(B)/mean(C) - 1     [does mu_n structure hurt?]
    delta_N          = mean(A)/(4^kappa/p) - 1 = the quantity (b) needs.

Parameters are chosen with 4^kappa/p >~ 1 so solutions actually exist (round 11
saw delta_N = -1 in regimes where NO non-diagonal pair admits any completion --
a "no solutions" artefact, not an anticoncentration fact).

PREDICTIONS (registered before running):
L1: mean(C) = 1/p to sampling error -- the fully random control is annealed
    (sanity check on the estimator).  FALSIFIED IF it deviates systematically.
L2: delta_N^{struct} is SMALL.  mu_n with n ~ sqrt p has near-annealed additive
    energy, so multiplicative structure should not create additive
    concentration.  Predict |delta_N^{struct}| <= 0.1.
    FALSIFIED (interestingly) IF the subgroup alone concentrates -- that would
    locate (b)'s obstruction in the subgroup, independent of the fold.
L3 [THE ONE THAT MATTERS]: delta_N^{cond} <= 0, i.e. conditioning on the even
    system does NOT increase the sign-layer concentration.  Reasoning: the even
    system fixes sum c_i = sum r_i^2, a constraint on SQUARES, while the sign
    layer constrains a signed sum of the r_i themselves -- different characters,
    so they should decouple.  FALSIFIED IF delta_N^{cond} > 0 appreciably: that
    would be the precise mechanism by which (b) fails, and would be the most
    valuable negative result available.
L4: the sign of delta_N is dominated by whichever of the two effects is larger;
    report both so the next session knows which to attack.
"""

import math
import random
from collections import Counter

import numpy as np


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


def S_of_atoms(rho, p):
    """#{delta in {+-1}^{2k} : sum delta_j rho_j = 0 mod p}, exact."""
    reach = {0: 1}
    for r in rho:
        nxt = Counter()
        for v, c in reach.items():
            nxt[(v + r) % p] += c
            nxt[(v - r) % p] += c
        reach = nxt
    return reach.get(0, 0)


def main():
    print("=" * 112)
    print("ROUND 15 -- delta_N as Littlewood-Offord: subgroup effect vs conditioning effect")
    print("  S(c,c') = #{delta in {+-1}^{2k} : sum_j delta_j rho_j = 0};  annealed 4^k/p")
    print("=" * 112)

    rng = random.Random(20260720)
    NS = 4000

    print(f"{'n':>4} {'p':>5} {'k':>3} {'4^k/p':>9} | {'A (Sol,off)':>12} "
          f"{'B (free mu)':>12} {'C (random)':>11} | {'dN':>8} {'dN_cond':>9} "
          f"{'dN_struct':>10} {'nA':>6}")
    rows = []
    for (n, p) in ((16, 97), (16, 193), (32, 97), (32, 193)):
        h = n // 2
        mu = subgroup(n, p)
        reps = [mu[j] for j in range(h)]
        cs = [mu[(2 * j) % n] for j in range(h)]
        for kappa in (4, 5, 6):
            ann = 4 ** kappa / p
            if ann < 0.5:
                continue
            # ---- bucket mu_h^kappa by the even key (sum c_i) --------------
            buckets = {}
            allc = []
            if h ** kappa > 3e5:
                # sample the c-space instead of enumerating
                for _ in range(200000):
                    idx = tuple(rng.randrange(h) for _ in range(kappa))
                    allc.append(idx)
            else:
                import itertools
                allc = list(itertools.product(range(h), repeat=kappa))
            for idx in allc:
                k = sum(cs[i] for i in idx) % p
                buckets.setdefault(k, []).append(idx)

            def is_diag(a, b):
                return sorted(a) == sorted(b)

            # ---- A: non-diagonal pairs from Sol ---------------------------
            valsA = []
            tries = 0
            keys = [k for k, v in buckets.items() if len(v) >= 2]
            while len(valsA) < NS and tries < 60 * NS and keys:
                tries += 1
                k = rng.choice(keys)
                b = buckets[k]
                c1 = b[rng.randrange(len(b))]
                c2 = b[rng.randrange(len(b))]
                if is_diag(c1, c2):
                    continue
                rho = [reps[i] for i in c1] + [reps[i] for i in c2]
                valsA.append(S_of_atoms(rho, p))
            # ---- B: free pairs from mu_h^kappa (no even constraint) -------
            valsB = []
            while len(valsB) < NS:
                c1 = tuple(rng.randrange(h) for _ in range(kappa))
                c2 = tuple(rng.randrange(h) for _ in range(kappa))
                if is_diag(c1, c2):
                    continue
                rho = [reps[i] for i in c1] + [reps[i] for i in c2]
                valsB.append(S_of_atoms(rho, p))
            # ---- C: uniform atoms from F_p^* ------------------------------
            valsC = []
            for _ in range(NS):
                rho = [rng.randrange(1, p) for _ in range(2 * kappa)]
                valsC.append(S_of_atoms(rho, p))

            if not valsA:
                continue
            mA = sum(valsA) / len(valsA)
            mB = sum(valsB) / len(valsB)
            mC = sum(valsC) / len(valsC)
            dN = mA / ann - 1
            dcond = mA / mB - 1 if mB else float("nan")
            dstruct = mB / mC - 1 if mC else float("nan")
            rows.append((n, p, kappa, dN, dcond, dstruct, mC / ann - 1))
            print(f"{n:>4} {p:>5} {kappa:>3} {ann:>9.3f} | {mA:>12.4f} "
                  f"{mB:>12.4f} {mC:>11.4f} | {dN:>+8.4f} {dcond:>+9.4f} "
                  f"{dstruct:>+10.4f} {len(valsA):>6}")

    print()
    print("=" * 112)
    print("VERDICT")
    print("=" * 112)
    if rows:
        cerr = [r[6] for r in rows]
        print(f"L1 (control C vs annealed): deviation in "
              f"[{min(cerr):+.4f}, {max(cerr):+.4f}]  "
              f"{'OK' if max(abs(x) for x in cerr) < 0.08 else 'ESTIMATOR SUSPECT'}")
        st = [r[5] for r in rows]
        print(f"L2 (subgroup effect delta_N^struct): "
              f"[{min(st):+.4f}, {max(st):+.4f}]  "
              f"{'CONFIRMED small' if max(abs(x) for x in st) <= 0.10 else 'REFUTED'}")
        cd = [r[4] for r in rows]
        print(f"L3 (CONDITIONING effect delta_N^cond): "
              f"[{min(cd):+.4f}, {max(cd):+.4f}]  "
              f"{'CONFIRMED <= 0' if max(cd) <= 0.02 else 'REFUTED -- conditioning INCREASES concentration'}")
        dn = [r[3] for r in rows]
        print(f"L4: delta_N itself in [{min(dn):+.4f}, {max(dn):+.4f}]")
        print("    dominant effect: "
              + ("CONDITIONING" if max(abs(x) for x in cd) > max(abs(x) for x in st)
                 else "SUBGROUP STRUCTURE"))


    else:
        print("  VERDICT: VACUOUS -- 0 rows. The L1 check produced no")
        print("  data, so it could not have failed; nothing is confirmed here.")
if __name__ == "__main__":
    main()
