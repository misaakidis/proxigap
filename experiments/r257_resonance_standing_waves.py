#!/usr/bin/env python3
"""R257 verification: resonance/standing-waves round.

Four measured blocks, each with a consistency column against a banked text:

A. SPECTRAL FACE: mode r survives EXACTLY v2(r) folds (R229's banked
   surviving fact, "mode r lives v2(r) ticks").  Verified by folding the
   character chi_r directly, all r, n = 16 and 32.  Odd rows die on the first
   tick (the first-casualty rows); r = 0 (the total) survives everything.

B. DOMAIN FACE: under the domain fold x -> 2x on Z/2^v a difference delta
   dies at step v - v2(delta) (R239 item c).  Verified over ALL delta at
   v = 4 and v = 5 -- R239's zero-mismatch schedule reproduced -- plus the
   two banked witnesses: delta = n/2 dies in ONE step; odd delta survives
   exactly v.  THE MONOTONICITY IS R239's VERBATIM SENTENCE: "the deeper the
   valuation the SOONER it dies" -- OPPOSITE to the spectral face.

C. THE DUALITY TIE: for the two-point configuration difference
   1_x - 1_{x+d} on mu_n under the SUMMING fold, the measured merger step
   equals v - v2(d) AND equals 1 + max{v2(r) : delta-hat(r) != 0} -- one
   fact, two faces, exchanged by duality.  Exhaustive at n = 16.

D. COMB LADDER: fold(1_{mu_d}) = 2 * 1_{mu_{d/2}} for even d | n (the banked
   pushforward: "2*1_{image} if mu_2 <= H") -- combs DESCEND the ladder,
   covariant not invariant, which corrects the brief's "never shed" anchor.
"""

import cmath

def v2(x):
    k = 0
    while x % 2 == 0 and x > 0:
        x //= 2
        k += 1
    return k

def fold_fn(f):
    m = len(f) // 2
    return [f[i] + f[i + m] for i in range(m)]

print("=" * 72)
print("A. SPECTRAL FACE: lifetime of mode r = v2(r)")
print("=" * 72)
a_ok = True
for n in (16, 32):
    v = n.bit_length() - 1
    bad = 0
    for r in range(1, n):
        f = [cmath.exp(2j * cmath.pi * r * x / n) for x in range(n)]
        life = 0
        while len(f) > 1:
            f = fold_fn(f)
            if max(abs(z) for z in f) < 1e-9:
                break
            life += 1
        if life != v2(r):
            bad += 1
    a_ok &= (bad == 0)
    print(f"n={n}: modes with lifetime != v2(r): {bad} of {n-1} "
          f"(odd rows die on tick 1; deepest rows shed last)")
print(f"A verdict (R229's banked 'mode r lives v2(r) ticks', exact): {a_ok}")

print()
print("=" * 72)
print("B. DOMAIN FACE: difference dies at step v - v2(delta)")
print("=" * 72)
b_ok = True
for vv in (4, 5):
    n = 2 ** vv
    bad = 0
    for d in range(1, n):
        # difference after k steps is 2^k * d mod 2^v; dies when == 0
        step = 0
        cur = d
        while cur % n != 0:
            cur = (2 * cur)
            step += 1
        if step != vv - v2(d):
            bad += 1
    ok_half = (vv - v2(n // 2) == 1)
    ok_odd = all((vv - v2(d)) == vv for d in range(1, n, 2))
    b_ok &= (bad == 0) and ok_half and ok_odd
    print(f"v={vv}: mismatches {bad} of {n-1}; delta = n/2 dies in 1 step: {ok_half}; "
          f"odd delta survives exactly v: {ok_odd}")
print(f"B verdict (R239's zero-mismatch schedule; deeper valuation dies SOONER): {b_ok}")

print()
print("=" * 72)
print("C. DUALITY TIE at n = 16: merger step = v - v2(d) = 1 + max v2 over delta-hat support")
print("=" * 72)
n = 16
v = 4
c_ok = True
for x in range(n):
    for d in range(1, n):
        delta = [0.0] * n
        delta[x] += 1.0
        delta[(x + d) % n] -= 1.0
        # measured merger step under the summing fold
        f = delta[:]
        step = 0
        while True:
            f = fold_fn(f)
            step += 1
            if max(abs(z) for z in f) < 1e-9 or len(f) == 1:
                break
        measured = step if max(abs(z) for z in f) < 1e-9 else None
        # spectral support of delta-hat
        depths = []
        for r in range(n):
            hat = sum(delta[y] * cmath.exp(-2j * cmath.pi * r * y / n) for y in range(n))
            if abs(hat) > 1e-9:
                depths.append(v2(r) if r != 0 else v)
        predicted = v - v2(d)
        tie = 1 + max(depths)
        if not (measured == predicted == tie):
            c_ok = False
print(f"all (x,d) pairs: measured merger step == v - v2(d) == 1 + max v2(delta-hat support): {c_ok}")
print(f"C verdict (one fact, two faces, exchanged by duality): {c_ok}")

print()
print("=" * 72)
print("D. COMB LADDER at n = 16: fold(1_comb_d) = 2 * 1_comb_{d/2}")
print("=" * 72)
d_ok = True
for d in (2, 4, 8, 16):
    comb = [1.0 if (x % (n // d)) == 0 else 0.0 for x in range(n)]
    folded = fold_fn(comb)
    m = n // 2
    dd = d // 2
    target = [2.0 if (dd > 0 and (y % (max(m // dd, 1))) == 0) else 0.0 for y in range(m)] \
        if dd >= 1 else None
    ok = all(abs(a - b) < 1e-9 for a, b in zip(folded, target))
    d_ok &= ok
    print(f"d={d}: fold(comb) == 2*comb_{{d/2}} on the base: {ok}")
print(f"D verdict (combs DESCEND the ladder with factor 2 -- covariant, not fixed): {d_ok}")

print()
print(f"ALL SECTIONS PASS: {a_ok and b_ok and c_ok and d_ok}")
