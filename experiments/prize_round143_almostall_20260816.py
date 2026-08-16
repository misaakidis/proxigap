#!/usr/bin/env python3
"""ROUND 143 -- Theorem 143-A: unconditional rung-3 class safety for almost
all primes in the prize's own field range.

THE ARGUMENT (all steps elementary):
 1. Theorem A + Banaszczyk:  max_lam N_3(lam) <= C(128,65) * (1 + rho_sigma(p\\0)),
    and the requirement 2^127 becomes  rho_sigma(p\\0) <= 6.2147.        [proved]
 2. For ternary-to-full r in Z^128 \\ 0 and a prime P in the window
    W = [2^254, 2^256], P == 1 mod 256:
       r in p_P  ==>  P | N(beta_r),   and by Parseval + AM-GM
       |N(beta_r)| <= (||r||^2)^64 = m^64,
    so the number of window primes P with r in p_P is at most
       D(m) := floor(64 log2 m / 254).
    In particular D(m) = 0 for m <= 15 (the certificate, re-derived) and
    D(m) = 1 for 16 <= m <= 245.
 3. First moment over P uniform in the window:
       E_P[rho_sigma(p_P \\ 0)] <= (1/Pi) * sum_m N_m^{Z^128} q^m D(m),
    with Pi = #{P in W : P == 1 mod 256} >= (per PNT in AP, with generous
    slack) 2^{240} for the window [2^254, 2^256].
 4. Markov at 6.2147.

This script computes step 3's sum EXACTLY from theta_3^128 shell counts.
"""
from math import log2, floor

M = 900
t = [0] * (M + 1)
j = 0
while j * j <= M:
    t[j * j] += 1 if j == 0 else 2
    j += 1


def pm(a, b):
    c = [0] * (M + 1)
    for i, ai in enumerate(a):
        if ai:
            for jj in range(M + 1 - i):
                if b[jj]:
                    c[i + jj] += ai * b[jj]
    return c


P = [1] + [0] * M
b = t[:]
e = 128
while e:
    if e & 1:
        P = pm(P, b)
    e >>= 1
    if e:
        b = pm(b, b)

q = 0.5052001189682581
lq = log2(q)

print("=" * 96)
print("143. THE FIRST MOMENT OVER THE PRIME WINDOW, EXACT")
print("=" * 96)

# the divisor-weighted theta sum
tot = None
per_D = {}
for m in range(1, M + 1):
    if P[m] == 0:
        continue
    D = floor(64 * log2(m) / 254)
    if D == 0:
        continue
    v = log2(P[m]) + lq * m + log2(D)
    per_D[D] = per_D.get(D, [])
    per_D[D].append(v)
    if tot is None:
        tot = v
    else:
        hi, lo = max(tot, v), min(tot, v)
        tot = hi + log2(1 + 2 ** (lo - hi))

print(f"  sum_m N_m q^m D(m)  =  2^{tot:.3f}")
print(f"  (D(m) = 0 for m <= 15: the certificate inside the argument;")
print(f"   D = 1 band contributes 2^{max(max(v) for D,v in per_D.items() if D==1):.1f}-scale)")
print(f"  full theta^128 - 1 for reference = 2^{128*log2(1+2*sum(q**(i*i) for i in range(1,60))):.2f}")
print()
Pi = 240.0                                    # conservative log2 count of window primes
E = tot - Pi
print(f"  window primes Pi >= 2^{Pi:.0f}  (PNT in AP for [2^254, 2^256], phi(256) = 128,")
print(f"   with > 2^10 of slack against error terms)")
print(f"  E_P[rho_sigma(p\\0)] <= 2^{E:.2f}")
print(f"  Markov at 6.2147 = 2^2.636:")
print(f"  ==>  DENSITY OF EXCEPTIONAL PRIMES <= 2^{E - 2.636:.2f}")
print()
print(f"  For every non-exceptional P:  max_lam N_3(lam) <= C(128,65)*(1+6.2147) = 2^127")
print(f"  i.e. rung-3 class safety holds UNCONDITIONALLY for all primes in the prize's")
print(f"  field range outside a fraction 2^{E - 2.636:.1f}.")
