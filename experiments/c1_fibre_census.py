#!/usr/bin/env python3
"""Fibre census: how many Aut-orbits share one norm value?  (Lemma E, measured)

Lemma E sharp form (c1_pi_newton_identity.md 2q): S -> {ideals} is injective up
to translation x scaling, i.e. the only units u with alpha, u*alpha both in S are
torsion. Same-norm is weaker than same-ideal, so an upper bound on
  Fib(n) := max over norm values of #{orbits with that norm}
bounds the fibre a fortiori.

Exhaustive over orbit representatives via the canonical-form enumerator
(c1_canonical_reps.py), which needs no memoization.

usage: c1_fibre_census.py N
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c1_canonical_reps import iter_canonical
from c1_chebotarev_char0_lib import fD_of
from c1_pi_newton import norm as pnorm

def odd(m):
    m = abs(m)
    while m and m % 2 == 0: m //= 2
    return m
def isprime(m):
    if m < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if m % p == 0: return m == p
    d=m-1;r=0
    while d%2==0: d//=2;r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,m)
        if x in (1,m-1): continue
        for _ in range(r-1):
            x=x*x%m
            if x==m-1: break
        else: return False
    return True

n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
lo, hi = n*n, 4*n*n
by_norm = Counter(); tot = 0
for ms, ms2 in iter_canonical(n):
    f = fD_of(ms, ms2)
    if not f: continue
    N = pnorm(f, n)
    if N == 0: continue
    tot += 1
    by_norm[abs(N)] += 1

sizes = Counter(by_norm.values())
print(f"n={n}  orbits with N != 0: {tot}   distinct |N| values: {len(by_norm)}")
print(f"  Fib(n) = max orbits sharing one |N| : {max(by_norm.values())}")
print(f"  mean orbits per |N|                 : {tot/len(by_norm):.1f}")
print(f"  fibre-size distribution (size: #norm values), top 8:")
for s, c in sorted(sizes.items())[:8]:
    print(f"     fibre {s:>5} : {c:>6} norm values")
print(f"     ... largest fibres: {sorted(sizes)[-5:]}")

# the sub-population Lemma E is actually about: monoprime, odd part in window
mono = {N: c for N, c in by_norm.items() if isprime(odd(N)) and lo <= odd(N) <= hi}
if mono:
    print(f"\n  restricted to MONOPRIME with odd part in [{lo},{hi}]:")
    print(f"     norm values: {len(mono)}   total orbits: {sum(mono.values())}")
    print(f"     Fib_window = max orbits per norm value: {max(mono.values())}")
    print(f"     distribution: {dict(sorted(Counter(mono.values()).items()))}")
    top = sorted(mono.items(), key=lambda kv: -kv[1])[:6]
    print(f"     largest: {top}")
