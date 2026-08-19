"""Verify the STRONGER form of the radical law: the size-enumerator identity
      K_n(x) = K_rad(n)(x)^{n/rad(n)},   K_n(x) = sum_{T in K(mu_n)} x^{|T|}.
Exact integer polynomial arithmetic; census recomputed exactly (MITM mod Phi_n)."""
import sys
from collections import defaultdict
sys.setrecursionlimit(10000)
exec(open('experiments/info_crystal_census_20260819.py').read().split("print(f\"{'n':>4}")[0])

def enumerator(n):
    e = defaultdict(int)
    for T in zero_sum_subsets(n):
        e[bin(T).count('1')] += 1
    return [e[i] for i in range(n + 1)]

def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: c[i + j] += x * y
    return c

def polypow(a, k):
    r = [1]
    for _ in range(k): r = polymul(r, a)
    return r

def rad(n):
    r = 1
    for p in prime_divisors(n): r *= p
    return r

print("ENUMERATOR IDENTITY  K_n(x) = K_rad(x)^(n/rad)")
print(f"{'n':>4} {'rad':>4} {'m':>3}  verdict   K_n(x) (nonzero coefficients)")
print("-" * 100)
base = {}
for n in [2, 3, 6, 15, 8, 16, 9, 27, 12, 18, 24, 36, 30]:
    r = rad(n); m = n // r
    En = enumerator(n)
    if r not in base: base[r] = enumerator(r)
    pred = polypow(base[r], m)
    pred += [0] * (len(En) - len(pred))
    ok = (pred[:len(En)] == En)
    terms = " ".join(f"{c}x^{i}" for i, c in enumerate(En) if c)
    print(f"{n:>4} {r:>4} {m:>3}  {'IDENTITY OK' if ok else '*** FAIL ***'}  {terms[:74]}")

print()
print("COROLLARY  K_{2^v}(x) = (1+x^2)^{n/2}: the campaign's crystal count C(n/2, s/2)")
for n in [8, 16]:
    En = enumerator(n)
    from math import comb
    pred = [comb(n // 2, s // 2) if s % 2 == 0 else 0 for s in range(n + 1)]
    print(f"  n={n:>3}: {'OK' if pred == En else 'FAIL'}   {En}")

print()
print("SQUAREFREE BASES (where the content lives)")
for r in [2, 3, 6, 15, 30]:
    E = enumerator(r); tot = sum(E)
    ps = prime_divisors(r)
    if len(ps) == 2:
        p, q = ps; cf = 2**p + 2**q - 2
        print(f"  r={r:>3} primes={ps}  |K|={tot:>7}   2^p+2^q-2 = {cf:>7}  {'OK' if cf==tot else 'FAIL'}")
    else:
        print(f"  r={r:>3} primes={ps}  |K|={tot:>7}   (closed form only for <= 2 primes)")
