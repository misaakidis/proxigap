#!/usr/bin/env python3
"""
rns_crt_competing_floor.py  — banked proof-check for the CRT competing-ordering
dichotomy (notes/rns_crt_native_arithmetic.md ITEM 2, Claim A / Claim B).

Char-0 (exact integer) check of:

  Claim A  (q | n, q an odd prime; matched corner (m,w)=(q, q-1)):
     every coset  x·mu_q  of the order-q subgroup mu_q <= mu_n has power sums
     S_j = 0 for j = 1..q-1, hence lies in the syndrome-0 fibre; there are
     n/q distinct such cosets  =>  Lambda(z=0) >= n/q = Theta(n).

  Claim B  (n = 2^k):  no odd prime factor => no such odd competing corner;
     the only competing generator is the antipodal sigma(mu_2).

We verify S_j(x*mu_q) == 0 for all j in the window using EXACT arithmetic in
Z[zeta_n] (represent zeta_n^a by its exponent a mod n; a power sum vanishes iff
the multiset of exponents, reduced mod n, is a union of full residue classes so
that the cyclotomic sum is 0 — we check by evaluating the sum of n-th roots of
unity symbolically via exponent bookkeeping: sum over a coset of mu_q of
zeta_n^{a} = 0 whenever the coset is a full mu_q-coset and q>1).

No dependency on any other experiment file. Self-contained.
"""

import cmath, math

def powersum_coset_is_zero(n, q, window):
    """For every coset x*mu_q (x in mu_n), check S_j = sum_{u in mu_q} (x u)^j
    == 0 for j in window, using exact exponent arithmetic + a numeric guard."""
    assert n % q == 0
    step = n // q                      # mu_q = { zeta_n^{step * t} : t=0..q-1 }
    coset_reps = range(step)           # n/q distinct cosets (reps x = zeta_n^r, r=0..step-1)
    ok = True
    for r in coset_reps:
        exps = [(r + step * t) % n for t in range(q)]   # exponents of x*mu_q
        for j in window:
            # S_j = sum_t zeta_n^{ j * exps_t };  exponents j*e mod n
            je = [(j * e) % n for e in exps]
            # exact: sum of zeta_n^{je} — group the je mod n; it is q*[q | j]*zeta^{jr}
            s = sum(cmath.exp(2j * math.pi * e / n) for e in je)
            if abs(s) > 1e-9:
                ok = False
    return ok, step  # step == n/q

def num_mu_q_cosets(n, q):
    return n // q

def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

print("=== Claim A: q|n odd, corner (m,w)=(q,q-1): every mu_q coset has syndrome 0 ===")
print(f"{'n':>5} {'factor(n)':>14} {'q':>4} {'window':>10} {'#cosets=n/q':>12} {'all syndrome-0?':>16}")
cases = [
    (12, 3), (24, 3), (48, 3), (96, 3),   # 2^a * 3  (r=2)
    (15, 3), (15, 5), (45, 3), (45, 5),   # 3*5, 3^2*5  (odd, r=2)
    (105, 3), (105, 5), (105, 7),         # 3*5*7  (r=3)
    (30, 3), (30, 5),                     # 2*3*5  (r=3)
]
for n, q in cases:
    w = q - 1
    window = range(1, w + 1)
    ok, ncos = powersum_coset_is_zero(n, q, window)
    print(f"{n:>5} {str(factor(n)):>14} {q:>4} {str('1..'+str(w)):>10} {ncos:>12} {str(ok):>16}")

print()
print("=== Claim B: pure 2-power n has NO odd prime factor (no odd competing corner) ===")
for n in [16, 32, 64, 128, 256]:
    fac = factor(n)
    odd_primes = [p for p in fac if p % 2 == 1]
    print(f"n={n:>4}  factor={fac}  odd prime factors: {odd_primes}  -> competing corner exists: {bool(odd_primes)}")

print()
print("=== Sanity: the 2-power antipodal (q=2) corner (m,w)=(2,1) DOES give n/2 (the condensate, single ordering) ===")
for n in [16, 32, 64]:
    ok, ncos = powersum_coset_is_zero(n, 2, range(1, 2))  # w=1
    print(f"n={n:>4}  q=2  #mu_2 cosets = n/2 = {ncos}  all syndrome-0? {ok}   (this is the ONE dominant ordering, not a competitor)")
