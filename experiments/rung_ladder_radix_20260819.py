"""R359 §4's open question: do MIXED crystal members (pairs-and-triples) reach rung 2?
Generalizing 359-A: for L = mu_n, word w = x^{s0}, k = s0 - a, the interpolant of w|_S is
x^{s0} - V_S(x), whose degree drops below k iff  e_1(S) = ... = e_a(S) = 0.  So
      |Lambda(x^{s0}, agreement s0)|  =  #{S : |S| = s0, e_1 = ... = e_a = 0}   EXACTLY.
A union of mu_d-cosets has V_S = Q(X^d), so it satisfies e_1..e_{d-1} = 0 automatically:
family C(n/d, s0/d) at rung a = d-1 -- the availability ladder, derived.
Question: is anything ELSE at rung >= 2?"""
from itertools import combinations
from math import comb
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])

def esym_prefix(S, p, a):
    """first a elementary symmetric functions of S, mod p"""
    e = [1] + [0]*a
    for x in S:
        for i in range(a, 0, -1):
            e[i] = (e[i] + e[i-1]*x) % p
    return e[1:a+1]

def coset_unions(n, d, s0, L):
    """count subsets of size s0 that are unions of cosets of the order-d subgroup"""
    if n % d or s0 % d: return 0
    return comb(n//d, s0//d)

print(f"{'n':>4} {'factor':>10} {'s0':>4} | " + " | ".join(f"rung a={a}" for a in (1,2,3)))
print("-"*76)
for n in [12, 16, 18, 24]:
    s0 = n//2
    p = find_p(n); L = domain(n, p)
    counts = {}
    for a in (1,2,3):
        c = 0
        for S in combinations(L, s0):
            e = esym_prefix(S, p, a)
            if all(v == 0 for v in e): c += 1
        counts[a] = c
    fac = "2^%d" % (n.bit_length()-1) if n & (n-1) == 0 else \
          ("2^%d*3^%d" % (bin(n)[::-1].index('1'), 0))
    # readable factorization
    f, m = [], n
    for q in (2,3,5,7,11,13):
        e2 = 0
        while m % q == 0: m //= q; e2 += 1
        if e2: f.append(f"{q}^{e2}" if e2 > 1 else f"{q}")
    fac = "*".join(f)
    row = " | ".join(f"{counts[a]:>8}" for a in (1,2,3))
    print(f"{n:>4} {fac:>10} {s0:>4} | {row}")

print()
print("predicted by the mu_d-coset ladder:  rung a is reached by unions of mu_d-cosets, d >= a+1")
print(f"{'n':>4} | " + " | ".join(f"a={a}: sum_d>=a+1 C(n/d,s0/d)" for a in (1,2)))
for n in [12, 16, 18, 24]:
    s0 = n//2
    parts = []
    for a in (1,2,3):
        tot = []
        for d in range(a+1, n+1):
            if n % d == 0 and s0 % d == 0:
                tot.append(f"d={d}:{comb(n//d, s0//d)}")
        parts.append(",".join(tot) if tot else "none")
    print(f"{n:>4} | a=1: {parts[0]:<28} | a=2: {parts[1]:<22} | a=3: {parts[2]}")
