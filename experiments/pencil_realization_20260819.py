"""PENCIL REALIZATION (extends 360-A from words to pencils, aimed at T4).

For L = mu_n, the monomial pencil (f1,f2) = (x^{s0}, x^{s0-j}) with 1 <= j <= a, k = s0 - a:
the interpolant of (f1 + g*f2)|_S is x^{s0} + g x^{s0-j} - V_S(x), whose coefficient at degree
s0-i is (-1)^{i+1} e_i(S) for i != j, and (-1)^{j+1} e_j(S) + g at i = j.  Degree < k iff

      e_i(S) = 0 for all i <= a, i != j      AND      g = (-1)^j e_j(S).

Also the pair never jointly agrees (x^{s0-j} has degree >= k for j <= a), so the mutual clause
is automatic.  Hence   #bad gamma  =  #{ distinct (-1)^j e_j(S) : S in that family }.
Verified below against the DEFINITION (brute force over all gamma in F_p)."""
from itertools import combinations
from math import comb
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])

def esym(S, p, a):
    e = [1] + [0]*a
    for x in S:
        for i in range(a, 0, -1): e[i] = (e[i] + e[i-1]*x) % p
    return e

def interp_ok(S, p, k, coeffs):
    """coeffs: dict deg -> coeff of the word w. Is interp of w|_S of degree < k?
    interp = w - V_S (both monic at deg s0). Return True iff all coeffs in [k, s0) vanish."""
    s0 = len(S)
    c = [1]
    for x in S:
        nc = [0]*(len(c)+1)
        for i, v in enumerate(c):
            nc[i+1] = (nc[i+1] + v) % p; nc[i] = (nc[i] - v*x) % p
        c = nc                                   # V_S, degree s0
    for d in range(k, s0):
        if (coeffs.get(d, 0) - c[d]) % p: return False
    return True

print(f"{'n':>4} {'s0':>4} {'k':>3} {'a':>2} {'j':>2} {'family':>8} {'#bad gamma':>11} "
      f"{'brute force':>12} {'match':>6}   (antipodal C(n/2,s0/2) = ?)")
print("-"*96)
for (n, s0, a) in [(12,6,2), (16,8,2), (18,10,2), (12,8,2), (16,10,2)]:
    k = s0 - a
    p = find_p(n, 200)                       # small p so brute force over gamma is feasible
    L = domain(n, p)
    allS = list(combinations(L, s0))
    E = [esym(S, p, a) for S in allS]
    for j in (1, 2):
        fam = [i for i, e in enumerate(E) if all(e[i2] == 0 for i2 in range(1, a+1) if i2 != j)]
        gam = {((-1)**j * E[i][j]) % p for i in fam}
        # brute force from the definition
        brute = set()
        for g in range(p):
            coeffs = {s0: 1, s0-j: g}
            for S in allS:
                if interp_ok(S, p, k, coeffs): brute.add(g); break
        anti = comb(n//2, s0//2) if s0 % 2 == 0 else 0
        print(f"{n:>4} {s0:>4} {k:>3} {a:>2} {j:>2} {len(fam):>8} {len(gam):>11} {len(brute):>12} "
              f"{'OK' if gam == brute else 'MISMATCH':>6}   antipodal {anti}   p={p}")
