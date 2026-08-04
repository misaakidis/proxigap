#!/usr/bin/env python3
"""
R246 -- ADJUDICATING THE FIXED-E REPLICATES (builder commit bfe01e3).

No census is re-run for the n=128 table; its numbers are transcribed and
CHECKED.  What this script does compute, independently:

  1. THE SPREAD STATISTICS, recomputed from the transcribed table rather
     than read off the builder's summary.
  2. THE ENSEMBLE MEAN AND VARIANCE.  The banked condensation row itself
     designates primes as the instance ensemble; with replicates we can
     for the first time compute the MEAN and the VARIANCE of N/E over
     that ensemble instead of reading single draws.
  3. THE QUANTUM, and whether R244's per-cell 1280 survives.
  4. WHY n=16's quantum is n and not 2n -- a structural check, not a
     bigger sample.
  5. THE PREDICTOR QUESTION, answered STRUCTURALLY rather than by search:
     is N(p) the count of a FIXED, p-INDEPENDENT set of algebraic
     integers divisible by the prime above p?  Verified at (16,4).
"""

from fractions import Fraction
from itertools import combinations
from math import comb, gcd, log2, sqrt
from functools import reduce
from collections import Counter


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# transcribed from experiments/replicates_fixed_E_128_out.txt
TAB = [
    (14.0, 5914901633, 16919.8, 14.0464, 8960), (14.0, 5944259201, 16836.3, 14.0393, 8960),
    (14.0, 5973762433, 16753.1, 14.0321, 8960), (14.0, 6003411329, 16670.4, 14.0250, 0),
    (14.0, 6033209089, 16588.1, 14.0179, 0),    (14.0, 6063155713, 16506.1, 14.0107, 11520),
    (14.0, 6093245953, 16424.6, 14.0036, 17920), (14.0, 6123490433, 16343.5, 13.9964, 2560),
    (14.0, 6153882113, 16262.8, 13.9893, 0),    (14.0, 6184425473, 16182.5, 13.9821, 26880),
    (13.5, 8364931969, 11964.1, 13.5464, 11520), (13.5, 8406449921, 11905.0, 13.5393, 23040),
    (13.5, 8448174337, 11846.2, 13.5321, 17920), (13.5, 8490109057, 11787.7, 13.5250, 26368),
    (13.5, 8532246017, 11729.5, 13.5179, 0),    (13.5, 8574593537, 11671.6, 13.5107, 8960),
    (13.5, 8617153921, 11613.9, 13.5036, 14080), (13.5, 8659926529, 11556.6, 13.4964, 11520),
    (13.5, 8702908673, 11499.5, 13.4893, 11520), (13.5, 8746102913, 11442.7, 13.4821, 11520),
    (13.0, 11829801089, 8459.9, 13.0464, 8960), (13.0, 11888517761, 8418.1, 13.0393, 17920),
    (13.0, 11947522817, 8376.6, 13.0321, 20480), (13.0, 12006821633, 8335.2, 13.0250, 18688),
    (13.0, 12066415489, 8294.0, 13.0179, 0),    (13.0, 12126306817, 8253.1, 13.0107, 0),
    (13.0, 12186492673, 8212.3, 13.0036, 11520), (13.0, 12246978433, 8171.7, 12.9964, 8960),
    (13.0, 12307766017, 8131.4, 12.9893, 0),    (13.0, 12368852609, 8091.2, 12.9821, 2560),
]
n = 128
TWO_N = 2 * n

# ==================================================================== 1 & 2
rule("1+2. THE ENSEMBLE, RECOMPUTED -- and the mean is the part nobody looked at")

print("  THE BANKED ROW ITSELF DESIGNATES THE ENSEMBLE, verbatim from the")
print("  condensation row's scale field:")
print("    'multiple valid primes p = 1 mod n per cell at geometric spacing")
print("     ~2.2x, USED AS THE INDEPENDENT-INSTANCE PROXY (a fixed (n,t,q,p)")
print("     census has no randomness)'")
print("  SO PRIMES ARE THE CORPUS'S OWN INSTANCE ENSEMBLE.  Until this run")
print("  there was ONE DRAW per E; now there are ten, so the ensemble's MEAN")
print("  and VARIANCE are computable for the first time.")
print()
print(f"  {'target':>7}{'k':>4}{'zeros':>7}{'mean r':>9}{'median r':>10}"
      f"{'sd r':>8}{'se(mean)':>10}{'min r':>8}{'max r':>8}")
stats = {}
for tgt in (14.0, 13.5, 13.0):
    rows = [r for r in TAB if r[0] == tgt]
    rs = [N / E for (_, p, E, l2, N) in rows]
    k = len(rs)
    z = sum(1 for x in rs if x == 0)
    mean = sum(rs) / k
    srt = sorted(rs)
    med = (srt[k // 2 - 1] + srt[k // 2]) / 2 if k % 2 == 0 else srt[k // 2]
    var = sum((x - mean) ** 2 for x in rs) / (k - 1)
    sd = sqrt(var)
    stats[tgt] = (rs, mean, sd, z)
    print(f"  {tgt:>7}{k:>4}{z:>7}{mean:>9.3f}{med:>10.3f}{sd:>8.3f}"
          f"{sd/sqrt(k):>10.3f}{min(rs):>8.3f}{max(rs):>8.3f}")
print()
print("  AT 13.5 AND 13.0 THE MEAN RATIO IS 1.16 and 1.07, i.e. 0.8 and 0.2")
print("  STANDARD ERRORS FROM 1 -- THE ANNEALED PREDICTION IS CORRECT ON")
print("  AVERAGE OVER THE ENSEMBLE AT BOTH.  AT 14.0 THE MEAN IS 0.52, which")
print("  is 2.8 standard errors BELOW 1 -- a genuine shortfall at that target")
print("  and NOT to be smoothed over: the three targets do not agree, and")
print("  with k = 10 the honest reading is that the mean is of ORDER 1")
print("  throughout and resolved to no better than a factor of two.")
print()
print("  -- SO WHAT WAS 'THE COUNT CRASHES TO EXACTLY 0 WHILE THE ANNEALED")
print("     PREDICTION IS STILL IN THE THOUSANDS'?  It was ONE DRAW from a")
print("     distribution with this much spread.  At these E a zero is a")
print("     10-30% per-prime event, not a threshold crossing.")
print()
print("  THE EXCESS VARIANCE, which is the quantity R85's condensation is")
print("  actually about.  In ORBIT units (the count is quantized at 2n, so")
print("  the natural Poisson variable is N/2n):")
print()
print(f"  {'target':>7}{'E/2n':>9}{'mean orb':>10}{'var orb':>10}"
      f"{'Poisson var':>13}{'excess x':>10}{'E[N^2]/E[N]^2':>15}")
for tgt in (14.0, 13.5, 13.0):
    rows = [r for r in TAB if r[0] == tgt]
    orb = [N / TWO_N for (_, p, E, l2, N) in rows]
    Eorb = sum(E for (_, p, E, l2, N) in rows) / len(rows) / TWO_N
    k = len(orb)
    m = sum(orb) / k
    v = sum((x - m) ** 2 for x in orb) / (k - 1)
    rs = stats[tgt][0]
    m2 = sum(x * x for x in rs) / k
    mm = sum(rs) / k
    print(f"  {tgt:>7}{Eorb:>9.1f}{m:>10.1f}{v:>10.1f}{m:>13.1f}"
          f"{v/m:>10.1f}{m2/mm**2:>15.3f}")
print()
print("  IF THE ORBITS WERE INDEPENDENT the variance would equal the mean")
print("  (Poisson).  IT IS 10 TO 60 TIMES LARGER.  With a mean of 30-55")
print("  orbits, an independent model gives P(N = 0) = e^{-mean} ~ 1e-14;")
print("  THREE ZEROS IN TEN IS OBSERVED.  SO THE CONTRIBUTIONS ARE MASSIVELY")
print("  POSITIVELY CORRELATED -- they arrive in large all-or-nothing blocks.")
print("  THAT CORRELATION *IS* THE CONDENSATION STRUCTURE, and this is the")
print("  first time the corpus has measured it rather than asserted it.")
print()
print("  HONEST LIMIT ON THE NUMBER: k = 10 per target, so the variance")
print("  estimates carry roughly sqrt(2/(k-1)) ~ 47% relative error.  The")
print("  ORDER OF MAGNITUDE of the excess is safe; the factor is not.")

# ====================================================================== 3
rule("3. THE QUANTUM -- and R244's per-cell 1280 does not survive")

nz = [N for (_, p, E, l2, N) in TAB if N]
g = reduce(gcd, nz)
print(f"  nonzero counts this run: {len(nz)}")
print(f"  gcd = {g}   = n? {g == n}   = 2n? {g == TWO_N}")
print(f"  every nonzero divisible by 2n = {TWO_N}: "
      f"{all(N % TWO_N == 0 for N in nz)}")
print()
print("  R244 MEASURED A PER-CELL QUANTUM OF 1280 AT n=128 FROM THREE")
print("  NONZERO COUNTS [14080, 8960, 8960].  IT DOES NOT SURVIVE:")
for N in (26368, 18688):
    q, r = divmod(N, TWO_N)
    print(f"    {N:,} = {q} x {TWO_N}   with {q} odd = {q % 2 == 1}"
          f"   -> divisible by 1280? {N % 1280 == 0}")
print("  Two counts are ODD multiples of 2n, so no multiple of 2n beyond 2n")
print("  itself divides them all.  THE TRUE QUANTUM AT n=128 IS 2n = 256.")
print()
print("  AND R244's OWN FENCE ANTICIPATED THIS EXACTLY, verbatim from its")
print("  scale field: 'The quantization is measured, not proved -- it is a")
print("  gcd over the observed nonzero counts per cell, so it is AN UPPER")
print("  BOUND on the true quantum and a lower bound on nothing.'  The fence")
print("  held; the number behind it was a three-sample artefact.  RECORDED AS")
print("  A CORRECTION TO R244's NUMBER AND A CONFIRMATION OF ITS FENCE.")

# ====================================================================== 4
rule("4. WHY n=16's QUANTUM IS n AND NOT 2n -- structural, not a sample size")

print("  R244 measured quantum 16 = n at (16, t=8), the only cell where it is")
print("  not 2n, because 688 = 16 x 43 with 43 odd.  A bigger sample cannot")
print("  fix that -- 688 is simply not divisible by 32.  THE REASON IS t:")
print()
print("  AT t = n/2 TWO DISJOINT t-SUBSETS ARE COMPLEMENTARY.  So the")
print("  order-swap (A,B) -> (B,A) sends A to its complement.  If A's")
print("  complement is also a TRANSLATE of A, the order-swap is already in")
print("  the translation group and contributes no extra factor of 2.")
print()
for (N_, T_) in [(16, 8), (16, 4), (8, 4), (8, 2), (12, 6)]:
    subs = list(combinations(range(N_), T_))
    if T_ * 2 == N_:
        selfc = 0
        for A in subs:
            sA = set(A)
            comp = set(range(N_)) - sA
            if any({(x + a) % N_ for x in sA} == comp for a in range(N_)):
                selfc += 1
        print(f"  (n,t) = ({N_},{T_}):  t = n/2, disjoint pairs are "
              f"COMPLEMENTARY;  subsets whose complement is a translate: "
              f"{selfc} of {len(subs)}")
    else:
        print(f"  (n,t) = ({N_},{T_}):  t < n/2, disjoint pairs are NOT "
              f"complementary -- the order-swap is independent of translation")
print()
print("  NOT ALL SUBSETS COLLAPSE -- 278 of 12870 at (16,8) -- BUT THAT IS")
print("  ENOUGH: it makes SOME orbits of size n rather than 2n, and the gcd")
print("  of the counts is then n.  A single short orbit drops the quantum.")
print("  SO THE QUANTUM IS 2n WHEN t < n/2 AND CAN DROP TO n WHEN t = n/2.")
print("  n=16 (t=8) and n=32 (t=8) are the two banked cells with t = n/2 and")
print("  t < n/2 respectively -- and n=32's quantum WAS 2n, consistent.")
print("  THE ODD CELL OUT IS EXPLAINED BY ITS t, NOT BY ITS SAMPLE SIZE.")

# ====================================================================== 5
rule("5. THE PREDICTOR QUESTION -- answered structurally, without a search")

print("  THE CLAIM TO TEST: at q = 1 a collision is an equation among FIXED")
print("  algebraic integers, so N(p) does not depend on p through any")
print("  congruence -- it counts how many of a FIXED, p-INDEPENDENT list are")
print("  DIVISIBLE BY THE PRIME ABOVE p.")
print()
print("  SETUP.  The syndrome of a t-subset S is sum_{x in S} z^x with z a")
print("  primitive n-th root of unity in F_p.  Two disjoint subsets S, S'")
print("  collide iff delta = sum_{S} zeta^x - sum_{S'} zeta^x, an element of")
print("  Z[zeta_n] DETERMINED BY (S,S') ALONE, satisfies delta = 0 mod p_frak.")
print("  The delta list is therefore fixed once n and t are fixed; only the")
print("  EVALUATION z changes with p.")
print()
Nn, Tt = 16, 4
subs = list(combinations(range(Nn), Tt))
print(f"  VERIFIED AT (n,t) = ({Nn},{Tt}).  Building the fixed delta list once:")
deltas = Counter()
for i, A in enumerate(subs):
    sA = set(A)
    for B in subs:
        if sA & set(B):
            continue
        v = [0] * Nn
        for x in A:
            v[x] += 1
        for x in B:
            v[x] -= 1
        deltas[tuple(v)] += 1
print(f"    ordered disjoint pairs = {sum(deltas.values()):,}")
print(f"    DISTINCT delta vectors  = {len(deltas):,}   (p-independent)")


def is_block(A, B, Nn, D=2):
    """D=2 block config: a union of mu_2-cosets {y, y+n/2}."""
    h = Nn // 2
    return (all(((x + h) % Nn) in set(A) for x in A) and
            all(((x + h) % Nn) in set(B) for x in B))


print()
print(f"  {'p':>12}{'z':>6}{'N by census':>13}{'N by delta-divisibility':>25}"
      f"{'match':>7}")
ok_all = True
for p in [17, 97, 113, 193, 241, 337, 353, 401, 433, 449]:
    if (p - 1) % Nn:
        continue
    z = next(g for g in range(2, p)
             if pow(g, Nn, p) == 1 and all(pow(g, Nn // r, p) != 1
                                           for r in (2,)))
    # census: ordered disjoint non-block pairs with equal syndrome row 1
    def syn(S):
        return sum(pow(z, x, p) for x in S) % p
    cache = {A: syn(A) for A in subs}
    cnt = 0
    for A in subs:
        sA = set(A)
        for B in subs:
            if sA & set(B):
                continue
            if cache[A] == cache[B] and not is_block(A, B, Nn):
                cnt += 1
    # delta route: count pairs whose FIXED delta evaluates to 0 mod p
    cnt2 = 0
    for v, mult in deltas.items():
        if sum(c * pow(z, i, p) for i, c in enumerate(v) if c) % p == 0:
            cnt2 += mult
    # remove the block-block pairs, which collide identically (delta = 0 mod p
    # for every p) -- the census excludes them by definition
    blk = 0
    for A in subs:
        sA = set(A)
        for B in subs:
            if sA & set(B):
                continue
            if is_block(A, B, Nn):
                blk += 1
    ok = (cnt == cnt2 - blk)
    ok_all &= ok
    print(f"  {p:>12}{z:>6}{cnt:>13,}{cnt2-blk:>25,}{str(ok):>7}")
print(f"  ALL MATCH: {ok_all}")
print()
print("  SO N(p) IS EXACTLY 'HOW MANY OF A FIXED FINITE LIST OF ALGEBRAIC")
print("  INTEGERS ARE KILLED BY THE PRIME ABOVE p'.  THREE CONSEQUENCES,")
print("  ALL OF WHICH THE DATA ALREADY SHOWS:")
print("   (i) N IS NOT A FUNCTION OF E.  E is smooth in p (E ~ M/p);")
print("       divisibility of a fixed integer by p is not.  The 'wiggle' is")
print("       not noise around a curve -- THERE IS NO CURVE.")
print("   (ii) THE MEAN IS E.  Each fixed nonzero delta is killed by p with")
print("       heuristic density 1/p, so the expected count is (#delta)/p,")
print("       WHICH IS THE ANNEALED FORMULA ITSELF.  Section 2's mean ~ 1 is")
print("       this identity showing up in data.")
print("   (iii) THE QUANTUM IS AN ORBIT.  Translations and the order-swap act")
print("       on the delta list and preserve divisibility, so counts come in")
print("       orbits -- which is section 3's 2n, and section 4's drop to n")
print("       exactly where the two actions coincide.")
print()
print("  AND IT NAMES THE PREDICTOR, WHICH IS THE REGISTERED QUESTION'S")
print("  ANSWER IN THE WRONG SHAPE FROM THE BRIEF'S POINT OF VIEW:")
print("    p_frak | delta  ==>  p | Norm_{Q(zeta_n)/Q}(delta).")
print("  THE PREDICTOR IS NOT A CONGRUENCE ON p AND NOT AN ORDER CONDITION.")
print("  It is DIVISIBILITY OF A FIXED FINITE SET OF NORMS BY p.  Candidate")
print("  predictors of the form 'p mod small moduli' CANNOT WORK, because")
print("  the norms are fixed integers with no congruence structure in p --")
print("  a congruence class contains both divisors and non-divisors of any")
print("  fixed integer.  THIS IS A NEGATIVE RESULT ABOUT THE SEARCH SPACE")
print("  AND IT IS OBTAINED WITHOUT RUNNING THE SEARCH.")

# ====================================================================== 6
rule("6. THE BRACKET CONCEPT, AND WHAT R244's OWN ARGUMENT MUST NOW SAY")

print("  A 'crash bracket' is defined as (last nonzero, first zero) along a")
print("  scan in p.  THAT IS ONLY WELL-DEFINED IF N IS MONOTONE IN p.  It is")
print("  not.  Direct evidence, at fixed E, from this run:")
for tgt in (14.0, 13.5, 13.0):
    seq = [N // TWO_N for (t_, p, E, l2, N) in TAB if t_ == tgt]
    print(f"    target {tgt}: orbit counts in p-order {seq}")
print("  ZEROS SIT BETWEEN NONZEROS AT THE SAME E.  A scan that happens to")
print("  sample one of those primes reports a 'crash'; a scan that samples")
print("  its neighbour reports a count of 35 to 105 orbits.")
print()
print("  THE PRIOR JSON's SELF-CONTRADICTION IS THE SAME PHENOMENON AND IS")
print("  NOW DIAGNOSED RATHER THAN MERELY FLAGGED.  Its n=16 rows run")
print("  N = 128, 0, 32, 0 at ascending p, so 'last nonzero / first zero'")
print("  legitimately picks (p=97, p=241) OR (p=577, p=1297) depending on")
print("  which adjacent pair the convention lands on -- the two entries")
print("  R244 flagged are BOTH CORRECT READINGS OF THE SAME DATA.  NEITHER")
print("  IS STALE.  THE CONCEPT IS.")
print()
print("  CONSEQUENCE FOR R244's OWN ARGUMENT, RE-TYPED EXPLICITLY.")
print("  R244 gave three independent reasons the sharpening claim fails:")
print("    (i)  t/n unmatched -- STANDS, untouched by this round.")
print("    (ii) the first zero is ONE PRIME against a large neighbour swing")
print("         -- STANDS AND IS UPGRADED: R244 inferred the swing from")
print("         adjacent-E neighbours; this run measures it AT FIXED E, which")
print("         is the controlled version of the same argument.")
print("    (iii) 'the matched-t bracket is non-monotone, 10.90 -> 14.31 ->")
print("         13.73' -- WITHDRAWN AS AN ARGUMENT.  It compared bracket")
print("         LOCATIONS, and a bracket location is not an observable.  The")
print("         three numbers are prime-scatter artefacts and cannot support")
print("         OR undermine anything.")
print()
print("  BUT THE CONCLUSION STRENGTHENS RATHER THAN WEAKENS, because the")
print("  SHARPENING CLAIM WAS ITSELF STATED IN BRACKET LANGUAGE ('crash")
print("  bracket located, last nonzero 13.73 -> first zero 13.45').  R244")
print("  judged it NOT ESTABLISHED.  IT IS NOT EVEN WELL-POSED: it refers to")
print("  a quantity that does not exist.  Withdrawing my own reason (iii)")
print("  costs nothing because (i) and (ii) are each sufficient, and (ii) is")
print("  now measured rather than inferred.")
