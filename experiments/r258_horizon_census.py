#!/usr/bin/env python3
"""R258 verification: horizon-census round.

Three measured blocks, each with a consistency column against a banked figure:

A. THE UNIQUE-DECODING HORIZON LEVEL SET (census row c).  At (16,4,97) and
   (16,6,97): Lambda_max(w) = the largest number of weight-t configurations
   sharing the first w syndrome rows.  CONSISTENCY: must reproduce R148's
   banked sequences 44, 4, 4, 1, 1, 1 and 136, 5, 3, 1, 1, 1 for w = 1..6,
   hence min{w : Lambda_max(w) = 1} = 4 AT BOTH t -- R232's level-set
   formula and R240's t-independence, re-derived from scratch.

B. BRIGHTNESS EXPIRY (census row e).  Bright configurations (weight t, no
   antipodal pair fully lit) number C(n/2, t) * 2^t when t <= n/2 and the
   sector is EMPTY below n = 2t (R243's expiry).  CONSISTENCY: 1792 =
   C(8,6)*2^6 at (16,6) (R243's banked count), and 0 at (8,6) where
   n < 2t.

C. THE TOMOGRAPHER'S STAIRCASE DATUM (brief item e).  fig10's two families
   re-measured independently at n = 32: elementary pairs {0} vs {j} and
   shifted weight-4 pairs A vs A+j, death step = v - v2(j) = rho(delta)+1,
   0 mismatches over all 62 pairs -- the figure's data CONFIRMED, and it
   independently confirms R257's tie at a second cell with a stronger
   family.  PLUS the flag made measurable: fold^k(1_A) is nonzero at every
   level for EVERY nonempty A (verified for all 1820 weight-4 sets at
   n = 16 and the mu_8 comb at n = 32), so the figure's "comb never dies
   within the tower" annotation states a CONFIGURATION-GENERIC triviality
   (nonnegative entries cannot cancel), not a comb-specific stability --
   the comb-specific banked fact is the covariance fold(comb_d) =
   2*comb_{d/2} (R257).
"""

from itertools import combinations
from math import comb

def v2(x):
    k = 0
    while x % 2 == 0 and x > 0:
        x //= 2
        k += 1
    return k

def fold_vec(f):
    m = len(f) // 2
    return tuple(f[i] + f[i + m] for i in range(m))

print("=" * 72)
print("A. UNIQUE-DECODING HORIZON: Lambda_max(w) at (16,t,97)")
print("=" * 72)
p = 97
n = 16
# primitive n-th root of unity mod p: g^((p-1)/n) for a generator g
def order(a):
    x, k = a % p, 1
    while x != 1:
        x = x * a % p
        k += 1
    return k
omega = next(a for a in range(2, p) if order(a) == n)
BANKED_A = {4: [44, 4, 4, 1, 1, 1], 6: [136, 5, 3, 1, 1, 1]}
a_ok = True
for t, banked in BANKED_A.items():
    seq = []
    for w in range(1, 7):
        counts = {}
        for pos in combinations(range(n), t):
            syn = tuple(sum(pow(omega, r * x, p) for x in pos) % p
                        for r in range(1, w + 1))
            counts[syn] = counts.get(syn, 0) + 1
        seq.append(max(counts.values()))
    horizon = next(w for w, lm in enumerate(seq, start=1) if lm == 1)
    ok = (seq == banked) and horizon == 4
    a_ok &= ok
    print(f"t={t}: Lambda_max(w=1..6) = {seq}  banked={banked}  "
          f"min{{w : Lambda_max=1}} = {horizon}  MATCH={ok}")
print(f"A verdict (R148's cells reproduced; collapse level w = 4 at both t): {a_ok}")

print()
print("=" * 72)
print("B. BRIGHTNESS EXPIRY: bright count = C(n/2,t)*2^t, empty below n = 2t")
print("=" * 72)
b_ok = True
for (nn, t) in ((16, 6), (16, 4), (8, 6)):
    m = nn // 2
    cnt = 0
    for pos in combinations(range(nn), t):
        s = set(pos)
        if all(((x + m) % nn) not in s for x in s):
            cnt += 1
    formula = comb(m, t) * 2 ** t if t <= m else 0
    ok = cnt == formula
    b_ok &= ok
    note = "  <-- R243's banked 1792" if (nn, t) == (16, 6) else (
        "  <-- EMPTY below n = 2t" if t > m else "")
    print(f"(n,t)=({nn},{t}): bright count {cnt}  formula {formula}  MATCH={ok}{note}")
print(f"B verdict (expiry exact; the sector is empty below n = 2t): {b_ok}")

print()
print("=" * 72)
print("C. TOMOGRAPHER STAIRCASE (fig10) RE-MEASURED + THE TRIVIALITY FLAG")
print("=" * 72)
import cmath
n32, v32 = 32, 5
def ind(S, nn):
    return tuple(1 if x in S else 0 for x in range(nn))
def death_step(a, b, v):
    for k in range(1, v + 1):
        a, b = fold_vec(a), fold_vec(b)
        if a == b:
            return k
    return None
def spectral_depth(delta, nn, v):
    depths = []
    for r in range(nn):
        hat = sum(delta[y] * cmath.exp(-2j * cmath.pi * r * y / nn)
                  for y in range(nn))
        if abs(hat) > 1e-8:
            depths.append(v if r == 0 else v2(r))
    return max(depths)
A4 = {0, 1, 3, 7}
mm_sched = mm_rho = 0
for j in range(1, n32):
    for (A, B) in (({0}, {j}), (A4, {(x + j) % n32 for x in A4})):
        da, db = ind(A, n32), ind(B, n32)
        k = death_step(da, db, v32)
        delta = tuple(x - y for x, y in zip(da, db))
        rho = spectral_depth(delta, n32, v32)
        mm_sched += (k != v32 - v2(j))
        mm_rho += (k != rho + 1)
print(f"62 pairs at n=32: mismatches vs v - v2(j): {mm_sched}; vs rho+1: {mm_rho}")
c_ok = (mm_sched == 0 and mm_rho == 0)
# the triviality: fold^k of ANY nonempty 0/1 indicator is nonzero at every level
triv_ok = True
for pos in combinations(range(16), 4):
    f = ind(set(pos), 16)
    while len(f) > 1:
        f = fold_vec(f)
        if not any(f):
            triv_ok = False
comb8 = ind(set(range(0, n32, 4)), n32)
f = comb8
while len(f) > 1:
    f = fold_vec(f)
    if not any(f):
        triv_ok = False
print(f"fold^k(1_A) nonzero at every level for ALL 1820 weight-4 A at n=16 "
      f"and the mu_8 comb at n=32: {triv_ok}")
print(f"   (nonnegative entries cannot cancel -- 'never dies' is generic, "
      f"not comb-specific)")
print(f"C verdict (figure data confirmed; the annotation's flag measured): "
      f"{c_ok and triv_ok}")

print()
print(f"ALL SECTIONS PASS: {a_ok and b_ok and c_ok and triv_ok}")
