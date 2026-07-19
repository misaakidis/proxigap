"""
Idea E/I probe: joint additive energies R_k of the moment curve on mu_s.

Claim: the joint 2k-fold energy of the columns {(a, a^2, ..., a^w) : a in mu_s}
       R_k = #{ a_1..a_{2k} in mu_s : sum_{i<=k} a_i^j = sum_{i>k} a_i^j, j=1..w }
is DIAGONAL-EXACT for k <= w (because k points are determined by their first
k <= w power sums), and only develops coset/Vinogradov EXCESS for k > w.

Why it matters: Halasz-type anti-concentration assembles a FIXED low-order energy
R_k into an ell-infinity (max-fiber) bound WITHOUT the Cauchy-Schwarz p^{w/2} loss.
If R_w is diagonal-exact, that is the maximally-favorable Halasz input -- the
program's wall is then the *assembler* (Cauchy-Schwarz), not the arithmetic.
"""
import itertools, math
from collections import Counter

def primitive_root(p):
    fac = {}; n = p-1; d = 2
    while d*d <= n:
        while n % d == 0: fac[d] = 1; n //= d
        d += 1
    if n > 1: fac[n] = 1
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in fac): return g

def subgroup(p, s):
    g = primitive_root(p); h = pow(g, (p-1)//s, p)
    return [pow(h, i, p) for i in range(s)]

def energy(p, s, w, k):
    """R_k = sum over keys c[key]^2, key = (p_1,...,p_w) of an ordered k-tuple."""
    G = subgroup(p, s)
    powtab = [[pow(a, j, p) for j in range(1, w+1)] for a in G]
    c = Counter()
    for tup in itertools.product(range(s), repeat=k):
        key = tuple(sum(powtab[i][j] for i in tup) % p for j in range(w))
        c[key] += 1
    Rk = sum(v*v for v in c.values())
    return Rk

def diagonal(s, k):
    """ordered 2k-tuples matching as multisets = sum over multiset-shapes of (counts)."""
    # exact: number of ordered pairs (A,B) of k-tuples with same multiset
    #      = sum over k-multisets m of (perm(m))^2 ; equals permanent-ish.
    # simplest exact: enumerate k-multiset shapes is overkill; use:
    #   #{(x,y) in ([s]^k)^2 : multiset(x)=multiset(y)}
    from math import factorial
    total = 0
    for comb in itertools.combinations_with_replacement(range(s), k):
        cnt = Counter(comb)
        ways = factorial(k)
        for v in cnt.values(): ways //= factorial(v)
        total += ways*ways
    return total

def report(p, s, w, kmax):
    print(f"\n-- p={p} s={s} (sqrt p={math.isqrt(p)}), w={w} --")
    print(f"{'k':>2} {'R_k':>10} {'diagonal':>10} {'excess':>10} {'excess/diag':>11}  {'k<=w?':>5}")
    for k in range(1, kmax+1):
        if s**k > 4_000_000:  # keep enumeration cheap
            print(f"{k:>2}  (skipped, s^k too large)"); continue
        Rk = energy(p, s, w, k); dg = diagonal(s, k)
        exc = Rk - dg
        print(f"{k:>2} {Rk:>10} {dg:>10} {exc:>10} {exc/dg:>11.4f}  {str(k<=w):>5}")

if __name__ == "__main__":
    # 3 | s so the coset condensate mu_3 exists (drives k>w excess)
    report(163, 18, 2, 3)   # w=2: expect R_2 diagonal-exact (k=w), R_3 excess (k>w)
    report(163, 18, 3, 3)   # w=3: expect R_2 and R_3 both diagonal-exact (k<=w)
    report(127, 18, 2, 3)   # different p, same pattern
