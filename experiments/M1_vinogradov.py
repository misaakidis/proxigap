"""Lemma M1 = a Vinogradov mean value on the subgroup mu_n (gas_pair_lemma.md).

The pair-correlation (2nd moment of E_w fiber count), for ordered m-tuples,
equals the Vinogradov mean value
  J = #{ (a_1..a_m, b_1..b_m) in mu_n^{2m} : sum a_i^j = sum b_i^j, j=1..w }.
Character-sum identity (additive orthogonality on the w power sums):
  J = (1/p^w) sum_{t in F_p^w} |P_1(t)|^{2m},
  P_1(t) = sum_{a in mu_n} e_p( sum_j t_j a^j )   -- a WEIL SUM (mixed char).
The exponential sum FACTORS over ordered tuples: U(t) = P_1(t)^m.
Main term t=0: P_1(0) = n, contributes n^{2m}/p^w = annealed.
Error: sum_{t!=0} |P_1(t)|^{2m}/p^w; each |P_1(t)| = O(w sqrt p) (Weil on the
subgroup via multiplicative characters), BUT the per-t bound is too lossy --
M1 = "J <= poly*annealed" is exactly "the subgroup Vinogradov mean value is
near-annealed", KNOWN at w=1 (additive energy), Mudgal at w=2 small, open general.

VERIFY (this establishes the reduction is exact, not the bound):
 P1 J (direct count) == (1/p^w) sum_t |P_1(t)|^2m (character identity).
 P2 main term n^{2m}/p^w matches the t=0 contribution.
 P3 J ~ diagonal + annealed; report J / (n^{2m}/p^w) and the Weil bound
    max_{t!=0}|P_1(t)| vs w*sqrt(p).
"""
import itertools
import cmath
from math import comb

def setup(n):
    p = n + 1
    while not (all(p % d for d in range(2, int(p**0.5)+1)) and (p-1) % n == 0):
        p += 1
    for g in range(2, p):
        h = pow(g,(p-1)//n,p)
        if len({pow(h,i,p) for i in range(n)})==n:
            return p, [pow(h,i,p) for i in range(n)]

def bigger_field(n, mult):
    p = n*mult + 1
    while not all(p % d for d in range(2, int(p**0.5)+1)):
        p += n
    for g in range(2, p):
        h = pow(g,(p-1)//n,p)
        if len({pow(h,i,p) for i in range(n)})==n:
            return p, [pow(h,i,p) for i in range(n)]

def run(n, m, w, p, MU):
    # direct J: ordered m-tuples (with repetition) with matching p_1..p_w
    from collections import Counter
    key = Counter()
    for tup in itertools.product(MU, repeat=m):
        ps = tuple(sum(pow(a, j, p) for a in tup) % p for j in range(1, w+1))
        key[ps] += 1
    J = sum(v*v for v in key.values())
    # character identity: (1/p^w) sum_t |P_1(t)|^{2m}
    def P1(t):
        s = 0j
        for a in MU:
            ph = sum(t[j]*pow(a, j+1, p) for j in range(w)) % p
            s += cmath.exp(2j*cmath.pi*ph/p)
        return s
    tot = 0.0
    maxerr = 0.0
    for t in itertools.product(range(p), repeat=w):
        val = abs(P1(t))**(2*m)
        tot += val
        if any(t): maxerr = max(maxerr, abs(P1(t)))
    charJ = tot / p**w
    main = n**(2*m) / p**w
    weil = w * p**0.5
    print(f"n={n} m={m} w={w} p={p} (index {(p-1)//n}): "
          f"J(direct)={J}  char-identity={charJ:.1f}  {'MATCH' if abs(J-charJ)<0.5 else 'MISMATCH'}")
    print(f"    main n^2m/p^w={main:.2f}  J/main={J/main:.2f}  "
          f"max|P_1(t!=0)|={maxerr:.2f} vs Weil w*sqrt(p)={weil:.2f} "
          f"({'<= Weil OK' if maxerr <= weil+1e-6 else 'exceeds'})")

# small parameters, both regimes
for n, m, w in [(8,2,1),(8,2,2),(8,3,2)]:
    p, MU = setup(n)          # small field (index small)
    run(n, m, w, p, MU)
# larger index (n < sqrt p) to see near-annealed
p, MU = bigger_field(8, 40)   # p ~ 320, n=8 << sqrt p
run(8, 2, 1, p, MU)
run(8, 3, 2, p, MU)
print("\nM1 IS a Vinogradov mean value J on mu_n; char-identity exact; main=annealed;")
print("|P_1(t!=0)| <= w*sqrt(p) (Weil). M1 bound = 'J <= poly*annealed' = subgroup")
print("Vinogradov near-annealed: w=1 known (add. energy), w=2 Mudgal, general OPEN.")
